import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from app.release_inventory import component_inventory,audit_summary
from app.supply import manifest
def dist(name,version):return SimpleNamespace(metadata={"Name":name},version=version)
class ReleaseContracts(unittest.TestCase):
    def test_components_deterministic_and_normalized(self):
        ds=[dist("A_pkg","1.0+local"),dist("B","2.0")]
        value=component_inventory(ds)
        self.assertEqual(value,component_inventory(ds[::-1]))
        self.assertEqual(value["components"][0]["name"],"a-pkg")
        self.assertEqual(value["components"][0]["purl"],"pkg:pypi/a-pkg@1.0%2Blocal")
    def test_duplicate_or_unsafe_rejected(self):
        for ds in ([dist("A_b","1"),dist("a-b","1")],[dist("x\nsecret","1")],[dist("x","a/path")],[]):
            with self.assertRaises(ValueError):component_inventory(ds)
    def test_clean_audit(self):
        inv=component_inventory([dist("p","1.0")]);r=audit_summary({"dependencies":[{"name":"p","version":"1.0","vulns":[]}]},inv)
        self.assertEqual(r["gate"],"PASS")
    def test_findings_skip_and_missing_hold(self):
        inv=component_inventory([dist("p","1.0")])
        for deps in ([],[{"name":"p","skip_reason":"fixture"}],[{"name":"p","version":"1.0","vulns":[{"id":"CVE-2000-0001"}]}]):
            self.assertEqual(audit_summary({"dependencies":deps},inv)["gate"],"HOLD")
    def test_public_advisory_diagnostics(self):
        inv=component_inventory([dist("p","1.0")])
        result=audit_summary({"dependencies":[{"name":"p","version":"1.0","vulns":[{"id":"CVE-2000-0001","fix_versions":["1.1"],"description":"must not be copied"}]}]},inv)
        self.assertEqual(result["advisories"],[{"package":"p","version":"1.0","id":"CVE-2000-0001","reported_fix_versions":["1.1"]}])
        self.assertEqual(result["gate"],"HOLD")
    def test_duplicate_advisory_reported_once_retains_fix_versions(self):
        inv=component_inventory([dist("p","1.0")])
        r=audit_summary({"dependencies":[{"name":"p","version":"1.0","vulns":[{"id":"CVE-2000-0001","fix_versions":["1.1"]},{"id":"CVE-2000-0001","fix_versions":["1.2"]}]}]},inv)
        self.assertEqual((r["findings"],r["reported_entries"],r["gate"]),(1,2,"HOLD"))
        self.assertEqual(r["advisories"][0]["reported_fix_versions"],["1.1","1.2"])
    def test_mismatched_versions_and_unknown_rejected(self):
        inv=component_inventory([dist("p","1.0")])
        for deps in ([{"name":"p","version":"0.9","vulns":[]}],[{"name":"q","version":"1.0","vulns":[]}],[{"name":"p","version":"1.0","vulns":[]},{"name":"p","version":"1.0","vulns":[]}]):
            with self.assertRaises(ValueError):audit_summary({"dependencies":deps},inv)
    def test_source_includes_web_shell_and_staging(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"app").mkdir();(p/"scripts").mkdir()
            for n in ("app/a.js","app/a.css","app/a.html","scripts/a.sh","compose.staging.yaml","compose.policy.yaml"):
                (p/n).write_text("fixture")
            result={x["path"] for x in manifest(p)["files"]}
            self.assertEqual(len(result),6)
