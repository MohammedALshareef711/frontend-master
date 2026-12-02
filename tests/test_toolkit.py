import json, subprocess, sys, tempfile, unittest, urllib.request, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ToolkitTests(unittest.TestCase):
 def test_validate(self):
  p=subprocess.run([sys.executable,'scripts/toolkit.py','validate'],cwd=ROOT,capture_output=True,text=True,check=True)
  self.assertIn('77 skill structures',p.stdout)
 def test_install_non_overwriting(self):
  with tempfile.TemporaryDirectory() as dest:
   cmd=[sys.executable,'scripts/toolkit.py','install-into-project',dest]
   subprocess.run(cmd,cwd=ROOT,check=True,capture_output=True)
   path=Path(dest)/'.agents/skills/frontend-master-orchestrator/SKILL.md'
   path.write_text('existing user file',encoding='utf-8')
   p=subprocess.run(cmd,cwd=ROOT,check=True,capture_output=True,text=True)
   self.assertIn('77 existing preserved',p.stdout)
   self.assertEqual(path.read_text(encoding='utf-8'),'existing user file')
   self.assertEqual(len(list((Path(dest)/'.agents/skills').glob('*/SKILL.md'))),77)
 def test_catalog(self):
  sources=json.loads((ROOT/'SOURCES.json').read_text());self.assertEqual(len(sources),64)
  self.assertEqual(sum(s['category']=='skills' for s in sources),7)
  self.assertEqual(sum(s['category']=='mcp' for s in sources),6)
  self.assertTrue(all(s['status'] in ('DOCUMENTED','PENDING','PINNED_SUBMODULE') for s in sources))
 def test_serve(self):
  proc=subprocess.Popen([sys.executable,'scripts/toolkit.py','serve','--port','8767'],cwd=ROOT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  try:
   for _ in range(30):
    try:
     with urllib.request.urlopen('http://127.0.0.1:8767/showcases/',timeout=1) as res: self.assertIn(b'Frontend Master',res.read())
     break
    except OSError:time.sleep(.1)
   else:self.fail('Server unavailable')
   with urllib.request.urlopen('http://127.0.0.1:8767/SKILLS_REGISTRY.json') as res:self.assertEqual(len(json.load(res)),77)
  finally:proc.terminate();proc.wait(timeout=10)
if __name__=='__main__':unittest.main(verbosity=2)
