"""Contratos de orquestación sin usar Docker/PG. Runtime local va en staging_local."""
import json
import os
import socket
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import yaml
from app import staging as s
from app.pg_siem_worker import validate_connection_settings,compose_address

class StageTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.module=Path(self.temp.name)
        self.patch=patch.object(s,"MODULE",self.module)
        self.patch.start();self.addCleanup(self.patch.stop)
        self.root=self.module/".lab32-stage"
        self.marker={"version":1,"project":"lab32s-123456abcdef","state":"prepared","native":False,"restore":False,"smoke":False}
    def test_path_and_symlink(self):
        self.assertEqual(s.path_for(self.root),self.root)
        for bad in (self.module/"production",self.module/"foo"/".lab32-stage",self.module/".lab32-stage-../foo",self.module/".lab32-stage-;bad"):
            with self.assertRaises(s.Hold):s.path_for(bad)
        self.root.symlink_to(self.module)
        with self.assertRaises(s.Hold):s.path_for(self.root)
    def test_marker_schema(self):
        self.assertEqual(s.parse_marker(self.marker),self.marker)
        for field,value in (("project","other"),("state","ready"),("version",True),("native",1)):
            with self.assertRaises(s.Hold):s.parse_marker({**self.marker,field:value})
    def test_dsn(self):
        secret="A"*32
        self.assertIn(b"@db:5432/lab32",s.dsn("lab32_runtime",secret,"db",5432))
        with self.assertRaises(s.Hold):s.dsn("postgres",secret,"db",5432)
        with self.assertRaises(s.Hold):s.dsn("lab32_runtime",secret,"other",5432)
        with self.assertRaises(s.Hold):s.dsn("lab32_runtime","'short","db",5432)
    def test_prepare_private_and_idempotency_guard(self):
        source={"panels":[]}
        with patch.object(s,"dashboard",return_value=source):
            out=s.prepare(self.root)
            self.assertEqual(out["state"],"prepared")
            for path in self.root.rglob("*"):
                self.assertEqual(stat.S_IMODE(path.stat().st_mode),0o700 if path.is_dir() else 0o600)
            with self.assertRaises(FileExistsError):s.prepare(self.root)
        with s.Stage.open(self.root) as stage:
            self.assertEqual(stage.marker["state"],"prepared")
            stage.save(state="hold")
            with self.assertRaises((BlockingIOError,OSError)):
                with s.Stage.open(self.root):pass
        with s.Stage.open(self.root) as stage:self.assertEqual(stage.marker["state"],"hold")
    def test_command_scope_and_no_secrets(self):
        stage=s.Stage(self.root,self.marker)
        with patch.dict(os.environ,{"DOCKER_HOST":"tcp://outside","COMPOSE_FILE":"other","LAB32_DSN":"secret","OTHER":"ok"}):
            with patch.object(s,"local_socket",return_value="/var/run/docker.sock"),patch.object(s.subprocess,"run",return_value=subprocess.CompletedProcess([],0,b"ok",b"")) as run:
                self.assertEqual(stage.run("config","--quiet"),b"ok")
                args,kw=run.call_args
                self.assertEqual(args[0][:7],["docker","--host","unix:///var/run/docker.sock","compose","--project-name",self.marker["project"],"-f"])
                self.assertNotIn("DOCKER_HOST",kw["env"])
                self.assertNotIn("COMPOSE_FILE",kw["env"])
                self.assertNotIn("LAB32_DSN",kw["env"])
                self.assertEqual(kw["env"]["LAB32_STAGE_ROOT"],str(self.root))
        with patch.object(s,"local_socket",return_value="/var/run/docker.sock"),patch.object(s.subprocess,"run",return_value=subprocess.CompletedProcess([],1,b"",b"secret")):
            with self.assertRaisesRegex(s.Hold,"^COMPOSE_COMMAND_FAILED$"):stage.run("config")
    def test_hold_cannot_bootstrap_or_start(self):
        stage=s.Stage(self.root,{**self.marker,"state":"hold"})
        for method in (stage.up,stage.native,stage.bootstrap,stage.restore_check,stage.smoke):
            with self.assertRaises(s.Hold):method()
    def test_stop_preserves_hold(self):
        stage=s.Stage(self.root,{**self.marker,"state":"hold"})
        with patch.object(stage,"run") as run:
            self.assertEqual(stage.stop(),{"state":"hold","volumes_preserved":True})
            run.assert_called_once_with("stop",timeout=180)
    def test_safe_diagnostic_and_release_gate(self):
        class FixtureError(Exception):sqlstate="42501"
        self.assertEqual(str(s.diagnostic("SEED_HOST",FixtureError("secret URL"))),"SEED_HOST:FixtureError:SQLSTATE=42501")
        stage=s.Stage(self.root,{**self.marker,"state":"bootstrapped"})
        with patch.object(stage,"run") as run:
            with self.assertRaisesRegex(s.Hold,"NATIVE_AND_RESTORE_REQUIRED"):stage.up()
            run.assert_not_called()
    def test_bootstrap_dependency_guard(self):
        stage=s.Stage(self.root,self.marker)
        with patch.object(s,"preflight",return_value={"ready_for_bootstrap":False}),patch.object(stage,"run") as run:
            with self.assertRaisesRegex(s.Hold,"DEPENDENCIES"):stage.bootstrap()
            run.assert_not_called()

