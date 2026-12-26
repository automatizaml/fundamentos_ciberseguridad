import json,sys
import plan as p,evidencia as e,evaluacion as v,controles as c,integrador
NOW="2026-12-26T12:00:00Z";DUE="2026-12-27T12:00:00Z"
REQ={"asset":"api-a","tenant":"a","environment":"lab","method":"TEST","reviewer":"r"}
AUTH={"asset":"api-a","assets":["api-a"],"tenant":"a","environment":"lab","methods":["TEST"],"owner":"o","approved":True,"expires":DUE}
CRIT={"tenant":"a","asset":"api-a","criterion":"C1","environment":"lab","methods":["TEST"],"version":"1"}
EVID={k:CRIT[k] for k in ("tenant","asset","criterion","environment","version")}|{"method":"TEST","ref":"e1","integrity":True,"captured":NOW}
POP=["a1","a2","a3","a4"]
ROWS=[{"id":"a1","group":"a"},{"id":"a2","group":"a"},{"id":"b1","group":"b"},{"id":"b2","group":"b"}]
ORIG={"criterion":"C1","asset":"api-a","tenant":"a","version":"1"}
AFTER=ORIG|{"version":"2","ref":"ret1","results":{"pos":"PASS","neg":"PASS"}}
def chain():
    r,h=e.chain([{"id":"1","state":"OPEN"},{"id":"2","state":"REVIEW"}])
    return {"valid":e.verify_chain(r,h),"truncated":e.verify_chain(r[:-1],h),"head":h}
DEMO={
 "scope":lambda:p.scope(REQ,AUTH,NOW),
 "matrix":lambda:p.matrix([{"id":"C1","types":["app"]}],[{"id":"app","type":"app"},{"id":"db","type":"db"}]),
 "sample":lambda:p.sample(POP,2,29),
 "stratified":lambda:p.stratified(ROWS,{"a":1,"b":1},29),
 "zero_upper":lambda:{"n30":p.zero_upper(30),"n100":p.zero_upper(100)},
 "deadline":lambda:p.deadline(DUE,NOW,"OPEN"),
 "manifest":lambda:e.verify(e.manifest({"a":b"x","b":b"y"}),{"a":b"z","c":b"x"}),
 "admissible":lambda:e.admissible(EVID,CRIT,NOW,7),
 "minimize":lambda:e.minimize({"id":"f1","tenant":"a","secret":"discard","status":"FAIL"}),
 "chain":chain,
 "test_verdict":lambda:[v.test_verdict("DENY","DENY","ADMISSIBLE"),v.test_verdict("DENY","OK","ADMISSIBLE"),v.test_verdict("DENY","DENY","STALE")],
 "control_verdict":lambda:[v.control_verdict(["pos","neg"],{"pos":"PASS"}),v.control_verdict(["pos","neg"],{"pos":"PASS","neg":"FAIL"})],
 "dashboard":lambda:v.dashboard(["PASS","PASS","FAIL","FAIL","PARTIAL","UNKNOWN"]),
 "priority":lambda:v.priority("high","known","confirmed"),
 "finding":lambda:v.finding("C1","negative returned OK","DENY","e1","tenant exposure hypothetical","owner"),
 "retest":lambda:v.retest(ORIG,AFTER,["pos","neg"],True),
 "exception":lambda:v.exception(DUE,NOW,"owner","control alternate",True),
 "config_diff":lambda:c.config_diff({"mfa":True,"scope":"sandbox","logging":True},{"mfa":False,"scope":"sandbox"}),
 "permission_matrix":lambda:c.permission_matrix({"a:read":True,"b:read":False},{"a:read":True,"b:read":True}),
 "reconcile_assets":lambda:c.reconcile_assets(["api","db"],["api","extra"]),
 "dependency_check":lambda:c.dependency_check({"app":"v1","db":"v1"},{"app":"v2","other":"v1"}),
 "tenant_contract":c.tenant_contract,
 "backup_contract":c.backup_contract,
 "closure_ledger":c.closure_ledger,
 "audit_gate":lambda:c.audit_gate({"C1":"PASS","C2":"UNKNOWN"},["C2"],True,False),
 "integrador":integrador.run
}
if __name__=="__main__":
    if len(sys.argv)!=2 or sys.argv[1] not in DEMO:raise SystemExit("Elija: "+", ".join(DEMO))
    print(json.dumps(DEMO[sys.argv[1]](),ensure_ascii=False,sort_keys=True))
