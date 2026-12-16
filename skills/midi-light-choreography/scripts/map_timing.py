"""Validate and interpolate explicit MIDI-to-recording anchors without guessing."""
import argparse
from bisect import bisect_right
import json
import math
from pathlib import Path


def finite(value,label):
    if type(value) not in (int,float) or not math.isfinite(value):
        raise ValueError(label+' must be a finite number')
    return float(value)


class RecordingMap:
    def __init__(self,anchors):
        if not isinstance(anchors,list) or len(anchors)<2:
            raise ValueError('At least two anchors with midi_s and recording_s are required')
        self.midi=[];self.recording=[]
        for anchor in anchors:
            if not isinstance(anchor,dict):raise ValueError('Each anchor must be an object')
            m=finite(anchor.get('midi_s'),'midi_s');a=finite(anchor.get('recording_s'),'recording_s')
            if self.midi and (m<=self.midi[-1] or a<=self.recording[-1]):
                raise ValueError('MIDI and recording anchor times must both strictly increase')
            self.midi.append(m);self.recording.append(a)

    def recording_seconds(self,midi_s):
        t=finite(midi_s,'MIDI query')
        if not self.midi[0]<=t<=self.midi[-1]:
            raise ValueError('MIDI query is outside the measured alignment range; add a supported anchor instead of silently extrapolating')
        j=min(len(self.midi)-2,max(0,bisect_right(self.midi,t)-1))
        alpha=(t-self.midi[j])/(self.midi[j+1]-self.midi[j])
        return self.recording[j]+alpha*(self.recording[j+1]-self.recording[j])

    def clocks(self,midi_s,excerpt_start_s):
        recording=self.recording_seconds(midi_s)
        return {'midi_s':float(midi_s),'recording_s':recording,
                'preview_s':recording-finite(excerpt_start_s,'excerpt_start_s')}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('alignment',type=Path,help='JSON with an anchors array of midi_s/recording_s objects')
    parser.add_argument('--midi-seconds',type=float,nargs='+',required=True)
    parser.add_argument('--excerpt-start',type=float,required=True)
    args=parser.parse_args()
    try:
        data=json.loads(args.alignment.read_text());mapping=RecordingMap(data['anchors'])
        print(json.dumps([mapping.clocks(t,args.excerpt_start) for t in args.midi_seconds]))
    except (OSError,ValueError,KeyError) as error:parser.exit(1,str(error)+'\n')


if __name__=='__main__':main()
