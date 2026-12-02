import subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class VendorActivation(unittest.TestCase):
 def test_snapshot(self):
  with tempfile.TemporaryDirectory() as d:
   cmd=[sys.executable,'scripts/activate_vendor.py','install','--project',d,'--anthropic-snapshot']
   a=subprocess.run(cmd,cwd=ROOT,check=True,text=True,capture_output=True)
   self.assertIn('COPIED_FOR_LOCAL_ACTIVATION',a.stdout)
   p=Path(d)/'.agents/skills/frontend-design'
   self.assertEqual((p/'SKILL.md').read_bytes(),(ROOT/'vendor-snapshots/anthropic/frontend-design/SKILL.md').read_bytes())
   self.assertTrue((p/'LICENSE.txt').is_file())
   b=subprocess.run(cmd,cwd=ROOT,check=True,text=True,capture_output=True)
   self.assertIn('SKIPPED_COLLISION',b.stdout)
 def test_missing_review(self):
  with tempfile.TemporaryDirectory() as d:
   p=subprocess.run([sys.executable,'scripts/activate_vendor.py','install','--project',d,'--source','emil-design-engineering','--path','skills/animate'],cwd=ROOT,capture_output=True)
   self.assertNotEqual(p.returncode,0)
if __name__=='__main__':unittest.main(verbosity=2)
