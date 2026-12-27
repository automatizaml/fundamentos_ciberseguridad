import json,unittest,copy
from pathlib import Path
import yaml
from app.ops import slo,recovery,incident,gate,compose_findings,ROOT

class Operations(unittest.TestCase):
    def test_slo_good(self): self.assertEqual(slo(1000,999,.999)["status"],"OK")
    def test_slo_breach(self): self.assertEqual(slo(1000,998,.999)["status"],"BREACH")
    def test_slo_no_data(self): self.assertEqual(slo(0,0,.99)["status"],"NO_DATA")
    def test_slo_invalid(self):
        with self.assertRaises(ValueError):slo(1,2,.99)
    def test_slo_invalid_target(self):
        with self.assertRaises(ValueError):slo(1,1,0)
    def test_slo_full(self): self.assertIsNone(slo(10,10,1)["burn"])
    def test_slo_bool(self):
        with self.assertRaises(ValueError):slo(True,1,.99)
    def test_recovery(self):
        x=recovery("2026-12-26T10:00:00-03:00","2026-12-26T10:15:00-03:00","2026-12-26T09:57:00-03:00",1200,300,True)
        self.assertEqual(x,{"rto_observed":900,"rpo_observed":180,"status":"PASA_MODELO"})
    def test_recovery_func_false(self):self.assertEqual(recovery("2026-12-26T10:00:00Z","2026-12-26T10:01:00Z","2026-12-26T09:59:00Z",120,120,False)["status"],"HOLD")
    def test_recovery_rpo(self):self.assertEqual(recovery("2026-12-26T10:00:00Z","2026-12-26T10:01:00Z","2026-12-26T09:59:00Z",120,30,True)["status"],"HOLD")
    def test_recovery_naive(self):
        with self.assertRaises(ValueError):recovery("2026-12-26T10:00:00","2026-12-26T10:01:00Z","2026-12-26T09:59:00Z",120,120,True)
    def test_incident(self):self.assertEqual(incident("triaged","contained","ROL"),"CANDIDATE")
    def test_incident_skip(self):self.assertEqual(incident("detected","reviewed","ROL"),"HOLD")
    def test_incident_no_owner(self):self.assertEqual(incident("triaged","contained",""),"HOLD")
    def test_gate(self):
        data=json.loads((ROOT/"fixtures/ops.json").read_text())["gate"]
        self.assertEqual(gate(**data)["status"],"HOLD")
        self.assertEqual(set(gate(**data)["pending"]),{"native-rls","compose-runtime","legal-review"})
    def test_gate_missing(self):self.assertEqual(gate(["A"],{},"2026-12-27T13:00:00Z")["pending"],{"A":"MISSING"})
    def test_gate_empty(self):self.assertEqual(gate([],{},"2026-12-27T13:00:00Z")["status"],"HOLD")
    def test_gate_stale(self):
        data=json.loads((ROOT/"fixtures/ops.json").read_text())["gate"];data["now"]="2026-12-29T13:00:00Z"
        self.assertEqual(gate(**data)["pending"]["api-asgi"],"STALE_OR_FUTURE")
    def test_gate_scope(self):
        data=json.loads((ROOT/"fixtures/ops.json").read_text())["gate"];data["observations"]["api-asgi"]["scope"]="local-only"
        self.assertEqual(gate(**data)["pending"]["api-asgi"],"WRONG_SCOPE")
    def test_gate_no_evidence(self):
        data=json.loads((ROOT/"fixtures/ops.json").read_text())["gate"];data["observations"]["api-asgi"]["sha256"]="invalid"
        self.assertEqual(gate(**data)["pending"]["api-asgi"],"NO_EVIDENCE")
    def test_gate_human(self):
        data=json.loads((ROOT/"fixtures/ops.json").read_text())["gate"];o=data["observations"]["api-asgi"]
        self.assertEqual(gate(["A"],{"A":o},data["now"])["status"],"HUMAN_REVIEW_REQUIRED")
    def test_gate_duplicate(self):
        with self.assertRaises(ValueError):gate(["A","A"],{},"2026-12-27T13:00:00Z")
    def test_compose(self):self.assertEqual(compose_findings(yaml.safe_load((ROOT/"compose.yaml").read_text())),[])
    def test_compose_mutations(self):
        original=yaml.safe_load((ROOT/"compose.yaml").read_text())
        for key,val,expected in [("ports",["0.0.0.0:8000:8000"],"api:published"),("privileged",True,"api:privileged"),("read_only",False,"api:rootfs"),("cap_drop",[],"api:caps"),("security_opt",[],"api:nnp"),("network_mode","host","api:hostnet"),("user","root","api:user"),("volumes",["/var/run/docker.sock:/var/run/docker.sock"],"api:socket")]:
            with self.subTest(key=key):
                x=copy.deepcopy(original);x["services"]["api"][key]=val;self.assertIn(expected,compose_findings(x))
    def test_compose_edge_mutations(self):
        x=yaml.safe_load((ROOT/"compose.yaml").read_text());x["services"]["edge"]["ports"]=["8443:8443"];x["networks"]["private"]["internal"]=False
        self.assertEqual(compose_findings(x),["edge:binding","private:egress"])
    def test_config_parse(self):
        for p in (ROOT/"compose.postgres.yaml",ROOT/"infra/observabilidad/prometheus.yml",ROOT/"infra/observabilidad/rules.yml",ROOT/"infra/ci/ci-reference.yml"):
            with self.subTest(p=p.name):self.assertIsInstance(yaml.safe_load(p.read_text()),dict)
