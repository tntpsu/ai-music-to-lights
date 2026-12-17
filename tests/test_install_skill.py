"""Exercise installation in temporary roots; never touches user installations."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'install_skill.py'
NAMES = ('midi-light-choreography','light-show-review')


class InstallerTests(unittest.TestCase):
    def run_installer(self, directory, *args):
        return subprocess.run([sys.executable,str(SCRIPT),'--directory',str(directory),*args],
                              capture_output=True,text=True)

    def test_default_installs_both_with_resources(self):
        with tempfile.TemporaryDirectory() as folder:
            result=self.run_installer(folder)
            self.assertEqual(result.returncode,0,result.stderr)
            for name in NAMES:
                for relative in ('SKILL.md','agents/openai.yaml'):
                    self.assertEqual((Path(folder)/name/relative).read_bytes(),
                                     (ROOT/'skills'/name/relative).read_bytes())
            self.assertTrue((Path(folder)/NAMES[1]/'scripts/find_crossing_notes.py').is_file())

    def test_existing_skill_is_preserved_before_any_copy(self):
        with tempfile.TemporaryDirectory() as folder:
            existing=Path(folder)/NAMES[1];existing.mkdir()
            marker=existing/'SKILL.md';marker.write_text('local changes')
            result=self.run_installer(folder)
            self.assertNotEqual(result.returncode,0)
            self.assertEqual(marker.read_text(),'local changes')
            self.assertFalse((Path(folder)/NAMES[0]).exists())

    def test_selective_addition_and_invalid_selection(self):
        with tempfile.TemporaryDirectory() as folder:
            existing=Path(folder)/NAMES[0];existing.mkdir()
            result=self.run_installer(folder,'--skill',NAMES[1],'--skill',NAMES[1])
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertTrue((Path(folder)/NAMES[1]/'SKILL.md').is_file())
            bad=self.run_installer(folder,'--skill','unknown')
            self.assertNotEqual(bad.returncode,0)

    def test_dangling_symlink_is_not_replaced(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/NAMES[0]
            path.symlink_to(Path(folder)/'missing',target_is_directory=True)
            result=self.run_installer(folder)
            self.assertNotEqual(result.returncode,0)
            self.assertTrue(path.is_symlink())
            self.assertFalse((Path(folder)/NAMES[1]).exists())


if __name__ == '__main__':
    unittest.main()
