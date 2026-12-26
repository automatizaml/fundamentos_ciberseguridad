"""33 prácticas distintas; JSON reproducible. Ejecutar desde cualquier directorio."""
import argparse
import json
from pathlib import Path
import cuantitativo as q
import gobierno as g
import continuidad as c

CASE=json.loads((Path(__file__).resolve().parents[1]/"fixtures/caso.json").read_text())
TODAY=CASE["as_of"]

def rejected(fn,*args):
    try: fn(*args)
    except ValueError as exc: return str(exc)
    raise AssertionError("la prueba negativa debía rechazar")

def trazabilidad():
    return {"valid":g.trace(CASE["assets"],CASE["risks"]),
            "invalid":g.trace(CASE["assets"],[{"id":"R99","asset":"missing","owner":""}])}

def matriz():
    return {"matrix":g.MATRIX,"valid":g.matrix_valid(g.MATRIX),
            "cases":[g.matrix_decision(p,i,h) for p,i,h in [(0.0099,5,False),(.01,5,False),(.5,2,False),(None,3,False),(.001,2,True)]],
            "invalid":g.matrix_valid(("CCCCC",)+g.MATRIX[1:])}

def barreras(): return {"independent":q.common_failure(.1,.2,0),"common":q.common_failure(.1,.2,.05)}
def frecuencia(): return {"p_lambda_half":q.any_event(.5),"lambda_p20":q.rate_for(.2),"p_quarter":q.any_event(q.rate_for(.2),.25),
                           "invalid":rejected(q.rate_for,1)}
def cero_observados(): return {"poisson_3yr":q.zero_poisson(3),"poisson_half":q.zero_poisson(3,.5),"binomial_100":q.zero_binomial(100)}
def bayes(): return {"uniform":q.beta_update(1,1,20,0),"prior_2_8":q.beta_update(2,8,20,0),
                     "posterior_p_gt_10pct":.9**21}
def perdidas(): return q.cost_event(8,120,.75,1500,24,18000,750000,500000)
def ale():
    mu,var=q.triangle(2000000,5000000,20000000)
    return {"severity_mean":mu,"severity_variance":var}|q.compound_moments(.6,mu,var)
def distribuciones(): return {"triangle":q.triangle(2,5,20),"lognormal":q.lognormal_params(5,25.9),
                               "discrete_mean":q.discrete_mean([(1,.7),(10,.25),(80,.05)])}
def monte_carlo():
    m=CASE["loss_model"]; xs=q.simulate(*(m[k] for k in ("rate","a","m","b","n","seed")))
    return q.tail(xs,.95,m["threshold"])|{"expected":ale()["ale"],"pzero_theory":1-q.any_event(m["rate"]),"seed":m["seed"]}
def cola(): return q.tail([0,0,1,3,10],.7,3)
def convergencia(): return q.convergence(.6,2e6,5e6,20e6,[1000,5000,20000],30,20e6)
def dependencia(): return {str(common):q.dependence(.1,common) for common in [0,.06,.1]}
def sensibilidad(): return q.sensitivity(.6,9e6,(.2,1.2),(6e6,15e6))
def incertidumbre(): return q.parameter_uncertainty(.2,.6,1.2,9e6)
def tratamiento():
    m=CASE["treatment"]; return q.treatment(.6,9e6,*(m[k] for k in ("reduce_rate","reduce_severity","annual_cost","initial","years","discount")))
def cartera():
    opts=[{"id":"obligatorio","cost":3,"benefit":1,"covers":["separacion"]},{"id":"A","cost":2,"benefit":4,"covers":[]},
          {"id":"B","cost":3,"benefit":6,"covers":[]}]
    return {"without_constraint":q.portfolio(opts,5,[]),"with_constraint":q.portfolio(opts,5,["separacion"]),
            "infeasible":q.portfolio(opts,2,["separacion"])}
def transferencia(): return {"loss_8":q.transfer(8e6,1e6,5e6,.3e6),"loss_0":q.transfer(0,1e6,5e6,.3e6)}
def aceptacion():
    base=["dueño","direction",["direction"],"2027-01-20",TODAY,True,"UNKNOWN","hipótesis"]
    return {"unknown":g.accept(*base),"eligible":g.accept(*(base[:6]+["PASS",base[7]])),
            "expired":g.accept("dueño","direction",["direction"],TODAY,TODAY,False,"PASS","temporal")}
