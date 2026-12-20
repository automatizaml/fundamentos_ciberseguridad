"""ML-KEM real: encapsulación/decapsulación con CLI. No cifra documentos ni autentica identidad."""
from aula import workspace,run,write,flip
from hmac import compare_digest
ALGS={'ML-KEM-512':768,'ML-KEM-768':1088,'ML-KEM-1024':1568}
def demo(alg='ML-KEM-768'):
    if alg not in ALGS:raise ValueError('perfil')
    with workspace() as p:
        run(p,'genpkey','-algorithm',alg,'-out','key.pem')
        run(p,'pkey','-in','key.pem','-pubout','-out','pub.pem')
        run(p,'pkeyutl','-encap','-pubin','-inkey','pub.pem','-out','ct.bin','-secret','a.bin')
        run(p,'pkeyutl','-decap','-inkey','key.pem','-in','ct.bin','-secret','b.bin')
        a=(p/'a.bin').read_bytes();b=(p/'b.bin').read_bytes();ct=(p/'ct.bin').read_bytes()
        write(p/'changed.bin',flip(ct))
        r=run(p,'pkeyutl','-decap','-inkey','key.pem','-in','changed.bin','-secret','c.bin',ok=False)
        # FIPS 203 implicit rejection para ciphertext de longitud correcta: produce otro secreto.
        changed=r.returncode==0 and not compare_digest(a,(p/'c.bin').read_bytes())
        write(p/'short.bin',ct[:-1])
        wronglen=run(p,'pkeyutl','-decap','-inkey','key.pem','-in','short.bin','-secret','d.bin',ok=False).returncode!=0
        return len(ct),len(a),compare_digest(a,b),changed,wronglen
if __name__=='__main__':
    for alg in ALGS:print(alg,demo(alg))
