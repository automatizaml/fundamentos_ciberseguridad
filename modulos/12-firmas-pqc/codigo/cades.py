"""CMS con atributo de vinculación de certificado ESS vía OpenSSL -cades. No conformidad PAdES."""
from aula import workspace,run,write,MENSAJE,flip
from pki_firma import build,export,fingerprint
from cryptography import x509
def sign_der(l,b):
    if type(b) is not bytes or len(b)>131072:raise ValueError('datos')
    with workspace() as p:
        export(p,l);write(p/'msg.bin',b)
        run(p,'cms','-sign','-binary','-in','msg.bin','-signer','leaf.pem','-inkey','leaf.key',
            '-md','sha256','-cades','-outform','DER','-out','sig.der')
        return (p/'sig.der').read_bytes()
def verify_der(l,b,s):
    if type(b) is not bytes or len(b)>131072 or type(s) is not bytes or len(s)>65536:return False
    with workspace() as p:
        from aula import cert_bytes
        write(p/'root.pem',cert_bytes(l.root.cert));write(p/'msg.bin',b);write(p/'sig.der',s)
        r=run(p,'cms','-verify','-cades','-binary','-inform','DER','-in','sig.der','-content','msg.bin',
              '-CAfile','root.pem','-no-CApath','-no-CAstore','-purpose','smimesign','-signer','verified.pem','-out','out.bin',ok=False)
        if r.returncode:return False
        certs=x509.load_pem_x509_certificates((p/'verified.pem').read_bytes())
        return len(certs)==1 and fingerprint(certs[0])==fingerprint(l.signer.cert) and (p/'out.bin').read_bytes()==b
def demo():
    l=build();s=sign_der(l,MENSAJE)
    return verify_der(l,MENSAJE,s),verify_der(l,flip(MENSAJE),s),verify_der(l,MENSAJE,flip(s))
if __name__=='__main__':print('atributo de certificado, integridad, CMS alterado:',demo())
