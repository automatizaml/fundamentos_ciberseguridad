import tempfile,unittest
from pathlib import Path
from app.supply import manifest,compare,sign_demo,verify,packages,ROOT
class Supply(unittest.TestCase):
    def test_manifest_stable(self):self.assertEqual(manifest(),manifest())
    def test_manifest_private_excluded(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"app").mkdir();(p/"app/a.py").write_text("x=1")
            (p/".lab32").mkdir();(p/".lab32/keys.json").write_text("FICTICIO")
            m=manifest(p);self.assertEqual([x["path"] for x in m["files"]],["app/a.py"])
    def test_manifest_modified(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"app").mkdir();f=p/"app/a.py";f.write_text("x=1");m=manifest(p);f.write_text("x=2")
            self.assertFalse(compare(m,p))
    def test_manifest_added(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"app").mkdir();m=manifest(p);(p/"app/b.py").write_text("pass")
            self.assertFalse(compare(m,p))
    def test_manifest_link_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"app").mkdir();(p/"outside").write_text("fixture");(p/"app/a.py").symlink_to(p/"outside")
            with self.assertRaises(ValueError):manifest(p)
    def test_signature(self):
        x={"fixture":1};p,s=sign_demo(x);self.assertTrue(verify(x,p,s))
        self.assertFalse(verify({"fixture":2},p,s))
    def test_wrong_key(self):
        x={"fixture":1};p,s=sign_demo(x);q,_=sign_demo(x);self.assertFalse(verify(x,q,s))
    def test_pin_inventory(self):
        obs=packages();self.assertGreater(len(obs),10);self.assertIn("fastapi",{x["name"] for x in obs})
