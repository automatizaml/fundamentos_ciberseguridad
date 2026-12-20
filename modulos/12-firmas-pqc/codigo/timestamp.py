"""RFC 3161 local con OpenSSL; TSA no acreditada. Verifica respuesta contra consulta y datos."""
from aula import workspace,write,run,MENSAJE,flip
from pki_firma import build,export
POLICY='1.3.6.1.4.1.32473.1.1'
CONF=b"""[tsa]
default_tsa=local
[local]
serial=serial.txt
crypto_device=builtin
signer_cert=leaf.pem
signer_key=leaf.key
signer_digest=sha256
certs=root.pem
default_policy=1.3.6.1.4.1.32473.1.1
digests=sha256
accuracy=secs:1
ordering=yes
tsa_name=yes
ess_cert_id_chain=no
ess_cert_id_alg=sha256
"""
def prepare(p,l,m=MENSAJE):
    export(p,l,tsa=True);(p/'empty').mkdir()
    write(p/'tsa.cnf',CONF);write(p/'serial.txt',b'01\n');write(p/'doc.bin',m)
    run(p,'ts','-query','-data','doc.bin','-sha256','-cert','-tspolicy',POLICY,'-out','req.tsq')
    run(p,'ts','-reply','-config','tsa.cnf','-queryfile','req.tsq','-out','resp.tsr')
def verify(p,mode,root='root.pem'):
    if mode not in ('req.tsq','other.tsq','doc.bin','changed.bin'):raise ValueError('caso')
    return run(p,'ts','-verify','-in','resp.tsr','-CAfile',root,'-CApath','empty',
               '-untrusted','leaf.pem','-queryfile' if mode.endswith('.tsq') else '-data',mode,ok=False).returncode==0
def demo():
    l=build()
    with workspace() as p:
        prepare(p,l)
        write(p/'changed.bin',flip(MENSAJE))
        run(p,'ts','-query','-data','doc.bin','-sha256','-cert','-tspolicy',POLICY,'-out','other.tsq')
        from aula import cert_bytes
        write(p/'otherroot.pem',cert_bytes(build().root.cert))
        return verify(p,'req.tsq'),verify(p,'doc.bin'),verify(p,'changed.bin'),verify(p,'other.tsq'),verify(p,'req.tsq','otherroot.pem')
if __name__=='__main__':print('consulta, datos, alteración, nonce distinto, raíz ajena:',demo())
