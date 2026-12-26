"""Invocaciones deterministas para cada mecanismo; no se conecta a servicios."""
import sys,json,sqlite3
from pathlib import Path
from contextlib import closing
import eventos,ingesta,almacen,cola,capacidad,tiempo,mapping,retencion,decodificador,reglas,ventanas,fim,salud,pcap_aula,eve,flujo,firma,threshold,perdidas,cobertura,correlacion,acceso,privacidad,medicion,replay,snapshot,ips,release,alertas,controles,topologia,bulk,integrador
TS="2026-12-26T12:00:00Z"
B={"source":"app","tenant":"a","asset":"host","sensor":"s"}
E={"timestamp":TS,"event_id":"1","event_type":"auth","outcome":"denied"}
def norm(e=E): return eventos.normalize("app",e,B,TS)
def store():
    with closing(sqlite3.connect(":memory:")) as c:
        almacen.init(c)
        s=[almacen.insert(c,norm()),almacen.insert(c,norm()),almacen.insert(c,norm(dict(E,outcome="allowed")))]
        return dict(states=s,a=len(almacen.query(c,"a","2026-12-26","2026-12-27")),b=len(almacen.query(c,"b","2026-12-26","2026-12-27")))
def restore():
    with closing(sqlite3.connect(":memory:")) as a,closing(sqlite3.connect(":memory:")) as b:
        a.execute("CREATE TABLE own (n INTEGER)"); a.execute("INSERT INTO own VALUES (42)"); a.commit()
        ok=snapshot.copy(a,b); return {"integrity":ok,"rows":b.execute("SELECT n FROM own").fetchall()}
def group():
    a={"tenant":"a","asset":"h","rule_id":1,"window":"12","event_id":"e1"}
    return [{"key":k,"ids":v} for k,v in alertas.group([a,a,dict(a,tenant="b")]).items()]
def net():
    e=json.loads((Path(__file__).resolve().parents[1]/"fixtures/eve.jsonl").read_text().splitlines()[0])
    return eve.project(e,"net","boot1")
def join():
    h=[dict(tenant="a",asset="h",t=10,id="h")]; n=[dict(tenant="a",sensor="net",ip="192.0.2.1",t=15,id="n")]
    b={("a","net","192.0.2.1"):"h"}
    return {"same":correlacion.join(h,n,b,5),"other":correlacion.join(h,[dict(n[0],tenant="b")],b,5)}
def access():
    records=[{"tenant":"a","id":"1","secret":"fixture"},{"tenant":"b","id":"2"}]
    return acceso.visible(records,{"tenants":["a"]},"a")
def wins():
    events=[dict(tenant="a",actor="x",id=str(i),t=t) for i,t in enumerate([0,10,20])]
    return {"window20":ventanas.correlate(events,3,20),"window19":ventanas.correlate(events,3,19)}
DEMOS={
 "eventos":lambda:{"same_id":norm()["id"]==norm(dict(E,outcome="allowed"))["id"],"same_hash":norm()["payload_hash"]==norm(dict(E,outcome="allowed"))["payload_hash"],"record":norm()},
 "ingesta":lambda:ingesta.parse(['{"key":1}','{"key":1,"key":2}',"{"]),
 "almacen":store, "cola":lambda:cola.run([9,0,0],5,2),
 "capacidad":lambda:capacidad.budget(50,1000,30,1.2,1,.2),
 "tiempo":lambda:tiempo.classify(TS,"2026-12-26T12:01:30Z",60,30),
 "mapping":lambda:mapping.validate({"tenant":"a","time":TS,"ip":"192.0.2.1"},{"tenant":"keyword","time":"date","ip":"ip"}),
 "retencion":lambda:[retencion.decide(30,30,x,y) for x,y in [(True,True),(False,False),(False,True)]],
 "decodificador":lambda:[decodificador.decode(l) for l in ["LAB26 event=auth result=denied actor=aula","LAB26 event=other result=denied actor=aula"]],
 "reglas":lambda:[reglas.rule(norm()),reglas.rule(norm(dict(E,outcome="allowed")))],
 "ventanas":wins,
 "fim":lambda:fim.diff(fim.manifest({"a":b"old","b":b"old"}),fim.manifest({"a":b"new","c":b"new"})),
 "salud":lambda:[salud.status(100,x,30,0) for x in [None,39,90,101]],
 "pcap_aula":lambda:[p.decode() for p in pcap_aula.read(pcap_aula.pcap())],
 "eve":net,
 "flujo":lambda:{"same":flujo.key("192.0.2.1",1,"192.0.2.2",2,"UDP")==flujo.key("192.0.2.2",2,"192.0.2.1",1,"UDP")},
 "firma":lambda:[firma.match(p) for p in pcap_aula.read(pcap_aula.pcap())],
 "threshold":lambda:threshold.limit([0,1,2,10],2,10),
 "perdidas":lambda:{"delta":perdidas.delta({"n":10},{"n":15}),"reset":perdidas.delta({"n":10},{"n":1}),"ratio":perdidas.ratio(90,10)},
 "cobertura":lambda:cobertura.assess(["app","net","db"],{"app":True,"net":False}),
 "correlacion":join, "acceso":access,
 "privacidad":lambda:privacidad.project({"event_id":"1","request_id":"q","document":"fixture-only"}),
 "medicion":lambda:medicion.scores([(True,True),(True,False),(False,True),(False,False),(True,None)]),
 "replay":lambda:replay.resume([1,2,3],1,1), "snapshot":restore,
 "ips":lambda:[ips.proposal(False,"open",False,None,None,False),ips.proposal(True,"closed",True,"a",None,True),ips.proposal(True,"closed",True,"a","r",True)],
 "release":lambda:[release.release(1,2,True,False,True,True),release.release(1,2,True,True,True,True)],
 "alertas":group, "controles":lambda:controles.evaluate(["a","b","c"],{"a":True,"b":False}),
 "topologia":lambda:topologia.review(["agent-manager","manager-indexer"],["agent-manager","public-index"]),
 "bulk":lambda:bulk.classify([{"status":201,"id":"a"},{"status":429,"id":"b"},{"status":400,"id":"c"}]),
 "integrador":integrador.run
}
if __name__=="__main__":
    if len(sys.argv)!=2 or sys.argv[1] not in DEMOS: raise SystemExit("choose: "+", ".join(DEMOS))
    print(json.dumps(DEMOS[sys.argv[1]](),sort_keys=True,ensure_ascii=False))
