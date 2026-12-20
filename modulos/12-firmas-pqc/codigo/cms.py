"""CMS SignedData detached/encapsulado real, verificado con OpenSSL y firmante fijado."""
from cryptography.hazmat.primitives.serialization import Encoding,pkcs7
from cryptography.hazmat.primitives import hashes
from cryptography import x509
from aula import workspace,write,run,cert_bytes,MENSAJE,flip
from pki_firma import build,fingerprint
def sign(pair,b,detached=True):
    if type(b) is not bytes or len(b)>131072:raise ValueError('datos aula')
    opts=[pkcs7.PKCS7Options.Binary]
    if detached:opts.append(pkcs7.PKCS7Options.DetachedSignature)
    return (pkcs7.PKCS7SignatureBuilder().set_data(b).add_signer(pair.cert,pair.key,hashes.SHA256())
          .sign(Encoding.DER,opts))
def verify(root,expected,sig,b,detached=True):
    if type(sig) is not bytes or not 0<len(sig)<=65536 or type(b) is not bytes or len(b)>131072:return False
    with workspace() as p:
        write(p/'root.pem',cert_bytes(root));write(p/'sig.der',sig)
        args=['cms','-verify','-inform','DER','-in','sig.der','-binary','-CAfile','root.pem',
              '-no-CApath','-no-CAstore','-purpose','smimesign','-signer','observed.pem','-out','out.bin']
        if detached:write(p/'msg.bin',b);args+=['-content','msg.bin']
        r=run(p,*args,ok=False)
        if r.returncode:return False
        try:
            certs=x509.load_pem_x509_certificates((p/'observed.pem').read_bytes())
            return len(certs)==1 and fingerprint(certs[0])==fingerprint(expected) and (p/'out.bin').read_bytes()==b
        except (ValueError,OSError):return False
def demo():
    l=build();s=sign(l.signer,MENSAJE)
    return verify(l.root.cert,l.signer.cert,s,MENSAJE),verify(l.root.cert,l.signer.cert,s,flip(MENSAJE)),verify(build().root.cert,l.signer.cert,s,MENSAJE)
if __name__=='__main__':print('válida, alterada, raíz diferente:',demo())
