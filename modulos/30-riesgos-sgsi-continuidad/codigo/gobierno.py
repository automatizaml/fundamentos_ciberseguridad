"""Validaciones explícitas de gobierno. Ninguna autenticación o conformidad real."""
from datetime import date
import sqlite3
from cuantitativo import number, probability, integer

MATRIX=("BB BMM".replace(" ",""),"BBMMA","BMMAA","MAACC","AACCC")
RANK={"B":0,"M":1,"A":2,"C":3}

def trace(assets,risks):
    ids={a["id"] for a in assets}
    if len(ids)!=len(assets): raise ValueError("activo duplicado")
    if len({r["id"] for r in risks})!=len(risks): raise ValueError("riesgo duplicado")
    invalid=sorted(r["id"] for r in risks if not r["asset"] or r["asset"] not in ids or not r["owner"])
    used={r["asset"] for r in risks}
    return {"invalid_risks":invalid,"unmapped_assets":sorted(ids-used)}

def matrix_valid(matrix):
    if len(matrix)!=5 or any(len(r)!=5 or any(v not in RANK for v in r) for r in matrix):
        return False
    return all((i==0 or RANK[matrix[i][j]]>=RANK[matrix[i-1][j]]) and
               (j==0 or RANK[matrix[i][j]]>=RANK[matrix[i][j-1]]) for i in range(5) for j in range(5))

def probability_class(p):
    if p is None: return None
    probability(p)
    return 1+sum(p>=b for b in (.01,.05,.2,.5))

def matrix_decision(p,impact,critical=False,matrix=MATRIX):
    integer(impact,1,5)
    if not matrix_valid(matrix): raise ValueError("matriz inválida")
    pc=probability_class(p)
    return {"p_class":pc,"priority": "HOLD" if critical else "UNKNOWN" if pc is None else matrix[impact-1][pc-1]}

def day(s): return date.fromisoformat(s)
def accept(owner,actor,allowed,expires,today,critical,proof,justification):
    reasons=[]
    if not owner or actor not in allowed: reasons.append("autoridad")
    if day(expires)<=day(today): reasons.append("vigencia")
    if not justification.strip(): reasons.append("justificación")
    if critical and proof!="PASS": reasons.append("crítico no probado")
    if proof not in ("PASS","FAIL","PARTIAL","UNKNOWN"): raise ValueError("estado desconocido")
    if proof=="FAIL": reasons.append("control fallido")
    return {"result":"HOLD" if reasons else "CANDIDATO_A_REVISION","reasons":reasons}

STATES={"IDENTIFICADO":{"EVALUADO"}, "EVALUADO":{"TRATAMIENTO","RETIRADO"},
        "TRATAMIENTO":{"VERIFICADO"}, "VERIFICADO":{"ACEPTADO","TRATAMIENTO"},
        "ACEPTADO":{"REVISAR"}, "REVISAR":{"EVALUADO"}, "RETIRADO":set()}
def ledger_create():
    con=sqlite3.connect(":memory:")
    con.executescript("""
    CREATE TABLE risk(id TEXT PRIMARY KEY, version INTEGER NOT NULL, state TEXT NOT NULL);
    CREATE TABLE event(id TEXT NOT NULL, version INTEGER NOT NULL, previous TEXT NOT NULL,
                       state TEXT NOT NULL, actor TEXT NOT NULL, reason TEXT NOT NULL,
                       PRIMARY KEY(id,version), FOREIGN KEY(id) REFERENCES risk(id));
    INSERT INTO risk VALUES ('R01',1,'IDENTIFICADO');
    """)
    con.execute("PRAGMA foreign_keys=ON")
    return con

