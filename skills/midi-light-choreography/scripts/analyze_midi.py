#!/usr/bin/env python3
"""Extract score timing for choreography. Requires mido; never changes the MIDI."""
import argparse
from collections import defaultdict, deque
import hashlib
import json
from pathlib import Path
import sys


def analyze(path, mido):
    midi = mido.MidiFile(path)
    if midi.type not in (0, 1) or midi.ticks_per_beat <= 0:
        raise ValueError('Use a format 0/1 MIDI with positive PPQN timing; format 2/SMPTE needs a separate adapter')
    events, tracks = [], []
    for ti, track in enumerate(midi.tracks):
        tick, names, channels = 0, [], set()
        for ei, msg in enumerate(track):
            tick += msg.time
            events.append((tick, ti, ei, msg))
            if msg.type == 'track_name':
                names.append(msg.name)
            if hasattr(msg, 'channel'):
                channels.add(msg.channel)
        tracks.append({'track': ti, 'names': names, 'channels': sorted(channels)})
    events.sort(key=lambda item: item[:3])
    tempo, previous_tick, seconds = 500000, 0, 0.0
    tempos = [{'tick': 0, 'midi_s': 0., 'us_per_quarter': tempo, 'bpm': 120., 'default': True}]
    signatures, programs, pedals, markers, notes = [], [], [], [], []
    active = defaultdict(deque)
    warnings = []
    unmatched, last_tempo_tick = 0, None
    for tick, ti, ei, msg in events:
        seconds += (tick - previous_tick) * tempo / (midi.ticks_per_beat * 1000000)
        previous_tick = tick
        if msg.type == 'set_tempo':
            if msg.tempo <= 0:
                raise ValueError('MIDI contains a nonpositive tempo')
            if last_tempo_tick == tick and tempo != msg.tempo:
                warnings.append({'kind': 'conflicting_tempos_at_same_tick', 'tick': tick,
                                 'resolution': 'last event in track/event order wins'})
            tempo, last_tempo_tick = msg.tempo, tick
            item = {'tick': tick, 'midi_s': seconds, 'us_per_quarter': tempo, 'bpm': 60000000/tempo, 'default': False}
            if tempos[-1]['tick'] == tick:
                tempos[-1] = item
            else:
                tempos.append(item)
        elif msg.type == 'time_signature':
            signatures.append({'tick': tick, 'midi_s': seconds, 'numerator': msg.numerator,
                               'denominator': msg.denominator, 'clocks_per_click': msg.clocks_per_click})
        elif msg.type == 'program_change':
            programs.append({'track': ti, 'channel': msg.channel, 'midi_s': seconds, 'program': msg.program})
        elif msg.type == 'control_change' and msg.control == 64:
            pedals.append({'track': ti, 'channel': msg.channel, 'midi_s': seconds, 'value': msg.value})
        elif msg.type in ('marker', 'cue_marker', 'text', 'lyrics'):
            markers.append({'track': ti, 'type': msg.type, 'midi_s': seconds, 'text': msg.text})
        elif msg.type == 'note_on' and msg.velocity:
            note = {'track': ti, 'channel': msg.channel, 'pitch': msg.note, 'velocity': msg.velocity,
                    'start_tick': tick, 'midi_start_s': seconds}
            active[(ti, msg.channel, msg.note)].append(note)
        elif msg.type == 'note_off' or (msg.type == 'note_on' and not msg.velocity):
            queue = active[(ti, msg.channel, msg.note)]
            if queue:
                note = queue.popleft()
                note.update(end_tick=tick, midi_end_s=seconds,
                            duration_s=seconds-note['midi_start_s'], end_inferred=False)
                notes.append(note)
            else:
                unmatched += 1
    unclosed = 0
    for queue in active.values():
        for note in queue:
            note.update(end_tick=previous_tick, midi_end_s=seconds,
                        duration_s=seconds-note['midi_start_s'], end_inferred=True)
            notes.append(note)
            unclosed += 1
    if unmatched:
        warnings.append({'kind': 'unmatched_note_releases', 'count': unmatched})
    if unclosed:
        warnings.append({'kind': 'unclosed_notes_ended_at_file_end', 'count': unclosed})
    if not signatures:
        warnings.append({'kind': 'no_time_signature', 'meaning': 'Do not infer the musical meter from this file alone'})
    notes.sort(key=lambda n: (n['midi_start_s'], n['track'], n['channel'], n['pitch']))
    for track in tracks:
        selected = [n for n in notes if n['track'] == track['track']]
        track.update(note_count=len(selected),
                     pitch_range=[min(n['pitch'] for n in selected), max(n['pitch'] for n in selected)] if selected else None,
                     first_note_s=min((n['midi_start_s'] for n in selected), default=None),
                     last_release_s=max((n['midi_end_s'] for n in selected), default=None))
    path = Path(path)
    return {'schema_version': 1, 'source': str(path.resolve()), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'format': midi.type, 'ticks_per_beat': midi.ticks_per_beat, 'duration_s': seconds,
            'note_duration_semantics': 'encoded key duration; sustain pedal is reported but not applied',
            'note_pairing': 'FIFO within track/channel/pitch; cross-track releases are reported as unmatched',
            'tempo_map': tempos, 'time_signatures': signatures, 'tracks': tracks,
            'program_changes': programs, 'sustain_pedal': pedals, 'markers': markers,
            'notes': notes, 'warnings': warnings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('midi', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--module-path', type=Path, help='Existing directory containing the mido package')
    args = parser.parse_args()
    if args.out.resolve() == args.midi.resolve():
        parser.error('Output must differ from the MIDI input')
    if args.module_path:
        sys.path.insert(0, str(args.module_path.resolve()))
    try:
        import mido
    except ImportError:
        parser.error('mido is required. Use its installed Python environment or --module-path with an existing project vendor directory')
    try:
        result = analyze(args.midi, mido)
        args.out.write_text(json.dumps(result, indent=2)+'\n')
    except (OSError, ValueError, EOFError) as error:
        parser.exit(1, str(error)+'\n')
    print(json.dumps({'output': str(args.out), 'duration_s': result['duration_s'], 'tracks': len(result['tracks']),
                      'notes': len(result['notes']), 'tempo_changes': len(result['tempo_map']), 'warnings': result['warnings']}))


if __name__ == '__main__':
    main()
