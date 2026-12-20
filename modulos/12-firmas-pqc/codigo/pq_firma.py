"""Firmas PQ reales de OpenSSL 3.5; parámetros permitidos, datos propios, archivos temporales."""
from aula import workspace,run,write,MENSAJE,flip
ALGS={'ML-DSA-44':2420,'ML-DSA-65':3309,'ML-DSA-87':4627,
      'SLH-DSA-SHA2-128s':7856,'SLH-DSA-SHA2-128f':17088,
      'SLH-DSA-SHAKE-128s':7856}
def provision(p,alg,keyfile='key.pem',pubfile='pub.pem'):
    if alg not in ALGS:raise ValueError('perfil')
    run(p,'genpkey','-algorithm',alg,'-out',keyfile)
    run(p,'pkey','-in',keyfile,'-pubout','-out',pubfile)
def sign(p,keyfile,msgfile,sigfile):
    run(p,'pkeyutl','-sign','-rawin','-inkey',keyfile,'-in',msgfile,'-out',sigfile)
def verify(p,pub,msg,sig):
    return run(p,'pkeyutl','-verify','-rawin','-pubin','-inkey',pub,'-in',msg,'-sigfile',sig,ok=False).returncode==0
def demo(alg='ML-DSA-44'):
    with workspace() as p:
        provision(p,alg)
        write(p/'msg.bin',MENSAJE);write(p/'changed.bin',flip(MENSAJE))
        sign(p,'key.pem','msg.bin','sig.bin')
        sig=(p/'sig.bin').read_bytes();write(p/'damaged.bin',flip(sig))
        provision(p,alg,'other.key','other.pub')
        return len(sig),verify(p,'pub.pem','msg.bin','sig.bin'),verify(p,'pub.pem','changed.bin','sig.bin'),verify(p,'pub.pem','msg.bin','damaged.bin'),verify(p,'other.pub','msg.bin','sig.bin')
if __name__=='__main__':
    for alg in ALGS:print(alg,demo(alg))
