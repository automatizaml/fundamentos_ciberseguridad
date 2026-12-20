"""PDF real mínimo de aula (CMS adbe.pkcs7.detached). No PAdES ni verificador general de PDF."""
import re,subprocess,shutil
from aula import workspace,write,flip
from pki_firma import build
from cms import sign,verify
CAP=8192
MARK=b'/ByteRange [0000000000 0000000000 0000000000 0000000000]'
def template(profile="cms"):
    if profile not in ("cms","cades"):raise ValueError("perfil")
    subfilter=b"adbe.pkcs7.detached" if profile=="cms" else b"ETSI.CAdES.detached"
    stream=b'BT /F1 18 Tf 50 740 Td (Acta sintetica de aula 001) Tj ET\n'
    objs=[
        b'<< /Type /Catalog /Pages 2 0 R /AcroForm << /Fields [7 0 R] /SigFlags 3 >> >>',
        b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R /Annots [7 0 R] >>',
        b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
        b'<< /Length '+str(len(stream)).encode()+b' >>\nstream\n'+stream+b'endstream',
        b'<< /Type /Sig /Filter /Adobe.PPKLite /SubFilter /'+subfilter+b' '+MARK+b' /Contents <'+b'0'*(CAP*2)+b'> >>',
        b'<< /Type /Annot /Subtype /Widget /FT /Sig /T (FirmaAula) /V 6 0 R /P 3 0 R /Rect [0 0 0 0] /F 4 >>']
    pdf=b'%PDF-1.7\n%\xe2\xe3\xcf\xd3\n';offsets=[]
    for j,obj in enumerate(objs,1):
        offsets.append(len(pdf));pdf+=str(j).encode()+b' 0 obj\n'+obj+b'\nendobj\n'
    start=len(pdf)
    pdf+=b'xref\n0 8\n0000000000 65535 f \n'+b''.join(f'{o:010d} 00000 n \n'.encode() for o in offsets)
    pdf+=b'trailer\n<< /Size 8 /Root 1 0 R >>\nstartxref\n'+str(start).encode()+b'\n%%EOF\n'
    a=pdf.index(b'/Contents <')+len(b'/Contents ');b=a+2+CAP*2
    br=(0,a,b,len(pdf)-b)
    replacement=b'/ByteRange ['+b' '.join(f'{v:010d}'.encode() for v in br)+b']'
    assert len(replacement)==len(MARK)
    return pdf.replace(MARK,replacement,1),br
def ranges(buf,br):
    if type(buf) is not bytes or len(buf)>131072 or type(br) is not tuple or len(br)!=4 or any(type(x) is not int for x in br):raise ValueError('entrada')
    z,a,b,c=br
    if z!=0 or not 0<a<b<=len(buf) or c!=len(buf)-b:raise ValueError('cobertura')
    if buf[a:a+1]!=b'<' or buf[b-1:b]!=b'>':raise ValueError('gap')
    return buf[:a]+buf[b:]
def der_size(buf):
    if len(buf)<2 or buf[0]!=0x30:raise ValueError('CMS')
    n=buf[1]
    if n<128:return 2+n
    k=n&127
    if not 1<=k<=3 or len(buf)<2+k or buf[2]==0:raise ValueError('longitud')
    n=int.from_bytes(buf[2:2+k],'big')
    if n<128:raise ValueError('no mínima')
    return 2+k+n
def build_pdf(l,profile="cms"):
    buf,br=template(profile);a,b=br[1:3]
    if profile=="cades":
        from cades import sign_der
        s=sign_der(l,ranges(buf,br))
    else:s=sign(l.signer,ranges(buf,br))
    if len(s)>CAP:raise ValueError('capacidad')
    return buf[:a+1]+s.hex().encode()+b'0'*(2*(CAP-len(s)))+buf[b-1:]
def check(l,buf,profile="cms"):
    # Perfil fijo: sin revisiones adicionales, objetos extra, dicts duplicados o alteraciones.
    original,br=template(profile);a,b=br[1:3]
    if type(buf) is not bytes or len(buf)!=len(original):return False
    try:
        if ranges(buf,br)!=ranges(original,br):return False
        h=buf[a+1:b-1]
        if len(h)!=2*CAP or re.fullmatch(rb'[0-9a-f]+',h) is None:return False
        raw=bytes.fromhex(h.decode());n=der_size(raw)
        if n>len(raw) or any(raw[n:]):return False
        if profile=="cades":
            from cades import verify_der
            return verify_der(l,ranges(buf,br),raw[:n])
        return verify(l.root.cert,l.signer.cert,raw[:n],ranges(buf,br))
    except ValueError:return False
def poppler_math(buf):
    """Comprobación cruzada opcional SOLO criptográfica; no valida la confianza del certificado."""
    if shutil.which('pdfsig') is None:return None
    with workspace() as p:
        write(p/'aula.pdf',buf)
        r=subprocess.run(['pdfsig','-nocert','-no-ocsp','aula.pdf'],cwd=p,capture_output=True,
                         text=True,timeout=10,env={'PATH':'/usr/bin:/bin','LC_ALL':'C','HOME':str(p)})
        return r.returncode==0 and 'Signature is Valid' in r.stdout
def demo(profile="cms"):
    l=build();buf=build_pdf(l,profile)
    return len(buf),check(l,buf,profile),check(l,buf.replace(b'Acta sintetica',b'Acta modificad',1),profile),check(l,buf+b'\n',profile),poppler_math(buf)
if __name__=='__main__':
    for profile in ('cms','cades'):print(profile,'bytes, válida, cambiado, añadido, PDFsig matemática (opcional):',demo(profile))
