"""Comprobación de modelos/fixtures propios, nunca inspecciona servicios reales."""
from contextlib import closing
import sqlite3,tempfile
from pathlib import Path
def config_diff(expected,observed):
    return {k:{"expected":v,"observed":observed.get(k),"state":"UNKNOWN" if k not in observed else "PASS" if type(v)==type(observed[k]) and v==observed[k] else "FAIL"} for k,v in expected.items()}
def permission_matrix(expected,actual):
    if set(expected)!=set(actual):return {"coverage":"GAP","unexpected":sorted(set(actual)-set(expected)),"missing":sorted(set(expected)-set(actual))}
    if any(type(x)!=bool for x in [*expected.values(),*actual.values()]):raise ValueError("bool")
    return {"coverage":"COMPLETE_MODEL","over":sorted(k for k,v in expected.items() if not v and actual[k]),"under":sorted(k for k,v in expected.items() if v and not actual[k])}
def reconcile_assets(expected,observed):
    a=set(expected);b=set(observed)
    if len(a)!=len(expected) or len(b)!=len(observed):raise ValueError("duplicate")
    return {"missing":sorted(a-b),"unmanaged":sorted(b-a),"matched":sorted(a&b)}
def dependency_check(release,inventory):
    keys=set(release);actual=set(inventory)
    return {"missing":sorted(keys-actual),"unexpected":sorted(actual-keys),"drift":sorted(k for k in keys&actual if release[k]!=inventory[k])}
def tenant_contract():
    """SQLite SQLite real, modelo de acceso en capa app, no RLS nativo."""
    with closing(sqlite3.connect(":memory:")) as c:
        c.execute("CREATE TABLE doc(tenant TEXT,id TEXT,status TEXT,PRIMARY KEY(tenant,id))")
        c.executemany("INSERT INTO doc VALUES (?,?,?)",[("a","d1","signed"),("b","d1","pending")]);c.commit()
        def get(bound,requested,id,role):
            if bound!=requested or role!="reader":return "DENY",None
            row=c.execute("SELECT status FROM doc WHERE tenant=? AND id=?",(bound,id)).fetchone()
            return ("OK",row[0]) if row else ("NOT_FOUND",None)
        return {"a":get("a","a","d1","reader"),"b":get("b","b","d1","reader"),"cross":get("a","b","d1","reader"),"role":get("a","a","d1","guest"),"missing":get("a","a","d2","reader")}
def backup_contract():
    with tempfile.TemporaryDirectory() as d:
        a=Path(d)/"a.sqlite";b=Path(d)/"b.sqlite"
        for p in (a,b):
            with p.open("xb"):pass
        with closing(sqlite3.connect(a)) as src,closing(sqlite3.connect(b)) as dest:
            src.execute("CREATE TABLE item(tenant TEXT,id TEXT,value INTEGER,PRIMARY KEY(tenant,id))")
            src.executemany("INSERT INTO item VALUES (?,?,?)",[("a","i1",10),("b","i1",5)]);src.commit()
            expected=src.execute("SELECT * FROM item ORDER BY tenant,id").fetchall()
            src.backup(dest)
            src.execute("INSERT INTO item VALUES ('a','i2',20)");src.commit()
            actual=dest.execute("SELECT * FROM item ORDER BY tenant,id").fetchall()
            return {"expected":len(expected),"actual":len(actual),"origin_later":src.execute("SELECT count(*) FROM item").fetchone()[0],"exact":expected==actual,"integrity":dest.execute("PRAGMA integrity_check").fetchone()[0]}
def closure_ledger():
    with closing(sqlite3.connect(":memory:")) as c:
        c.execute("CREATE TABLE f(id TEXT PRIMARY KEY,tenant TEXT,state TEXT,v INTEGER)")
        c.execute("INSERT INTO f VALUES ('f1','a','OPEN',0)");c.commit()
        q="UPDATE f SET state='RETESTED',v=v+1 WHERE id=? AND tenant=? AND state='OPEN' AND v=?"
        with c:ok=c.execute(q,("f1","a",0)).rowcount
        with c:stale=c.execute(q,("f1","a",0)).rowcount
        with c:cross=c.execute(q,("f1","b",1)).rowcount
        try:
            with c:
                c.execute("UPDATE f SET state='TEMP'")
                raise ValueError("simulated failure")
        except ValueError:pass
        return {"updated":ok,"stale":stale,"cross":cross,"state":c.execute("SELECT state,v FROM f").fetchone()}
def audit_gate(controls,critical,scope_ok,owner_review):
    if not controls or not critical: return {"state":"HOLD","critical_not_pass":sorted(set(critical))}
    missing=sorted(k for k in critical if controls.get(k)!="PASS")
    return {"state":"REVIEW_CANDIDATE" if not missing and scope_ok is True and owner_review is True else "HOLD","critical_not_pass":missing}
