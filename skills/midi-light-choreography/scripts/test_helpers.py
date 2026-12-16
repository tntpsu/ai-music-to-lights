"""Offline regression checks using generated MIDI and the example scene."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
from analyze_midi import analyze
from validate_scene import validate
from map_timing import RecordingMap


def rejected(function):
    try:
        function()
    except ValueError:
        return
    raise AssertionError('Invalid input was accepted')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--module-path',type=Path)
    args=parser.parse_args()
    if args.module_path:sys.path.insert(0,str(args.module_path.resolve()))
    import mido
    scene=json.loads((Path(__file__).resolve().parents[1]/'assets/example-scene.json').read_text())
    assert validate(scene)['physical_pixels']==24
    malformed=[]
    s=deepcopy(scene);s['props'][1]['pixels'][0]['index']=0;malformed.append(s)
    s=deepcopy(scene);s['reserved_pixels']=[];malformed.append(s)
    s=deepcopy(scene);s['reserved_pixels'][0]['start']=15;malformed.append(s)
    s=deepcopy(scene);s['props'][0]['pixels'][0]['index']=20;malformed.append(s)
    s=deepcopy(scene);s['props'][0]['pixels'][0]['controller']='missing';malformed.append(s)
    s=deepcopy(scene);s['props'][0]['pixels'][0]['index']=False;malformed.append(s)
    s=deepcopy(scene);s['props'][0]['pixels'][0]['position'][0]=float('nan');malformed.append(s)
    s=deepcopy(scene);s['controllers'][0]['outputs'][1]['start']=7;malformed.append(s)
    for s in malformed:rejected(lambda s=s:validate(s))
    timing=RecordingMap([{'midi_s':30,'recording_s':27.8},{'midi_s':60,'recording_s':57.7},{'midi_s':90,'recording_s':87.5}])
    assert abs(timing.recording_seconds(45)-42.75)<1e-9
    assert abs(timing.clocks(75,30)['preview_s']-42.6)<1e-9
    assert timing.recording_seconds(90)==87.5
    assert timing.clocks(45,50)['preview_s']==-7.25
    rejected(lambda:timing.recording_seconds(29.99))
    rejected(lambda:timing.recording_seconds(float('nan')))
    rejected(lambda:RecordingMap([{'midi_s':0,'recording_s':0},{'midi_s':0,'recording_s':1}]))
    rejected(lambda:RecordingMap([{'midi_s':0,'recording_s':0},{'midi_s':1,'recording_s':-1}]))
    rejected(lambda:RecordingMap([{'midi_s':0,'recording_s':0},{'midi_s':1,'recording_s':float('inf')}]))
    with tempfile.TemporaryDirectory() as folder:
        path=Path(folder)/'fixture.mid'
        midi=mido.MidiFile(type=1,ticks_per_beat=480)
        notes=mido.MidiTrack([
            mido.Message('note_on',note=60,velocity=90,time=0),
            mido.Message('note_on',note=60,velocity=70,time=120),
            mido.Message('note_off',note=60,time=120),
            mido.Message('note_on',note=64,velocity=80,time=240),
            mido.Message('note_on',note=60,velocity=0,time=0),
            mido.Message('note_off',note=64,time=480),
            mido.Message('control_change',control=64,value=127,time=0),
            mido.Message('note_on',note=67,velocity=80,time=0),
            mido.Message('note_off',note=72,time=0),
            mido.MetaMessage('end_of_track',time=240)])
        conductor=mido.MidiTrack([
            mido.MetaMessage('set_tempo',tempo=500000,time=0),
            mido.MetaMessage('time_signature',numerator=3,denominator=4,time=0),
            mido.MetaMessage('set_tempo',tempo=1000000,time=480),
            mido.MetaMessage('end_of_track',time=0)])
        midi.tracks.extend([notes,conductor]);midi.save(path)
        result=analyze(path,mido)
        assert result['duration_s']==2 and len(result['notes'])==4
        sixty=[n for n in result['notes'] if n['pitch']==60]
        assert [(n['midi_start_s'],n['midi_end_s']) for n in sixty]==[(0,.25),(.125,.5)]
        lead=next(n for n in result['notes'] if n['pitch']==64)
        assert (lead['midi_start_s'],lead['midi_end_s'])==(.5,1.5)
        assert next(n for n in result['notes'] if n['pitch']==67)['end_inferred']
        assert result['time_signatures'][0]['numerator']==3 and len(result['tempo_map'])==2
        assert result['sustain_pedal'][0]['midi_s']==1.5
        assert {w['kind'] for w in result['warnings']}=={'unmatched_note_releases','unclosed_notes_ended_at_file_end'}
        flat=mido.MidiFile(type=0,ticks_per_beat=480);flat.tracks.append(mido.merge_tracks(midi.tracks));flat.save(path)
        assert analyze(path,mido)['duration_s']==2
        independent=mido.MidiFile(type=2,ticks_per_beat=480);independent.tracks.extend(midi.tracks);independent.save(path)
        rejected(lambda:analyze(path,mido))
    print(json.dumps({'scene_positive_case':True,'invalid_scene_cases_rejected':len(malformed),
                      'tempo_change_outside_first_track':True,'meter_and_overlapping_notes':True,
                      'velocity_zero_release':True,'pedal_reported':True,'malformed_notes_reported':True,
                      'format_0_supported':True,'format_2_rejected':True,'explicit_three_clock_mapping':True,
                      'nonmonotone_anchors_and_unmeasured_extrapolation_rejected':True}))


if __name__=='__main__':main()
