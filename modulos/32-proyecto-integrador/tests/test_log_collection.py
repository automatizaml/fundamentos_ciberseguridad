"""Adaptadores de formato nativo, archivos reales temporales, cursor/ACK y API propia."""
import json
import os
import sqlite3
import tempfile
import unittest
from datetime import datetime,timezone
from pathlib import Path
from contextlib import closing
import httpx
from app.agent_client import AgentError
from app.agent_logs import run
from app.log_adapters import project,ParseError,INPUTS,LINE_MAX
from app.log_reader import private_dir,opened,read_file
from app.siem_model import Batch,WireEvent,scenario
from app.siem import Siem,export_tenant,verify_archive
from app.migrations import migrate_sqlite,assert_schema
from app.db import Database,init_sqlite
from app.service import Service,seed,Rechazo
from app.crypto import new_keyring
from app.assets import Assets
from app.config import Policy
from tests.test_mfa import Clock

NOW=1800000000
STAMP=datetime.fromtimestamp(NOW,timezone.utc).isoformat()
TOKEN="lab32a_"+"A"*43
CANARY="PRIVATE_FIXTURE_DO_NOT_FORWARD"
def line(obj):return json.dumps(obj).encode()+b"\n"
def journal(stamp=NOW,success=False):
    return line({"_COMM":"sshd","__REALTIME_TIMESTAMP":str(stamp*1000000),
        "MESSAGE":("Accepted publickey for " if success else "Failed password for ")+CANARY+" from 192.0.2.1 port 22 ssh2",
        "_HOSTNAME":CANARY})
def nginx(status="502",stamp=NOW):return line({"status":status,"msec":str(stamp)+".250","request":"/private?token="+CANARY})
def postgres(state="28P01"):
    return line({"timestamp":STAMP,"error_severity":"FATAL","state_code":state,"message":CANARY,"statement":CANARY})
def docker(action="die"):return line({"Type":"container","Action":action,"time":NOW,"Actor":{"ID":CANARY,"Attributes":{"secret":CANARY}}})
def application(event="auth_failure"):return line({"timestamp":STAMP,"event":event,"user":CANARY,"payload":CANARY})
def syslog():return f"<38>1 {STAMP} fixture sshd 20 - - Failed password for {CANARY} from 192.0.2.1 port 22 ssh2\n".encode()
def append(path,content):
    fd=os.open(path,os.O_CREAT|os.O_APPEND|os.O_WRONLY,0o600)
    with os.fdopen(fd,"ab") as f:f.write(content)

class AdapterTests(unittest.TestCase):
    def test_native_profiles_and_minimization(self):
        fixtures=[journal(),syslog(),nginx(),postgres(),docker(),application()]
        codes=["linux_auth_failure","linux_auth_failure","nginx_http_5xx","postgres_auth_failure","docker_service_stopped","application_auth_failure"]
        for name,raw,expected in zip(INPUTS,fixtures,codes):
            with self.subTest(name=name):
                e=project(name,raw,NOW)
                self.assertEqual(e.code,expected);self.assertEqual(e.count,1)
                self.assertEqual(e.observed_at,NOW)
                self.assertNotIn(CANARY,e.model_dump_json());self.assertNotIn("192.0.2.1",e.model_dump_json())
                self.assertEqual(set(e.model_dump()),{"source","code","observed_at","count"})
    def test_supported_other_codes(self):
        for n,raw,expected in [("journal.jsonl",journal(success=True),"linux_auth_success"),("nginx.jsonl",nginx("404"),"nginx_http_4xx"),
            ("postgres.jsonl",postgres("08006"),"postgres_connection_error"),("docker.jsonl",docker("start"),"docker_service_started"),
            ("application.jsonl",application("auth_success"),"application_auth_success"),("application.jsonl",application("access_denied"),"application_access_denied"),
            ("application.jsonl",application("error"),"application_error")]:
            self.assertEqual(project(n,raw,NOW).code,expected)
    def test_non_signals_not_guessed(self):
        for n,raw in [("journal.jsonl",line({"_COMM":"other","MESSAGE":CANARY})),("nginx.jsonl",nginx("200")),
                      ("postgres.jsonl",postgres("23505")),("docker.jsonl",docker("stop")),("application.jsonl",application("unknown"))]:
            self.assertIsNone(project(n,raw,NOW))
    def test_strict_malformed(self):
        for raw in (b'{"status":"502","status":"200","msec":"1800000000"}',b"[]",b"\xff",b'{"status":502,"msec":"1800000000"}',
                    b'{"status":"999","msec":"1800000000"}',b'{"status":"502","msec":NaN}',b"x"*(LINE_MAX+1),b"{" + b' "x":['*1200):
            with self.assertRaises(ParseError):project("nginx.jsonl",raw,NOW)
    def test_clock_timezone_and_bounds(self):
        for stamp in (NOW-86400,NOW+31):
            with self.assertRaises(ParseError):project("nginx.jsonl",nginx(stamp=stamp),NOW)
        with self.assertRaises(ParseError):project("application.jsonl",line({"event":"error","timestamp":"2027-01-01 00:00:00"}),NOW)
        self.assertEqual(project("nginx.jsonl",nginx(stamp=NOW-3600),NOW).observed_at,NOW-3600)

