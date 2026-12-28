"""Aceptación local RC1: HTTPS real, dos sesiones, persistencia y controles de arranque."""
import contextlib
import io
import os
import socket
import ssl
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

import httpx

from app import lab30
from app.crypto import sha


class Console(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / ".lab32-rc1"

    def test_https_isolation_stop_and_restart(self):
        lab30.prepare(self.root)
        keys = self.root / "instance" / "keys.json"
        before = sha(keys.read_bytes())
        for counter in range(2):
            child = subprocess.Popen([sys.executable, "-c",
                "from app.lab30 import start,Path; start(Path.home()/'.lab32-rc1', 0)"],
                env={**os.environ, "HOME": str(self.root.parent)}, stdout=subprocess.DEVNULL)
            try:
                for _ in range(180):
                    self.assertIsNone(child.poll())
                    try:
                        status = lab30.inspect(self.root)
                        if status["estado"] == "LISTO":
                            break
                    except (OSError, RuntimeError, httpx.HTTPError):
                        pass
                    time.sleep(.1)
                else:
                    self.fail("No arrancó HTTPS")
                if not counter:
                    self.assertEqual(status["eventos_procesados"], 8)
                with self.assertRaises(BlockingIOError):
                    lab30.start(self.root, 0)
                url = status["url"]
                tls = ssl.create_default_context(cafile=str(self.root / "ca.pem"))
                scopes = []
                for tenant in lab30.TENANTS:
                    with httpx.Client(base_url=url, verify=tls, timeout=5, trust_env=False,
                                      headers={"Origin": url, "X-Lab32-Request": "1"}) as client:
                        account = lab30.manager(self.root, tenant)
                        response = client.post("/ui/api/login", json={
                            "login": account["login"], "password": account["password"]})
                        self.assertEqual(response.status_code, 200)
                        self.assertNotIn("access_token", response.json())
                        rows = client.get("/ui/api/siem/history/events").json()["events"]
                        self.assertEqual(len(rows), 7)
                        self.assertEqual(sum(e["tier"] == "archived" for e in rows), 3)
                        scopes.append({e["asset"] for e in rows})
                        self.assertEqual(client.post("/ui/api/logout", json={}).status_code, 204)
                self.assertTrue(scopes[0].isdisjoint(scopes[1]))
                lab30.request_stop(self.root)
                self.assertEqual(child.wait(timeout=10), 0)
                self.assertEqual(lab30.inspect(self.root)["estado"], "DETENIDO")
                self.assertEqual(sha(keys.read_bytes()), before)
            finally:
                if child.poll() is None:
                    child.terminate()
                    child.wait(timeout=15)

    def test_existing_directory_preserved(self):
        self.root.mkdir(mode=0o700)
        sentinel = self.root / "sentinel"
        sentinel.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            lab30.prepare(self.root)
        self.assertEqual(sentinel.read_bytes(), b"keep")

    def test_foreign_instance_not_controlled(self):
        self.root.mkdir(mode=0o700)
        lab30.write_private(self.root / "format", b"other")
        with self.assertRaisesRegex(RuntimeError, "FORMATO"):
            lab30.request_stop(self.root)
        self.assertFalse((self.root / "stop.json").exists())

    def test_credentials_require_local_terminal(self):
        with patch.object(lab30, "manager", side_effect=AssertionError), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(lab30.main(["usuario", "--authorized-disposable-linux-vm"]), 1)
        self.assertNotIn("Contraseña", out.getvalue())

    def test_reject_unsafe_database_permissions(self):
        lab30.prepare(self.root)
        (self.root / "instance/lab.db").chmod(0o644)
        with self.assertRaisesRegex(RuntimeError, "BD_PRIVADA"):
            lab30.context(self.root)

    def test_refuse_unexpected_remote_configuration(self):
        lab30.prepare(self.root)
        (self.root / "instance/history.s3.read.json").write_text("{}")
        with self.assertRaisesRegex(RuntimeError, "SOLO_LOCAL"):
            lab30.context(self.root)

    def test_busy_port_does_not_stop_listener(self):
        lab30.prepare(self.root)
        with socket.socket() as listener:
            listener.bind(("127.0.0.1", 0))
            listener.listen()
            with self.assertRaises(OSError):
                lab30.start(self.root, listener.getsockname()[1])
            self.assertFalse((self.root / "active.json").exists())
            self.assertEqual(listener.getsockopt(socket.SOL_SOCKET, socket.SO_ACCEPTCONN), 1)
