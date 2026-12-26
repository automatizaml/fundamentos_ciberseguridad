import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"codigo"))
import plan as p,evidencia as e,evaluacion as v,controles as c,integrador
from demo import NOW,DUE,REQ,AUTH,CRIT,EVID,POP,ROWS,ORIG,AFTER,chain
def raises(kind,fn):
    try:fn()
    except kind:return True
    return False
def tampered_chain():
    r,h=e.chain([{"id":"1","state":"OPEN"}]);r[0]["record"]["state"]="CLOSED";return e.verify_chain(r,h)

class Scope(unittest.TestCase):
    def test_allow(self):
        self.assertTrue(p.scope(REQ,AUTH,NOW)=="PLAN_ONLY")
    def test_cross(self):
        self.assertTrue(p.scope(REQ|{"tenant":"b"},AUTH,NOW)=="OUT_OF_SCOPE")
    def test_expired(self):
        self.assertTrue(p.scope(REQ,AUTH,DUE)=="EXPIRED")
    def test_self(self):
        self.assertTrue(p.scope(REQ,AUTH|{"owner":"r"},NOW)=="HOLD_AUTH")

    def test_owner_required(self):
        self.assertTrue(p.scope(REQ,AUTH|{"owner":None},NOW)=="HOLD_AUTH")

class Matrix(unittest.TestCase):
    def test_app(self):
        self.assertTrue(p.matrix([{"id":"C","types":["app"]}],[{"id":"a","type":"app"}])==[("C","a")])
    def test_db(self):
        self.assertTrue(p.matrix([{"id":"C","types":["app"]}],[{"id":"a","type":"db"}])==[])
    def test_duplicate(self):
        self.assertTrue(raises(ValueError,lambda:p.matrix([{"id":"C","types":[]}]*2,[])))

class Sample(unittest.TestCase):
    def test_count(self):
        self.assertTrue(len(p.sample(POP,2,29))==2)
    def test_repeat(self):
        self.assertTrue(p.sample(POP,2,29)==p.sample(POP[::-1],2,29))
    def test_oversize(self):
        self.assertTrue(raises(ValueError,lambda:p.sample(POP,5,29)))
    def test_duplicate(self):
        self.assertTrue(raises(ValueError,lambda:p.sample(["a","a"],1,29)))

class Stratified(unittest.TestCase):
    def test_quota(self):
        self.assertTrue(all(len(x)==1 for x in p.stratified(ROWS,{"a":1,"b":1},29).values()))
    def test_repeat(self):
        self.assertTrue(p.stratified(ROWS,{"a":1,"b":1},29)==p.stratified(ROWS[::-1],{"a":1,"b":1},29))
    def test_missing(self):
        self.assertTrue(raises(ValueError,lambda:p.stratified(ROWS,{"a":1},29)))

class ZeroUpper(unittest.TestCase):
    def test_n30(self):
        self.assertTrue(abs(p.zero_upper(30)-.09503385)<1e-6)
    def test_decrease(self):
        self.assertTrue(p.zero_upper(100)<p.zero_upper(30))
    def test_empty(self):
        self.assertTrue(raises(ValueError,lambda:p.zero_upper(0)))
    def test_invalid(self):
        self.assertTrue(raises(ValueError,lambda:p.zero_upper(10,1)))

class Deadline(unittest.TestCase):
    def test_due(self):
        self.assertTrue(p.deadline(NOW,NOW,"OPEN")=="OPEN")
    def test_overdue(self):
        self.assertTrue(p.deadline(DUE,NOW,"OPEN")=="OVERDUE")
    def test_closed(self):
        self.assertTrue(p.deadline(DUE,NOW,"CLOSED_VERIFIED")=="CLOSED")

