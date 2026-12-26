"""Demostraciones reproducibles del módulo 27: solo fixtures propios."""
import json, sqlite3, tempfile, sys
from pathlib import Path
from contextlib import closing
import triage,casos,utc,plazos,aprobacion,dependencias,huella,adquisicion,custodia,imagen,metadata,eventos,timeline,correlacion,linux_fixture,windows_fixture,cloud_fixture,privacidad,hipotesis,rpo,cadena_backup,backup_sqlite,replay,restore_files,tenant_restore,servicio,metricas,comunicacion,acciones,causa,integrador,restore_disk,reconciliacion
ROOT=Path(__file__).resolve().parents[1]/"fixtures"
T="2026-12-26T12:00:00Z"; T1="2026-12-26T12:01:00Z"
B=dict(tenant="a",asset="firma-a",sensor="s",source="app")
E=dict(source="app",event_id="1",timestamp=T,received=T1,kind="access",outcome="denied",request_id="rq")
def norm(e=E,b=B): return eventos.project(e,b)
def acquire():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d);(p/"source.bin").write_bytes(b"LAB27");return adquisicion.copy_fixture(p)
def custody():
    rows,h=custodia.chain([dict(event_id="1",artifact="e1",actor="a",action="collect",timestamp=T),dict(event_id="2",artifact="e1",actor="b",action="review",timestamp=T1)])
    return dict(valid=custodia.validate(rows,h),truncated=custodia.validate(rows[:-1],h),head=h)
def sqlite_backup():
    with closing(sqlite3.connect(":memory:")) as a,closing(sqlite3.connect(":memory:")) as b:
        backup_sqlite.init(a); exp=a.execute("SELECT tenant,id,status FROM documents").fetchall();backup_sqlite.backup(a,b);return backup_sqlite.verify(b,exp)
def sqlite_replay():
    with closing(sqlite3.connect(":memory:")) as c:
        replay.init(c);e=json.loads((ROOT/"restore-events.json").read_text());n=replay.apply(c,"a",e,2)
        return dict(position=n,value=c.execute("SELECT value FROM state").fetchone()[0])
def ledger():
    with closing(sqlite3.connect(":memory:")) as c:
        acciones.init(c);return [acciones.advance(c,"a1","a",0,"PROPOSED","APPROVED"),acciones.advance(c,"a1","a",0,"PROPOSED","APPROVED")]
def disk():
    with tempfile.TemporaryDirectory() as d:return restore_disk.run(d)
def files():
    data={p:(ROOT/p).read_bytes() for p in ["config.json","document.txt"]};a=restore_files.pack(data)
    return dict(members=sorted(restore_files.unpack(a)),same=restore_files.unpack(a)==data)
def meta():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"own";p.write_bytes(b"abc")
        return {"size":metadata.inspect(p)["size"]}
DEMO={
 "triage":lambda:triage.prioritize("high","credible","gap"),
 "casos":lambda:casos.transition({"state":"OPEN","version":0},"TRIAGED",0,"e","r"),
 "utc":lambda:{"overlap":utc.order(utc.interval(T,0,60),utc.interval(T1,0,1)),"same":utc.parse(T)==utc.parse("2026-12-26T09:00:00-03:00")},
 "plazos":lambda:plazos.schedule(T,T1,{"ack":1,"review":15}),
 "aprobacion":lambda:aprobacion.propose(case="c",tenant="a",target="s",requester="r",approver="p",expires=T1,now=T,scope={"tenant":"a","assets":["s"]},rollback=True,dependencies=True),
 "dependencias":lambda:dependencias.phases({"db":[],"api":["db"],"proxy":["api"]}),
 "huella":lambda:huella.verify({"a":b"y","c":b"x"},huella.manifest({"a":b"x","b":b"x"})),
 "adquisicion":acquire,
 "custodia":custody,
 "imagen":lambda:imagen.parse(imagen.build([b"abc",b"de"])),
 "metadata":meta,
 "eventos":lambda:norm(dict(E,secret="fake")),
 "timeline":lambda:{k:v for k,v in timeline.merge([norm(),norm(),norm(dict(E,outcome="allowed"))]).items() if k!="events"},
 "correlacion":lambda:correlacion.join([norm()],[norm(dict(E,event_id="2",timestamp=T1))],60),
 "linux_fixture":lambda:linux_fixture.parse("LAB27 unit=demo.service action=reload result=ok ref=chg-01"),
 "windows_fixture":lambda:windows_fixture.parse((ROOT/"windows-event.xml").read_text()),
 "cloud_fixture":lambda:cloud_fixture.change(json.loads((ROOT/"cloud.json").read_text()),dict(account="sandbox",tenant="a")),
 "privacidad":lambda:privacidad.minimize({"event_id":"x","document":"fake"}),
 "hipotesis":lambda:hipotesis.assess(["deny","impact"],{"deny":"SUPPORT"}),
 "rpo":lambda:rpo.evaluate(T,"2026-12-26T11:59:00Z",T1,60,60),
 "cadena_backup":lambda:cadena_backup.select(10,[{"id":"a","start":11,"end":15,"verified":True}],13),
 "backup_sqlite":sqlite_backup,
 "replay":sqlite_replay,
 "restore_files":files,
 "tenant_restore":lambda:tenant_restore.check([{"tenant":"a","id":"1"}],[("b","1")]),
 "servicio":lambda:servicio.gate({"integrity":True,"functional":True}),
 "metricas":lambda:metricas.times([{"detected":T,"acknowledged":T1},{"detected":T}]),
 "comunicacion":lambda:comunicacion.summarize("c",[{"text":"denied","evidence":"e1"}],["possible"],["impact"],[]),
 "acciones":ledger,
 "causa":lambda:causa.closure([{"id":"x","owner":"a"}]),
 "integrador":integrador.run,
 "restore_disk":disk,
 "reconciliacion":lambda:reconciliacion.compare([{"tenant":"a","units":2}],[{"tenant":"a","units":3}])
}
if __name__=="__main__":
    if len(sys.argv)!=2 or sys.argv[1] not in DEMO:
        raise SystemExit("Elija: "+", ".join(DEMO))
    print(json.dumps(DEMO[sys.argv[1]](),sort_keys=True,ensure_ascii=False,default=str))