def transition(con,risk_id,expected,new,actor,reason):
    integer(expected,1)
    if not actor or not reason.strip(): raise ValueError("actor y razón requeridos")
    with con:
        row=con.execute("SELECT version,state FROM risk WHERE id=?",(risk_id,)).fetchone()
        if not row or row[0]!=expected: raise ValueError("conflicto de versión")
        previous=row[1]
        if new not in STATES[previous]: raise ValueError("transición inválida")
        changed=con.execute("UPDATE risk SET version=version+1,state=? WHERE id=? AND version=?",
                            (new,risk_id,expected)).rowcount
        if changed!=1: raise ValueError("conflicto de versión")
        con.execute("INSERT INTO event VALUES (?,?,?,?,?,?)",
                    (risk_id,expected+1,previous,new,actor,reason))
    return expected+1

def coverage(states):
    valid={"PASS","FAIL","PARTIAL","UNKNOWN","NA"}
    if any(s not in valid for s in states): raise ValueError("veredicto inválido")
    applicable=sum(s!="NA" for s in states)
    conclusive=sum(s in ("PASS","FAIL") for s in states)
    passed=states.count("PASS")
    return {"applicable":applicable,"conclusive":conclusive,"passed":passed,
            "coverage":conclusive/applicable if applicable else None,
            "pass_applicable":passed/applicable if applicable else None,
            "pass_conclusive":passed/conclusive if conclusive else None}

def kri(n,d,limit,direction,asof,today,max_age):
    number(limit,0,1); integer(max_age)
    if direction not in {"min","max"}: raise ValueError("dirección")
    age=(day(today)-day(asof)).days
    if age<0: raise ValueError("fecha futura")
    if n is None or d is None or age>max_age: return {"value":None,"state":"UNKNOWN"}
    integer(d); integer(n,0,d)
    if d==0: return {"value":None,"state":"NA"}
    value=n/d
    return {"value":value,"state":"OK" if (value>=limit if direction=="min" else value<=limit) else "BREACH"}

def vendor(criteria,min_score=.8):
    probability(min_score)
    if not criteria: raise ValueError("sin criterios")
    weights=sum(number(c["weight"]) for c in criteria)
    if weights<=0: raise ValueError("pesos cero")
    unknown=[]; critical=[]; observed=0.; total=0.
    for c in criteria:
        s=c["score"]
        if s is None: unknown.append(c["id"])
        else:
            probability(s); observed+=c["weight"]; total+=c["weight"]*s
        if c["mandatory"] and s!=1: critical.append(c["id"])
    score=total/observed if observed else None
    return {"observed_score":score,"coverage":observed/weights,"unknown":unknown,"critical":critical,
            "state":"HOLD" if unknown or critical or score is None or score<min_score else "REVIEW"}

def soa(risks,controls,mapping):
    ri={r["id"] for r in risks}; ci={c["id"]:c for c in controls}
    if len(ri)!=len(risks) or len(ci)!=len(controls): raise ValueError("ID duplicado")
    bad=sorted([list(pair) for pair in mapping if pair[0] not in ri or pair[1] not in ci])
    mapped={r for r,c in mapping if r in ri and c in ci and ci[c]["included"]}
    return {"invalid_links":bad,"unmapped":sorted(ri-mapped),
            "unjustified_exclusion":sorted(c["id"] for c in controls if not c["included"] and not c["reason"].strip()),
            "unproven":sorted(c["id"] for c in controls if c["included"] and (c["state"]!="PASS" or not c["evidence"]))}

def documents(rows,today):
    day(today)
    active={}
    missing=[]; expired=[]
    for r in rows:
        if r["active"]:
            active[r["id"]]=active.get(r["id"],0)+1
            if not r["owner"] or not r["approval"]: missing.append(r["id"])
            if day(r["review"])<=day(today): expired.append(r["id"])
    return {"multiple_active":sorted(k for k,v in active.items() if v>1),
            "missing_owner_or_approval":sorted(set(missing)),"due":sorted(set(expired))}

def action_status(action,today):
    due=day(action["due"]); now=day(today)
    if not action["owner"]: return "HOLD"
    if action["state"]=="CLOSED":
        return "CLOSED_VERIFIED" if action["cause"] and action["retest"]=="PASS" and action["evidence"] else "INVALID_CLOSURE"
    return "OVERDUE" if due<now else "OPEN"