class Manifest(unittest.TestCase):
    def test_sha(self):
        self.assertTrue(e.sha(b"abc")=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    def test_same(self):
        self.assertTrue(e.verify(e.manifest({"a":b"x"}),{"a":b"x"})=={"missing":[],"extra":[],"changed":[]})
    def test_change(self):
        self.assertTrue(e.verify(e.manifest({"a":b"x","b":b"y"}),{"a":b"z","c":b"x"})=={"missing":["b"],"extra":["c"],"changed":["a"]})
    def test_limit(self):
        self.assertTrue(raises(ValueError,lambda:e.sha(b"x"*65537)))

class Admissible(unittest.TestCase):
    def test_ok(self):
        self.assertTrue(e.admissible(EVID,CRIT,NOW,7)=="ADMISSIBLE")
    def test_wrong_scope(self):
        self.assertTrue(e.admissible(EVID|{"tenant":"b"},CRIT,NOW,7)=="WRONG_SCOPE")
    def test_old(self):
        self.assertTrue(e.admissible(EVID,CRIT,DUE,0)=="STALE")
    def test_version(self):
        self.assertTrue(e.admissible(EVID|{"version":"0"},CRIT,NOW,7)=="REVIEW")
    def test_future(self):
        self.assertTrue(e.admissible(EVID|{"captured":DUE},CRIT,NOW,7)=="FUTURE")

class Minimize(unittest.TestCase):
    def test_secret(self):
        self.assertTrue(e.minimize({"id":"x","secret":"fake"})=={"id":"x"})
    def test_length(self):
        self.assertTrue(e.minimize({"id":"x"*129})=={})
    def test_type(self):
        self.assertTrue(e.minimize({"id":["x"]})=={})

class Chain(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(chain()["valid"] is True)
    def test_truncate(self):
        self.assertTrue(chain()["truncated"] is False)
    def test_tamper(self):
        self.assertTrue(tampered_chain() is False)
    def test_duplicate(self):
        self.assertTrue(raises(ValueError,lambda:e.chain([{"id":"a"}]*2)))

class TestVerdict(unittest.TestCase):
    def test_positive(self):
        self.assertTrue(v.test_verdict("DENY","DENY","ADMISSIBLE")=="PASS")
    def test_negative(self):
        self.assertTrue(v.test_verdict("DENY","OK","ADMISSIBLE")=="FAIL")
    def test_stale(self):
        self.assertTrue(v.test_verdict("DENY","DENY","STALE")=="UNKNOWN")
    def test_type(self):
        self.assertTrue(v.test_verdict(True,1,"ADMISSIBLE")=="FAIL")

class ControlVerdict(unittest.TestCase):
    def test_pass(self):
        self.assertTrue(v.control_verdict(["a","b"],{"a":"PASS","b":"PASS"})=="PASS")
    def test_partial(self):
        self.assertTrue(v.control_verdict(["a","b"],{"a":"PASS"})=="PARTIAL")
    def test_fail(self):
        self.assertTrue(v.control_verdict(["a","b"],{"a":"FAIL"})=="FAIL")
    def test_na(self):
        self.assertTrue(v.control_verdict(["a"],{},False,True)=="NA")
    def test_na_unknown(self):
        self.assertTrue(v.control_verdict(["a"],{},False,False)=="UNKNOWN")

class Dashboard(unittest.TestCase):
    def test_coverage(self):
        self.assertTrue(v.dashboard(["PASS","FAIL","PARTIAL","UNKNOWN"])["conclusive_coverage"]==.5)
    def test_pass_all(self):
        self.assertTrue(v.dashboard(["PASS","FAIL","UNKNOWN"])["pass_of_applicable"]==1/3)
    def test_pass_concl(self):
        self.assertTrue(v.dashboard(["PASS","FAIL","UNKNOWN"])["pass_of_conclusive"]==.5)
    def test_empty(self):
        self.assertTrue(v.dashboard(["NA"])["pass_of_applicable"] is None)

class Priority(unittest.TestCase):
    def test_p1(self):
        self.assertTrue(v.priority("high","known","confirmed")=="P1")
    def test_uncertain(self):
        self.assertTrue(v.priority("high","unknown","unknown")=="P2_REVIEW")
    def test_low(self):
        self.assertTrue(v.priority("low","limited","confirmed")=="P3")

class Finding(unittest.TestCase):
    def test_state(self):
        self.assertTrue(v.finding("C","obs","expect","e","impact","owner")["state"]=="OPEN_REVIEW")
    def test_missing(self):
        self.assertTrue(raises(ValueError,lambda:v.finding("C","obs","expect","","impact","owner")))
    def test_owner(self):
        self.assertTrue(raises(ValueError,lambda:v.finding("C","obs","expect","e","impact","")))

class Retest(unittest.TestCase):
    def test_candidate(self):
        self.assertTrue(v.retest(ORIG,AFTER,["pos","neg"],True)=="CLOSED_CANDIDATE")
    def test_cross(self):
        self.assertTrue(v.retest(ORIG,AFTER|{"tenant":"b"},["pos"],True)=="WRONG_SCOPE")
    def test_stale(self):
        self.assertTrue(v.retest(ORIG,AFTER|{"version":"1"},["pos"],True)=="HOLD_EVIDENCE")
    def test_missing(self):
        self.assertTrue(v.retest(ORIG,AFTER|{"results":{"pos":"PASS"}},["pos","neg"],True)=="OPEN")
    def test_owner(self):
        self.assertTrue(v.retest(ORIG,AFTER,["pos","neg"],False)=="OPEN")

    def test_missing_version(self):
        self.assertTrue(v.retest(ORIG,AFTER|{"version":None},["pos","neg"],True)=="HOLD_EVIDENCE")

class Exception(unittest.TestCase):
    def test_expired(self):
        self.assertTrue(v.exception(NOW,NOW,"owner","control",True)=="EXPIRED")
    def test_review(self):
        self.assertTrue(v.exception(DUE,NOW,"owner","control",True)=="ACCEPTANCE_REVIEW")
    def test_no_control(self):
        self.assertTrue(v.exception(DUE,NOW,"owner","",True)=="HOLD")

class ConfigDiff(unittest.TestCase):
    def test_exact(self):
        self.assertTrue(c.config_diff({"a":True},{"a":True})["a"]["state"]=="PASS")
    def test_type(self):
        self.assertTrue(c.config_diff({"a":True},{"a":1})["a"]["state"]=="FAIL")
    def test_missing(self):
        self.assertTrue(c.config_diff({"a":True},{})["a"]["state"]=="UNKNOWN")
    def test_drift(self):
        self.assertTrue(c.config_diff({"a":"x"},{"a":"y"})["a"]["state"]=="FAIL")

class Permission(unittest.TestCase):
    def test_over(self):
        self.assertTrue(c.permission_matrix({"a":False},{"a":True})["over"]==["a"])
    def test_under(self):
        self.assertTrue(c.permission_matrix({"a":True},{"a":False})["under"]==["a"])
    def test_gap(self):
        self.assertTrue(c.permission_matrix({"a":True},{})["coverage"]=="GAP")
    def test_type(self):
        self.assertTrue(raises(ValueError,lambda:c.permission_matrix({"a":1},{"a":True})))

class Assets(unittest.TestCase):
    def test_missing(self):
        self.assertTrue(c.reconcile_assets(["a","b"],["a","c"])["missing"]==["b"])
    def test_extra(self):
        self.assertTrue(c.reconcile_assets(["a"],["b"])["unmanaged"]==["b"])
    def test_duplicate(self):
        self.assertTrue(raises(ValueError,lambda:c.reconcile_assets(["a","a"],[])))

class Dependency(unittest.TestCase):
    def test_drift(self):
        self.assertTrue(c.dependency_check({"a":"v1"},{"a":"v2"})["drift"]==["a"])
    def test_missing(self):
        self.assertTrue(c.dependency_check({"a":"v1"},{})["missing"]==["a"])
    def test_unexpected(self):
        self.assertTrue(c.dependency_check({},{"a":"v1"})["unexpected"]==["a"])

class Tenant(unittest.TestCase):
    def test_positive_a(self):
        self.assertTrue(c.tenant_contract()["a"]==("OK","signed"))
    def test_positive_b(self):
        self.assertTrue(c.tenant_contract()["b"]==("OK","pending"))
    def test_cross(self):
        self.assertTrue(c.tenant_contract()["cross"]==("DENY",None))
    def test_role(self):
        self.assertTrue(c.tenant_contract()["role"]==("DENY",None))
    def test_not_found(self):
        self.assertTrue(c.tenant_contract()["missing"]==("NOT_FOUND",None))

class Backup(unittest.TestCase):
    def test_exact(self):
        self.assertTrue(c.backup_contract()["exact"] is True)
    def test_integrity(self):
        self.assertTrue(c.backup_contract()["integrity"]=="ok")
    def test_snapshot(self):
        self.assertTrue(c.backup_contract()["actual"]==2 and c.backup_contract()["origin_later"]==3)

class Ledger(unittest.TestCase):
    def test_update(self):
        self.assertTrue(c.closure_ledger()["updated"]==1)
    def test_stale(self):
        self.assertTrue(c.closure_ledger()["stale"]==0)
    def test_cross(self):
        self.assertTrue(c.closure_ledger()["cross"]==0)
    def test_rollback(self):
        self.assertTrue(c.closure_ledger()["state"]==("RETESTED",1))

class Gate(unittest.TestCase):
    def test_hold(self):
        self.assertTrue(c.audit_gate({"a":"UNKNOWN"},["a"],True,True)["state"]=="HOLD")
    def test_owner(self):
        self.assertTrue(c.audit_gate({"a":"PASS"},["a"],True,False)["state"]=="HOLD")
    def test_candidate(self):
        self.assertTrue(c.audit_gate({"a":"PASS"},["a"],True,True)["state"]=="REVIEW_CANDIDATE")

    def test_no_critical(self):
        self.assertTrue(c.audit_gate({"a":"PASS"},[],True,True)["state"]=="HOLD")

class Integrator(unittest.TestCase):
    def test_six(self):
        self.assertTrue(integrador.run()["pairs"]==6)
    def test_states(self):
        self.assertTrue(integrador.run()["metrics"]["counts"]=={"PASS":2,"FAIL":2,"PARTIAL":1,"UNKNOWN":1,"NA":0})
    def test_coverage(self):
        self.assertTrue(integrador.run()["metrics"]["conclusive_coverage"]==4/6)
    def test_hold(self):
        self.assertTrue(integrador.run()["gate"]["state"]=="HOLD")