class DurableReader(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.state=self.root/"state";self.inputs=self.root/"input"
        self.state.mkdir(mode=0o700);self.inputs.mkdir(mode=0o700);self.path=self.inputs/"nginx.jsonl"
        self.sent=[];self.seq=0
    def tearDown(self):self.tmp.cleanup()
    def client(self,handler=None):
        def ack(req):
            self.sent.append(req.content);d=json.loads(req.content);self.seq=d["sequence"]
            return httpx.Response(200,json={"sequence":self.seq,"duplicate":False,"received":NOW})
        return httpx.Client(base_url="https://127.0.0.1:9443",transport=httpx.MockTransport(handler or ack))
    def run_it(self,handler=None,sources=("nginx.jsonl",),token=TOKEN):
        with self.client(handler) as c:return run(c,token,self.state,self.inputs,sources,lambda:NOW)
    def state_obj(self):return json.loads((self.state/"local-logs.json").read_text())
    def test_incremental_partial_and_redaction(self):
        append(self.path,nginx()+nginx()[:-1])
        r=self.run_it();self.assertEqual((r["seen"],r["records"]),(1,2))
        raw=(self.state/"local-logs.json").read_text();self.assertNotIn(CANARY,raw);self.assertNotIn(TOKEN,raw)
        self.assertEqual(self.state_obj()["cursors"]["nginx.jsonl"]["offset"],len(nginx()))
        append(self.path,b"\n")
        self.assertEqual(self.run_it()["seen"],1)
        self.assertEqual(self.run_it()["seen"],0)
        self.assertEqual([json.loads(x)["sequence"] for x in self.sent],[1,2,3])
    def test_lost_ack_exact_retry_commit(self):
        append(self.path,nginx())
        def lost(req):self.sent.append(req.content);raise httpx.ReadTimeout(CANARY)
        with self.assertRaisesRegex(AgentError,"TRANSPORT_FAILURE"):self.run_it(lost)
        s=self.state_obj();self.assertEqual(s["cursors"],{});self.assertIsNotNone(s["pending"])
        append(self.path,nginx("404"))
        r=self.run_it();self.assertEqual(self.sent[0],self.sent[1]);self.assertEqual(r["seen"],1)
        self.assertEqual(self.run_it()["seen"],1);self.assertEqual(self.state_obj()["last_ack"],2)
    def test_http_reject_and_wrong_ack_do_not_advance(self):
        append(self.path,nginx())
        for handler,error in [(lambda _:httpx.Response(429),"HTTP_429"),
            (lambda _:httpx.Response(200,json={"sequence":9,"duplicate":False,"received":NOW}),"ACK_INVALID")]:
            with self.assertRaisesRegex(AgentError,error):self.run_it(handler)
            self.assertEqual(self.state_obj()["last_ack"],0);self.assertEqual(self.state_obj()["cursors"],{})
        self.assertEqual(self.run_it()["seen"],1)
    def test_replace_truncate_rewrite(self):
        append(self.path,nginx());self.run_it();self.path.rename(self.inputs/"old")
        append(self.path,nginx())
        with self.assertRaisesRegex(AgentError,"SOURCE_REPLACED_OR_TRUNCATED"):self.run_it()
        self.path.unlink();(self.inputs/"old").rename(self.path)
        self.path.write_bytes(b"")
        with self.assertRaisesRegex(AgentError,"SOURCE_REPLACED_OR_TRUNCATED"):self.run_it()
        self.path.write_bytes(b"x"*len(nginx()))
        with self.assertRaisesRegex(AgentError,"SOURCE_REPLACED_OR_TRUNCATED"):self.run_it()
        self.assertEqual(self.state_obj()["last_ack"],1)
    def test_coordinated_rename_drains_previous(self):
        append(self.path,nginx());self.run_it()
        append(self.path,nginx()*16)
        self.path.rename(self.inputs/"nginx.jsonl.1");append(self.path,nginx("404"))
        self.assertEqual(self.run_it()["seen"],14)
        r=self.run_it();self.assertEqual((r["seen"],r["rotations"]),(2,1))
        self.assertEqual(self.run_it()["seen"],1)
        self.assertEqual(json.loads(self.sent[-1])["events"][0]["code"],"nginx_http_4xx")
    def test_rotation_partial_fails_closed(self):
        append(self.path,nginx());self.run_it();append(self.path,nginx()[:-1])
        self.path.rename(self.inputs/"nginx.jsonl.1");append(self.path,nginx())
        with self.assertRaisesRegex(AgentError,"ROTATED_SOURCE_INCOMPLETE"):self.run_it()
    def test_application_writer(self):
        from app.app_log import emit
        when=datetime.fromtimestamp(NOW,timezone.utc)
        emit(self.inputs,"auth_failure",when)
        self.assertEqual(self.run_it(sources=("application.jsonl",))["seen"],1)
        self.assertEqual(json.loads(self.sent[-1])["events"][0]["code"],"application_auth_failure")
        with self.assertRaisesRegex(AgentError,"APPLICATION_EVENT_INVALID"):emit(self.inputs,CANARY,when)
    def test_symlink_fifo_hardlink_permissions(self):
        target=self.root/"target";append(target,nginx());self.path.symlink_to(target)
        with self.assertRaises(OSError):self.run_it()
        self.path.unlink();os.mkfifo(self.path,0o600)
        with self.assertRaisesRegex(AgentError,"PRIVATE_REGULAR_SOURCE_REQUIRED"):self.run_it()
        self.path.unlink();os.link(target,self.path)
        with self.assertRaisesRegex(AgentError,"PRIVATE_REGULAR_SOURCE_REQUIRED"):self.run_it()
        self.path.unlink();append(self.path,nginx());self.path.chmod(0o644)
        with self.assertRaisesRegex(AgentError,"PRIVATE_REGULAR_SOURCE_REQUIRED"):self.run_it()
    def test_gap_no_raw_and_bounds(self):
        append(self.path,b"malformed "+CANARY.encode()+b"\n"+nginx()*32)
        r=self.run_it();self.assertEqual((r["seen"],r["invalid"],r["records"]),(15,1,16))
        d=json.loads(self.sent[-1]);self.assertEqual(d["events"][-2]["code"],"collector_gap")
        self.assertNotIn(CANARY,self.sent[-1].decode())
        self.assertEqual(self.run_it()["seen"],14);self.assertEqual(self.run_it()["seen"],4)
    def test_binding_and_no_double_linux(self):
        append(self.path,nginx());self.run_it()
        with self.assertRaisesRegex(AgentError,"STATE_BINDING_MISMATCH"):self.run_it(token="lab32a_"+"B"*43)
        with self.assertRaisesRegex(AgentError,"SOURCE_CONFIGURATION"):self.run_it(sources=("journal.jsonl","syslog.log"))
        with self.assertRaisesRegex(AgentError,"STATE_BINDING_MISMATCH"):self.run_it(sources=("nginx.jsonl","journal.jsonl"))
    def test_malformed_state_and_long_line(self):
        append(self.path,b"x"*(LINE_MAX+1))
        with self.assertRaisesRegex(AgentError,"SOURCE_LINE_TOO_LONG"):self.run_it()
        self.assertFalse((self.state/"local-logs.json").exists())
        append(self.state/"local-logs.json",b"{}")
        with self.assertRaisesRegex(AgentError,"STATE_INVALID"):self.run_it()
    def test_round_robin_multiple_sources(self):
        append(self.path,nginx()*30);append(self.inputs/"application.jsonl",application())
        self.run_it(sources=("nginx.jsonl","application.jsonl"))
        self.run_it(sources=("nginx.jsonl","application.jsonl"))
        self.assertIn("application_auth_failure",[e["code"] for e in json.loads(self.sent[1])["events"]])

class ProvenanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory();cls.base=Path(cls.tmp.name)/"base.db"
        init_sqlite(cls.base);cls.users=seed(Database(sqlite_path=cls.base))
    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()
    def setUp(self):
        self.tmp2=tempfile.TemporaryDirectory();self.path=Path(self.tmp2.name)/"db"
        with closing(sqlite3.connect(self.base)) as src,closing(sqlite3.connect(self.path)) as dst:src.backup(dst)
        self.db=Database(sqlite_path=self.path);self.clock=Clock();self.s=Service(self.db,new_keyring(),clock=self.clock,policy=Policy(session_seconds=1800))
        u=next(x for x in self.users if x["login"]=="lab-a-manager");self.manager=self.s.login(u["login"],u["password"])["access_token"]
        self.asset=Assets(self.s).create(self.manager,"vm-local-log");self.siem=Siem(self.s)
    def tearDown(self):self.tmp2.cleanup()
    def make(self,seq,age=0):
        return Batch(schema_version=1,sequence=seq,mode="local_vm",events=[WireEvent(source="linux",code="linux_auth_failure",observed_at=self.clock()-age,count=1) for _ in range(6)]+[WireEvent(source="collector",code="collector_checkpoint",observed_at=self.clock(),count=1)])
    def test_local_provenance_search_and_archive(self):
        d=self.make(1);self.siem.ingest(self.asset["agent_token"],d)
        self.assertEqual(self.siem.tick(self.manager)["opened"],1)
        rows=self.siem.search(self.manager,mode="local_vm")["events"];self.assertEqual(len(rows),7)
        self.assertEqual({e["mode"] for e in rows},{"local_vm"});self.assertEqual(self.siem.search(self.manager,mode="synthetic")["events"],[])
        with self.db.tx() as c:
            record=export_tenant(self.s,c,"lab-a")
            case=json.loads(c.one("SELECT first_evidence FROM soc_incidents")["first_evidence"])
        self.assertEqual(case["mode"],"local_vm");self.assertFalse(case["coverage"]);self.assertTrue(verify_archive(self.s,record))
        record["archive"]["events"][0]["mode"]="synthetic";self.assertFalse(verify_archive(self.s,record))
    def test_historical_not_live_and_checkpoint_not_clear(self):
        self.siem.ingest(self.asset["agent_token"],self.make(1,age=3600))
        self.assertEqual(self.siem.tick(self.manager)["opened"],0)
        self.clock.advance(5);self.siem.ingest(self.asset["agent_token"],self.make(2));self.siem.tick(self.manager)
        self.clock.advance(301);self.siem.tick(self.manager)
        with self.db.tx() as c:self.assertEqual(c.one("SELECT signal FROM soc_incidents")["signal"],"unknown")
    def test_mode_pin_and_tamper(self):
        self.siem.ingest(self.asset["agent_token"],self.make(1));self.clock.advance(5)
        with self.assertRaises(Rechazo):self.siem.ingest(self.asset["agent_token"],scenario(2,self.clock()))
        self.siem.tick(self.manager)
        with self.db.tx(True) as c:c.execute("UPDATE siem_events SET mode='synthetic' WHERE event_no=1")
        with self.assertRaises(Rechazo):self.siem.detail(self.manager,1)
    def test_migrate_v6_legacy_hmac(self):
        self.siem.ingest(self.asset["agent_token"],scenario(1,self.clock()));self.siem.tick(self.manager)
        with self.db.tx(True) as c:
            c.execute("DROP TABLE siem_collector_report");c.execute("DROP TABLE siem_runtime")
            c.execute("DROP INDEX idx_siem_mode")
            c.execute("ALTER TABLE siem_events DROP COLUMN mode")
            c.execute("ALTER TABLE siem_stream DROP COLUMN mode")
            c.execute("DELETE FROM schema_migrations WHERE version>=7")
        self.assertEqual(migrate_sqlite(self.path),{"version":8,"changed":True})
        self.assertEqual(self.siem.detail(self.manager,1)["event"]["mode"],"synthetic")
        with self.db.tx() as c:assert_schema(c)
    def test_local_count_and_clock_bounds(self):
        d=self.make(1).model_dump();d["events"][0]["count"]=5
        with self.assertRaises(ValueError):Batch.model_validate(d)
        d=self.make(1,age=86401)
        with self.assertRaises(Rechazo):self.siem.ingest(self.asset["agent_token"],d)
