"""Probar ambos transportes solo en puertos efímeros de loopback."""
import asyncio
from contextlib import redirect_stdout
import http.client
import io
import smtplib
import unittest

from app import custody_sink as sink


class LocalSinkTest(unittest.IsolatedAsyncioTestCase):
    async def test_smtp(self):
        def submit(port):
            with smtplib.SMTP("127.0.0.1", port, timeout=3) as client:
                client.sendmail("lab32@lab.invalid", ["soc@lab.invalid"], "Subject: synthetic\n\nprivate")
        async with await sink.listen(sink.smtp, 0) as server:
            with redirect_stdout(io.StringIO()) as out:
                await asyncio.to_thread(submit, server.sockets[0].getsockname()[1])
            self.assertEqual(out.getvalue().strip(), "LAB32_SMTP_RECEIVED")

    async def test_no_relay(self):
        def reject(port):
            client = smtplib.SMTP("127.0.0.1", port, timeout=3)
            try:
                client.ehlo()
                self.assertEqual(client.mail("lab32@lab.invalid")[0], 250)
                self.assertEqual(client.rcpt("other@lab.invalid")[0], 550)
            finally:
                client.close()
        async with await sink.listen(sink.smtp, 0) as server:
            await asyncio.to_thread(reject, server.sockets[0].getsockname()[1])

    async def test_webhook(self):
        def post(port, path):
            client = http.client.HTTPConnection("127.0.0.1", port, timeout=3)
            try:
                client.request("POST", path, b'{"synthetic":true}')
                return client.getresponse().status
            finally:
                client.close()
        async with await sink.listen(sink.webhook, 0) as server:
            port = server.sockets[0].getsockname()[1]
            with redirect_stdout(io.StringIO()) as out:
                self.assertEqual(await asyncio.to_thread(post, port, "/alerts"), 204)
                self.assertEqual(await asyncio.to_thread(post, port, "/other"), 404)
            self.assertEqual(out.getvalue().strip(), "LAB32_WEBHOOK_RECEIVED")
