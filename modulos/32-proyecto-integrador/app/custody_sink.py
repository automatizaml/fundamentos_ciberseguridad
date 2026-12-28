"""Sumideros locales de laboratorio. Sin reenvío, persistencia ni impresión del contenido."""
import argparse
import asyncio
import os

MAX = 262144


async def send(writer, data):
    writer.write(data + b"\r\n")
    await writer.drain()


async def smtp(reader, writer):
    await send(writer, b"220 lab.invalid ESMTP")
    sender = recipient = False
    for _ in range(24):
        line = (await reader.readline()).strip().upper()
        if not line or line == b"QUIT":
            await send(writer, b"221 Bye")
            return
        if line.startswith((b"EHLO ", b"HELO ")):
            await send(writer, b"250 lab.invalid")
        elif line == b"MAIL FROM:<LAB32@LAB.INVALID>":
            sender, recipient = True, False
            await send(writer, b"250 OK")
        elif sender and line == b"RCPT TO:<SOC@LAB.INVALID>":
            recipient = True
            await send(writer, b"250 OK")
        elif recipient and line == b"DATA":
            await send(writer, b"354 End with dot")
            total = 0
            while True:
                part = await reader.readline()
                if not part or total + len(part) > MAX:
                    await send(writer, b"552 Invalid data")
                    return
                if part == b".\r\n":
                    break
                total += len(part)
            sender = recipient = False
            print("LAB32_SMTP_RECEIVED", flush=True)
            await send(writer, b"250 Discarded locally")
        else:
            await send(writer, b"550 Not allowed")
            return


async def webhook(reader, writer):
    if await reader.readline() != b"POST /alerts HTTP/1.1\r\n":
        await send(writer, b"HTTP/1.1 404 Not Found\r\nConnection: close\r\n")
        return
    size = None
    for _ in range(48):
        header = await reader.readline()
        if header == b"\r\n":
            break
        name, _, raw = header.partition(b":")
        if name.lower() == b"transfer-encoding":
            return
        if name.lower() == b"content-length":
            if size is not None:
                return
            size = int(raw)
    else:
        return
    if size is None or not 0 < size <= MAX:
        return
    await reader.readexactly(size)
    print("LAB32_WEBHOOK_RECEIVED", flush=True)
    await send(writer, b"HTTP/1.1 204 No Content\r\nConnection: close\r\n")


async def accept(fn, reader, writer):
    try:
        await asyncio.wait_for(fn(reader, writer), 5)
    except (ValueError, OSError, EOFError, asyncio.TimeoutError):
        pass
    finally:
        writer.close()


async def listen(fn, port):
    return await asyncio.start_server(lambda r, w: accept(fn, r, w), "127.0.0.1", port,
                                      limit=16384, backlog=8)


async def serve():
    async with await listen(smtp, 1025) as mail, await listen(webhook, 9087) as http:
        await asyncio.gather(mail.serve_forever(), http.serve_forever())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--authorized-disposable-linux-vm", action="store_true")
    if not parser.parse_args().authorized_disposable_linux_vm or os.getuid() == 0:
        parser.error("VM propia descartable, no root")
    try:
        asyncio.run(serve())
    except KeyboardInterrupt:
        pass
