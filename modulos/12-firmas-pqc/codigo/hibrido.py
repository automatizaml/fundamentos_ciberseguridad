"""Política dual local Ed25519 + ML-DSA-44; NO formato estándar híbrido ni PAdES."""
from aula import workspace,write,flip
from canon import frame
from firmas import key,sign,verify
import pq_firma as pq
def message(tenant,document,data):
    if tenant not in (b'A',b'B') or type(document) is not bytes or not document:raise ValueError('contexto')
    return frame(b'firma-dual-aula/v1',b'Ed25519+ML-DSA-44',tenant,document,data)
def demo(case='valid'):
    if case not in ('valid','classical','pq','wrong-context','missing','wrong-pub'):raise ValueError('caso')
    with workspace() as p:
        k=key('Ed25519');pq.provision(p,'ML-DSA-44')
        m=message(b'A',b'D-001',b'contenido')
        s=sign(k,'Ed25519',m);write(p/'msg.bin',m);pq.sign(p,'key.pem','msg.bin','pq.sig')
        if case=='classical':s=flip(s)
        if case=='pq':write(p/'bad.sig',flip((p/'pq.sig').read_bytes()))
        v=message(b'B',b'D-001',b'contenido') if case=='wrong-context' else m
        write(p/'verify.bin',v)
        first=verify(k.public_key(),'Ed25519',v,s)
        if case=='wrong-pub':pq.provision(p,'ML-DSA-44','other.key','other.pub')
        second=False if case=='missing' else pq.verify(p,'other.pub' if case=='wrong-pub' else 'pub.pem','verify.bin','bad.sig' if case=='pq' else 'pq.sig')
        return first,second,first and second
if __name__=='__main__':
    for case in ('valid','classical','pq','wrong-context','missing','wrong-pub'):print(case,demo(case))
