"""Original, hardware-free cases for the review helper's actual scope."""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills' / 'light-show-review'
SCRIPT = SKILL / 'scripts' / 'find_crossing_notes.py'
spec = importlib.util.spec_from_file_location('crossing_notes', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
scan = module.find_crossing_notes


class HandoffTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SKILL / 'assets' / 'handoff-example.json').read_text())

    def test_carry_and_exact_boundary_attacks(self):
        result = scan(self.data)
        self.assertEqual(result['crossing_note_boundary_pairs'], 1)
        carry = result['boundaries'][0]['crossing_notes']
        self.assertEqual([n['note_id'] for n in carry], ['held-lead'])
        self.assertEqual(carry[0]['release_frame'], 58)
        self.assertEqual(result['boundaries'][1]['crossing_notes'], [])

    def test_exact_releases_negative_starts_and_overlap(self):
        self.data['notes'] += [
            dict(id='ends-at-join', start_s=1, end_s=2),
            dict(id='excerpt-carry', start_s=-.5, end_s=2.25),
            dict(id='overlap', start_s=1.8, end_s=2.4),
            dict(id='grace', start_s=2, end_s=2)]
        carry = scan(self.data)['boundaries'][0]['crossing_notes']
        self.assertEqual({n['note_id'] for n in carry}, {'held-lead','excerpt-carry','overlap'})
        self.assertEqual(next(n for n in carry if n['note_id']=='excerpt-carry')['release_frame'], 57)

    def test_unordered_inputs_and_subframe_quantization(self):
        self.data['notes'].reverse()
        self.data['boundaries'].reverse()
        self.data['boundaries'][1]['at_s'] = 2.001
        result = scan(self.data)
        self.assertEqual(result['boundaries'][0]['first_frame'], 51)
        self.assertEqual(module.first_frame(0, 25), 0)
        self.assertEqual(module.first_frame(2.32, 25), 58)

    def test_empty_scan_is_valid_but_does_not_prove_frames(self):
        self.data['notes'] = []
        self.assertEqual(scan(self.data)['crossing_note_boundary_pairs'], 0)

    def test_rejects_invalid_clocks_numbers_and_shapes(self):
        for key, value in [('clock','midi'), ('fps',False), ('fps',0),
                           ('fps',float('inf')), ('notes',{}), ('boundaries',None)]:
            with self.subTest(key=key,value=value), self.assertRaises(ValueError):
                scan(dict(self.data, **{key:value}))
        for row in [None,dict(id='x',start_s=2,end_s=1),
                    dict(id='x',start_s=float('nan'),end_s=3),
                    dict(id='x',start_s=1,end_s=1e308),
                    dict(id='',start_s=1,end_s=3)]:
            data=deepcopy(self.data);data['notes']=[row]
            with self.subTest(row=row), self.assertRaises(ValueError):scan(data)
        data=dict(self.data,fps=1,notes=[dict(id='x',start_s=-1e308,end_s=1e308)])
        with self.assertRaises(ValueError):scan(data)
        data=deepcopy(self.data);data['notes'].append(data['notes'][0])
        with self.assertRaises(ValueError):scan(data)
        for boundary in [None,dict(label='',at_s=2),dict(label='a',at_s=True)]:
            with self.assertRaises(ValueError):scan(dict(self.data,boundaries=[boundary]))

    def test_cli_reports_candidates_and_rejects_bad_input(self):
        good=subprocess.run([sys.executable,str(SCRIPT),str(SKILL/'assets/handoff-example.json')],
                            capture_output=True,text=True)
        self.assertEqual(good.returncode,0,good.stderr)
        self.assertEqual(json.loads(good.stdout)['crossing_note_boundary_pairs'],1)
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'bad.json';path.write_text('{"clock":"midi"}')
            bad=subprocess.run([sys.executable,str(SCRIPT),str(path)],capture_output=True,text=True)
            self.assertNotEqual(bad.returncode,0)
            self.assertIn('clock',bad.stderr)


if __name__ == '__main__':
    unittest.main()
