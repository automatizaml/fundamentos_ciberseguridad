"""Handshake TLS real mediante SSLObject + MemoryBIO, sin sockets ni red."""
import ssl
from dataclasses import dataclass
from pki import build,files,HOST

def contexts(path,mode='server',*,trust=None,client_cert=True,server_chain=True,
             version=ssl.TLSVersion.TLSv1_3,client_version=None,alpn=('h2','http/1.1')):
    s=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    c=ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    s.minimum_version=s.maximum_version=version
    c.minimum_version=c.maximum_version=client_version or version
    s.load_cert_chain(path/('server-chain.pem' if server_chain else 'server.pem'),path/'server.key')
    c.load_verify_locations(cafile=str(trust or path/'root.pem'))
    c.hostname_checks_common_name=False
    c.verify_mode=ssl.CERT_REQUIRED
    c.check_hostname=True
    s.set_alpn_protocols(['h2','http/1.1']);c.set_alpn_protocols(list(alpn))
    if mode=='mutual':
        s.load_verify_locations(cafile=str(path/'root.pem'));s.verify_mode=ssl.CERT_REQUIRED
        if client_cert:c.load_cert_chain(path/'client-chain.pem',path/'client.key')
    return c,s

@dataclass
class Endpoint:
    sslobj: object
    incoming: object
    outgoing: object

def endpoint(ctx,server=False,hostname=HOST):
    i,o=ssl.MemoryBIO(),ssl.MemoryBIO()
    return Endpoint(ctx.wrap_bio(i,o,server_side=server,server_hostname=None if server else hostname),i,o)

def transfer(a,b):
    chunk=a.outgoing.read()
    if chunk:b.incoming.write(chunk)
    return chunk

def connect(cctx,sctx,hostname=HOST):
    c=endpoint(cctx,hostname=hostname);s=endpoint(sctx,server=True)
    wire_c=bytearray();wire_s=bytearray();completed=[False,False]
    for _ in range(64):
        for idx,side in enumerate((c,s)):
            if not completed[idx]:
                try:side.sslobj.do_handshake();completed[idx]=True
                except (ssl.SSLWantReadError,ssl.SSLWantWriteError):pass
        wire_c.extend(transfer(c,s));wire_s.extend(transfer(s,c))
        if len(wire_c)+len(wire_s)>262144:raise RuntimeError('límite de datos')
        if all(completed):return c,s,bytes(wire_c),bytes(wire_s)
    raise RuntimeError('handshake no finalizado')

def exchange(c,s,data=b'mensaje sintetico'):
    if type(data) is not bytes or not 0<len(data)<=4096:raise ValueError('datos acotados')
    c.sslobj.write(data);wire=transfer(c,s)
    received=s.sslobj.read(4096)
    s.sslobj.write(received);transfer(s,c)
    return c.sslobj.read(4096)==data,wire

def demo(version=ssl.TLSVersion.TLSv1_3):
    l=build()
    with files(l) as p:
        cctx,sctx=contexts(p,version=version)
        c,s,_,_=connect(cctx,sctx)
        ok,_=exchange(c,s)
        return c.sslobj.version(),c.sslobj.cipher()[0],c.sslobj.selected_alpn_protocol(),ok

if __name__=='__main__':
    print('TLS1.3:',demo())
    print('TLS1.2 compatible local:',demo(ssl.TLSVersion.TLSv1_2))
