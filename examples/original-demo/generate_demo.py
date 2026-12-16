#!/usr/bin/env python3
"""Generate an original offline exercise; never sends packets or changes lights."""
import argparse
from array import array
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import wave

import mido
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'skills' / 'midi-light-choreography' / 'scripts'))
from analyze_midi import analyze
from map_timing import RecordingMap
from validate_scene import validate

FPS, SECONDS, SAMPLE_RATE = 25, 16, 22050
WIDTH, HEIGHT = 800, 460
CONTROLLER_SPANS = {'c1': (0, 100), 'c2': (100, 108)}


def save_json(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def make_scene():
    props = []

    def add_prop(name, kind, controller, positions, start, groups):
        z_values = [p[2] for p in positions]
        bottom, top = min(z_values), max(z_values)
        pixels = [{'controller': controller, 'index': start + i,
                   'position': [round(v, 5) for v in p],
                   'path_u': i / max(1, len(positions) - 1),
                   'height_u': (p[2] - bottom) / (top - bottom)}
                  for i, p in enumerate(positions)]
        props.append({'id': name, 'kind': kind, 'groups': groups, 'pixels': pixels})

    positions = []
    for i in range(64):
        h = i / 63
        angle = h * math.tau * 3
        radius = .65 * (1 - h) + .04
        positions.append((-2 + radius * math.cos(angle),
                          .2 + radius * math.sin(angle), .12 + h * 2.05))
    add_prop('left-tree', 'spiral-tree', 'c1', positions, 0, ['tall', 'outer'])
    positions = [(2 + .7 * math.cos(i * math.pi * (3 - math.sqrt(5))) * math.sqrt((i + .5) / 32),
                  .1, .48 + .35 * math.sin(i * math.pi * (3 - math.sqrt(5)))
                  * math.sqrt((i + .5) / 32)) for i in range(32)]
    add_prop('right-bush', 'bush', 'c1', positions, 64, ['low', 'outer'])
    positions = []
    for strand in range(8):
        angle = math.tau * strand / 8
        for row in range(12):
            h = row / 11
            radius = .78 * (1 - h) + .025
            positions.append((radius * math.cos(angle), -.3 + radius * math.sin(angle),
                              .12 + 2.45 * h))
    add_prop('center-tree', 'cone-tree', 'c2', positions, 0, ['tall', 'center'])
    positions = []
    for i in range(12):
        angle = math.tau * i / 12 + math.pi / 2
        radius = .22 if i % 2 == 0 else .1
        positions.append((radius * math.cos(angle), -.3, 2.87 + radius * math.sin(angle)))
    add_prop('center-star', 'star', 'c2', positions, 96, ['center', 'accent'])
    return {'schema_version': 1, 'name': 'Original demo: fictional garden', 'fps': FPS,
            'geometry': {'units': 'meters', 'view': 'front', 'estimated': True},
            'controllers': [
                {'id': 'c1', 'configured_pixels': 100, 'outputs': [
                    {'id': '1', 'start': 0, 'count': 64},
                    {'id': '2', 'start': 64, 'count': 36}]},
                {'id': 'c2', 'configured_pixels': 108,
                 'outputs': [{'id': '1', 'start': 0, 'count': 108}]}],
            'props': props, 'reserved_pixels': [{'controller': 'c1', 'start': 96, 'count': 4}]}


def make_midi(path):
    midi = mido.MidiFile(type=1, ticks_per_beat=480)
    conductor = mido.MidiTrack([
        mido.MetaMessage('track_name', name='Original exercise - conductor'),
        mido.MetaMessage('set_tempo', tempo=500000),
        mido.MetaMessage('time_signature', numerator=4, denominator=4),
        mido.MetaMessage('marker', text='A - blue and gold'),
        mido.MetaMessage('marker', text='B - red and green', time=7680),
        mido.MetaMessage('end_of_track', time=7680)])
    midi.tracks.append(conductor)
    patterns = [(60, 64, 67, 71, 69, 67, 64, 62),
                (65, 69, 72, 76, 74, 72, 69, 67),
                (57, 60, 64, 67, 65, 64, 60, 59),
                (55, 59, 62, 65, 64, 62, 59, 55)]
    for channel, name, count, step, length in [(0, 'Bell exercise', 64, .25, .16),
                                               (1, 'Soft bass', 32, .5, .34)]:
        events = []
        for i in range(count):
            bar = int(i * step / 2)
            pitch = (patterns[bar % 4][i % 8] + (12 if bar >= 4 else 0)
                     if channel == 0 else (48, 53, 45, 43)[bar % 4])
            start = round(i * step * 960)
            velocity = 84 if i % (8 if channel == 0 else 4) == 0 else 65
            events.extend([(start, mido.Message('note_on', channel=channel, note=pitch, velocity=velocity)),
                           (start + round(length * 960),
                            mido.Message('note_off', channel=channel, note=pitch))])
        track = mido.MidiTrack([mido.MetaMessage('track_name', name=name)])
        previous = 0
        for tick, message in sorted(events, key=lambda item: item[0]):
            track.append(message.copy(time=tick - previous))
            previous = tick
        track.append(mido.MetaMessage('end_of_track', time=15360 - previous))
        midi.tracks.append(track)
    midi.save(path)


def make_audio(path, notes):
    audio = array('f', [0]) * (SECONDS * SAMPLE_RATE)
    for note in notes:
        bass = note['channel'] == 1
        duration = min(note['duration_s'] + (.18 if bass else .3),
                       SECONDS - note['midi_start_s'])
        frequency = 440 * 2 ** ((note['pitch'] - 69) / 12)
        start = round(note['midi_start_s'] * SAMPLE_RATE)
        for j in range(min(round(duration * SAMPLE_RATE), len(audio) - start)):
            t = j / SAMPLE_RATE
            attack = min(1, t / .008)
            release = min(1, (duration - t) / .09)
            envelope = attack * release * math.exp(-t * (5 if bass else 8))
            tone = math.sin(math.tau * frequency * t)
            if not bass:
                tone += .23 * math.sin(math.tau * frequency * 2 * t)
            audio[start + j] += tone * envelope * note['velocity'] / 127 * (.65 if bass else .5)
    peak = max(abs(value) for value in audio)
    pcm = array('h', (round(value / peak * 19000) for value in audio))
    if sys.byteorder != 'little':
        pcm.byteswap()
    with wave.open(str(path), 'wb') as output:
        output.setparams((1, 2, SAMPLE_RATE, 0, 'NONE', 'not compressed'))
        output.writeframes(pcm.tobytes())


def compile_frames(scene, notes, mapping):
    notes = [dict(note, recording_s=mapping.recording_seconds(note['midi_start_s']))
             for note in notes]
    frames = []
    for number in range(FPS * SECONDS):
        t = number / FPS
        lead = max((n for n in notes if n['channel'] == 0 and n['recording_s'] <= t + 1e-9),
                   key=lambda n: n['recording_s'])
        age = max(0, t - lead['recording_s'])
        pulse = math.exp(-age * 7)
        beat = int(t / .5)
        tail = min(1, max(0, (SECONDS - t) / .09))
        colors = ((40, 135, 255), (255, 180, 52)) if t < 8 else ((240, 40, 62), (40, 240, 110))
        frame = bytearray(208 * 3)
        for prop in scene['props']:
            for i, pixel in enumerate(prop['pixels']):
                h = pixel['height_u']
                if prop['id'] == 'left-tree':
                    head = ((t % 2) / 2)
                    intensity = .08 + pulse * (.9 if abs(h - head) < .19 else .12)
                    if 4 <= t < 8:
                        intensity *= .35
                    color = colors[0 if beat % 4 < 2 else 1]
                elif prop['id'] == 'right-bush':
                    intensity = .08 + pulse * (.6 if int(t * 4) % 2 else .18)
                    color = colors[1]
                elif prop['id'] == 'center-tree':
                    strand = i // 12
                    if t < 4:
                        intensity = .05 + .12 * pulse
                    elif t < 8:
                        target = int((t - 4) * 4) % 8
                        intensity = .08 + pulse * (.85 if strand in (target, 7 - target) else .12)
                    elif t < 12:
                        band = (h * 3 + t * 1.5) % 1
                        intensity = .13 + pulse * (.85 if band < .34 else .16)
                    else:
                        target = int((t - 12) * 4) % 8
                        intensity = .12 + pulse * (.9 if strand in (target, (target + 1) % 8) else .12)
                    color = colors[(strand + beat // 4) % 2]
                else:
                    accent_age = t % 2
                    intensity = .06 + .9 * math.exp(-accent_age * 6)
                    color = colors[1]
                offset = (CONTROLLER_SPANS[pixel['controller']][0] + pixel['index']) * 3
                frame[offset:offset + 3] = bytes(min(255, max(0, round(c * intensity * tail))) for c in color)
        assert frame[96 * 3:100 * 3] == bytes(12), 'Reserved addresses must stay black'
        frames.append(bytes(frame))
    return frames


def render_frame(scene, frame, number):
    result = Image.new('RGB', (WIDTH, HEIGHT), '#070f20')
    draw = ImageDraw.Draw(result)
    font = ImageFont.load_default(size=22)
    small = ImageFont.load_default(size=16)
    t = number / FPS
    draw.text((24, 18), 'Music to Lights - AI Choreography', font=font, fill='#dce8ff')
    title = 'A  /  blue + gold' if t < 8 else 'B  /  red + green'
    draw.text((24, 49), 'Original exercise  |  ' + title, font=small, fill='#8599bd')
    draw.text((716, 24), f'{t:04.1f}s', font=small, fill='#dce8ff')
    draw.line((35, 398, 765, 398), fill='#23344e', width=1)
    points = []
    for prop in scene['props']:
        for pixel in prop['pixels']:
            x, depth, z = pixel['position']
            offset = (CONTROLLER_SPANS[pixel['controller']][0] + pixel['index']) * 3
            color = tuple(frame[offset:offset + 3])
            points.append((depth, 400 + x * 128, 390 - z * 95, color))
    # A front view projects some cone strands onto each other. Paint brighter
    # samples last so an unlit rear/front sample cannot erase a visible accent.
    for _, x, y, color in sorted(points, key=lambda point: sum(point[3])):
        glow = tuple(round(v * .18 + 3) for v in color)
        draw.ellipse((x - 6, y - 6, x + 6, y + 6), fill=glow)
        draw.ellipse((x - 2.8, y - 2.8, x + 2.8, y + 2.8), fill=color)
    for x, label in [(144, 'Spiral tree'), (400, 'Center tree + star'), (656, 'Bush')]:
        draw.text((x, 415), label, anchor='mt', font=small, fill='#8599bd')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=ROOT / 'build' / 'demo')
    parser.add_argument('--no-video', action='store_true', help='Skip optional FFmpeg MP4')
    args = parser.parse_args()
    out = args.out.resolve()
    # This demo only writes its generated filenames in the selected output folder.
    out.mkdir(parents=True, exist_ok=True)
    scene = make_scene()
    validation = validate(scene)
    assert validation['physical_pixels'] == 204
    save_json(out / 'scene.json', scene)
    make_midi(out / 'original.mid')
    analysis = analyze(out / 'original.mid', mido)
    analysis['source'] = 'original.mid'  # Keep generated examples portable.
    assert math.isclose(analysis['duration_s'], SECONDS, abs_tol=1e-9)
    assert len(analysis['notes']) == 96
    assert not analysis['warnings']
    save_json(out / 'midi-analysis.json', analysis)
    alignment = {'anchors': [{'midi_s': 0, 'recording_s': 0},
                             {'midi_s': SECONDS, 'recording_s': SECONDS}],
                 'evidence': 'MIDI and synthesized audio generated on the same clock'}
    save_json(out / 'alignment.json', alignment)
    cues = [
        {'recording_s': 0, 'section': 'A', 'foreground': 'left-tree',
         'motif': 'rising note-following sweep, bush answers', 'palette': ['blue', 'gold']},
        {'recording_s': 4, 'section': 'A2', 'foreground': 'center-tree',
         'motif': 'mirrored fans', 'palette': ['blue', 'gold']},
        {'recording_s': 8, 'section': 'B', 'foreground': 'center-tree',
         'motif': 'traveling bands, star on bar entrances', 'palette': ['red', 'green']},
        {'recording_s': 12, 'section': 'B2', 'foreground': 'whole scene',
         'motif': 'paired strand carousel with answering outer props', 'palette': ['red', 'green']},
        {'recording_s': 15.91, 'section': 'release', 'foreground': 'whole scene',
         'motif': 'short final decay', 'palette': ['red', 'green']}]
    save_json(out / 'cues.json', cues)
    mapping = RecordingMap(alignment['anchors'])
    frames = compile_frames(scene, analysis['notes'], mapping)
    assert len(frames) == 400 and all(len(f) == 208 * 3 for f in frames)
    (out / 'frames.rgb').write_bytes(b''.join(frames))
    make_audio(out / 'original.wav', analysis['notes'])
    with wave.open(str(out / 'original.wav'), 'rb') as audio:
        assert audio.getnframes() == SECONDS * SAMPLE_RATE
    gif = [render_frame(scene, frames[i], i) for i in range(0, len(frames), 2)]
    gif[0].save(out / 'preview.gif', save_all=True, append_images=gif[1:],
                duration=80, loop=0, optimize=False)
    gif[len(gif) // 3].save(out / 'preview-still.png')
    with Image.open(out / 'preview.gif') as image:
        assert image.n_frames == 200
        assert sum((image.seek(i) or image.info['duration']) for i in range(image.n_frames)) == 16000
    video = shutil.which('ffmpeg') if not args.no_video else None
    if video:
        command = [video, '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo',
                   '-pixel_format', 'rgb24', '-video_size', f'{WIDTH}x{HEIGHT}',
                   '-framerate', str(FPS), '-i', 'pipe:0', '-i', str(out / 'original.wav'),
                   '-c:v', 'libx264', '-preset', 'fast', '-crf', '22', '-pix_fmt', 'yuv420p',
                   '-c:a', 'aac', '-b:a', '128k', '-t', str(SECONDS),
                   '-movflags', '+faststart', str(out / 'preview.mp4')]
        process = subprocess.Popen(command, stdin=subprocess.PIPE)
        try:
            for i, frame in enumerate(frames):
                process.stdin.write(render_frame(scene, frame, i).tobytes())
            process.stdin.close()
            if process.wait() != 0:
                raise RuntimeError('FFmpeg encoding failed')
        except BaseException:
            process.kill()
            process.wait()
            raise
    names = ['scene.json', 'original.mid', 'original.wav', 'alignment.json',
             'midi-analysis.json', 'cues.json', 'frames.rgb', 'preview.gif', 'preview-still.png']
    if video:
        names.append('preview.mp4')
    manifest = {'duration_s': SECONDS, 'fps': FPS, 'frame_count': len(frames),
                'frame_format': 'RGB bytes; controller spans below; controller-local index order',
                'controller_spans': {key: {'start_pixel': start, 'count': count}
                                     for key, (start, count) in CONTROLLER_SPANS.items()},
                'scene_validation': validation, 'reserved_addresses_black': True,
                'audio_samples': SECONDS * SAMPLE_RATE, 'audio_sample_rate': SAMPLE_RATE,
                'gif_duration_ms': 16000, 'video_generated': bool(video),
                'sha256': {name: hashlib.sha256((out / name).read_bytes()).hexdigest() for name in names}}
    save_json(out / 'manifest.json', manifest)
    print(json.dumps({'output': str(out), 'frames': len(frames), 'scene': validation,
                      'video_generated': bool(video)}))


if __name__ == '__main__':
    main()