def ledger():
    con=g.ledger_create()
    try:
        g.transition(con,"R01",1,"EVALUADO","actor_aula","criterio")
        conflict=rejected(g.transition,con,"R01",1,"EVALUADO","aula","stale")
        invalid=rejected(g.transition,con,"R01",2,"ACEPTADO","aula","invalid")
        return {"risk":con.execute("SELECT * FROM risk").fetchall(),"events":con.execute("SELECT * FROM event").fetchall(),
                "conflict":conflict,"invalid":invalid}
    finally: con.close()
def curva_bia(): return {"at_2h":c.bia_curve(2,[(1,100000),(4,200000),(24,500000)]),
                         "at_8h":c.bia_curve(8,[(1,100000),(4,200000),(24,500000)])}
def objetivos():
    args=[600,590,750,120,180,15,100,"PASS"]
    return {"pass":c.objectives(*args),"late":c.objectives(*(args[:2]+[800]+args[3:])),
            "unknown":c.objectives(*(args[:1]+[None]+args[2:]))}
def grafo(): return c.critical_path(CASE["nodes"])
def backlog(): return {"normal":c.backlog(100,120,4),"extra":c.backlog(100,200,4),
                        "insufficient":c.backlog(100,90,4),"needed_4h":c.capacity_needed(400,100,4),
                        "intervals":c.interval_queue(400,[(100,200),(100,300),(100,250)])}
def estrategias():
    opts=[{"id":"cold","cost":1,"rto":8,"rpo":4,"independent":True},{"id":"warm","cost":5,"rto":3,"rpo":.25,"independent":True},
          {"id":"same_account","cost":2,"rto":1,"rpo":.1,"independent":False}]
    return c.strategies(opts,4,.25,True)
def restore(): return c.restore_demo()
def ejercicio(): return c.exercise(CASE["criteria"])
def kri(): return {"ok":g.kri(100,100,1,"min",TODAY,TODAY,7),
                    "unknown":g.kri(100,100,1,"min","2026-12-01",TODAY,7),
                    "breach":g.kri(99,100,1,"min",TODAY,TODAY,7),
                    "na":g.kri(0,0,1,"min",TODAY,TODAY,7)}
def cobertura(): return g.coverage(["PASS"]*8+["FAIL"]*2+["UNKNOWN"]*90)
def terceros(): return g.vendor(CASE["vendors"])
def soa(): return g.soa(CASE["risks"],CASE["controls"],CASE["mapping"])
def documentos():
    rows=[{"id":"P1","active":True,"owner":"aula","approval":"acta ficticia","review":"2027-01-01"},
          {"id":"P1","active":True,"owner":"","approval":"","review":TODAY}]
    return g.documents(rows,TODAY)
def acciones():
    base={"state":"CLOSED","owner":"aula","cause":"runbook incompleto","due":"2026-12-01","retest":"FAIL","evidence":"fixture"}
    return {"bad":g.action_status(base,TODAY),"verified":g.action_status(base|{"retest":"PASS"},TODAY),
            "overdue":g.action_status(base|{"state":"OPEN"},TODAY)}

DEMOS={"trazabilidad":trazabilidad,"matriz":matriz,"barreras":barreras,"frecuencia":frecuencia,
       "cero-observados":cero_observados,"bayes":bayes,"perdidas":perdidas,"ale":ale,"distribuciones":distribuciones,
       "monte-carlo":monte_carlo,"cola":cola,"convergencia":convergencia,"dependencia":dependencia,"sensibilidad":sensibilidad,
       "incertidumbre":incertidumbre,"tratamiento":tratamiento,"cartera":cartera,"transferencia":transferencia,"aceptacion":aceptacion,
       "ledger":ledger,"curva-bia":curva_bia,"objetivos":objetivos,"grafo":grafo,"backlog":backlog,"estrategias":estrategias,
       "restore":restore,"ejercicio":ejercicio,"kri":kri,"cobertura":cobertura,"terceros":terceros,"soa":soa,"documentos":documentos,"acciones":acciones}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("demo",choices=[*DEMOS,"all"])
    args=p.parse_args()
    answer={k:f() for k,f in DEMOS.items()} if args.demo=="all" else DEMOS[args.demo]()
    print(json.dumps(answer,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False))