class ComposeTests(unittest.TestCase):
    def setUp(self):
        self.data=yaml.safe_load(s.COMPOSE.read_text())
    def test_topology(self):
        services=self.data["services"]
        self.assertEqual(set(services),{"db","api","edge","worker","exporter","prometheus","grafana","alertmanager"})
        self.assertTrue(self.data["networks"]["data"]["internal"])
        self.assertTrue(self.data["networks"]["monitor"]["internal"])
        self.assertEqual(services["worker"]["networks"],["data"])
        self.assertEqual(services["exporter"]["networks"],["monitor"])
        for name,net in (("db","db_host"),("prometheus","prom_host"),("grafana","graf_host")):
            self.assertIn(net,services[name]["networks"])
            self.assertEqual([k for k,v in services.items() if net in v["networks"]],[name])
            self.assertEqual(self.data["networks"][net]["driver"],"bridge")
        for name,service in services.items():
            for port in service.get("ports",[]):self.assertTrue(port.startswith("127.0.0.1:"))
            self.assertNotIn("privileged",service)
            self.assertNotIn("docker.sock",str(service))
            if name!="db":
                self.assertTrue(service["read_only"])
                self.assertIn("ALL",service["cap_drop"])
                self.assertIn("no-new-privileges:true",service["security_opt"])
        self.assertNotIn("ports",services["worker"])
        self.assertNotIn("ports",services["exporter"])
        self.assertNotIn("ports",services["alertmanager"])
        self.assertEqual(services["alertmanager"]["networks"],["monitor"])
        self.assertNotIn("instance",str(services["worker"]["volumes"]))
    def test_dashboard_concrete(self):
        doc=s.dashboard()
        self.assertEqual(doc["uid"],"lab32-siem-workers")
        self.assertEqual(len(doc["panels"]),6)
        self.assertNotIn("__inputs",doc)
        for p in doc["panels"]:
            self.assertEqual(p["datasource"]["uid"],"lab32-prometheus")
            self.assertTrue(all(x["datasource"]["uid"]=="lab32-prometheus" for x in p["targets"]))
    def test_worker_endpoints(self):
        d={"host":"db","port":"5432","dbname":"lab32","user":"lab32_worker_runtime","password":"x"*30}
        validate_connection_settings(d,compose=True)
        with self.assertRaises(ValueError):validate_connection_settings(d)
        for host in ("localhost","external.example","127.0.0.1"):
            with self.assertRaises(ValueError):validate_connection_settings({**d,"host":host},compose=True)
    def test_dns_private_single_address(self):
        def addr(ip):return (socket.AF_INET,socket.SOCK_STREAM,6,"",(ip,5432))
        for ip in ("172.20.0.2","10.1.2.3","192.168.0.2"):
            with patch("app.pg_siem_worker.socket.getaddrinfo",return_value=[addr(ip)]):self.assertEqual(compose_address(),ip)
        for ips in (["8.8.8.8"],["127.0.0.1"],["169.254.1.2"],["10.0.0.1","10.0.0.2"],[]):
            with patch("app.pg_siem_worker.socket.getaddrinfo",return_value=list(map(addr,ips))):
                with self.assertRaises(ValueError):compose_address()
