"""Agente sin inspección del host: parsers e intercambio HTTP simulados."""
import os
import tempfile
import unittest
from pathlib import Path
import httpx
from app.agent_client import run_once,AgentError,load_state
from app.agent_collect import memory_pct,static_ssh,synthetic

class AgentClient(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"state.json"
        self.key="lab32a_"+"X"*43
    def tearDown(self): self.tmp.cleanup()
    def test_parsers(self):
        self.assertEqual(memory_pct("MemTotal: 1000 kB\nMemAvailable: 250 kB"),75)
        self.assertEqual(static_ssh("# comentario\nPasswordAuthentication no"),"disabled")
        self.assertEqual(static_ssh("Include /etc/ssh/test\nPasswordAuthentication no"),"unknown")
        self.assertEqual(static_ssh("PasswordAuthentication yes\nMatch User a"),"unknown")
        self.assertEqual(synthetic(3,1800000000).disk_used_pct,88)
    def test_timeout_retry_and_rotation(self):
        seen=[]
        def fail(r):
            seen.append(r.content);raise httpx.ReadTimeout("fixture")
        def ack(r):
            seen.append(r.content);return httpx.Response(200,json={"sequence":1,"duplicate":True,"received":1800000000})
        with httpx.Client(base_url="https://127.0.0.1:9443",transport=httpx.MockTransport(fail)) as c:
            with self.assertRaisesRegex(AgentError,"TRANSPORT_FAILURE"): run_once(c,self.key,self.path,clock=lambda:1800000000)
        self.assertEqual(os.stat(self.path).st_mode&0o777,0o600)
        self.assertNotIn(self.key,self.path.read_text())
        with httpx.Client(base_url="https://127.0.0.1:9443",transport=httpx.MockTransport(ack)) as c:
            self.assertTrue(run_once(c,self.key,self.path,clock=lambda:1800000030)["duplicate"])
        self.assertEqual(seen[0],seen[1])
        self.assertEqual(load_state(self.path,self.key)["last_ack"],1)
        self.assertEqual(load_state(self.path,"lab32a_"+"Y"*43)["last_ack"],0)
    def test_error_and_bad_ack_keep_pending(self):
        for response,error in [(httpx.Response(429),"HTTP_429"),(httpx.Response(200,json={"sequence":99}),"ACK_INVALID")]:
            with httpx.Client(base_url="https://127.0.0.1:9443",transport=httpx.MockTransport(lambda r:response)) as c:
                with self.assertRaisesRegex(AgentError,error):run_once(c,self.key,self.path,clock=lambda:1800000000)
            self.assertEqual(load_state(self.path,self.key)["pending"]["sequence"],1)
    def test_bad_state_not_reset(self):
        self.path.write_text("malformed");self.path.chmod(0o600)
        with self.assertRaisesRegex(AgentError,"STATE_INVALID"):load_state(self.path,self.key)
