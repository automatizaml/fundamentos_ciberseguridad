"""Casos fijos de OpenSSL sobre archivos efímeros propios; no rutas o destinos del usuario."""
from aula import workspace,write,run,MENSAJE,flip
from pki_firma import build,export,cert_bytes
import cms,cades,timestamp
CASES={
 'dgst-sha256':('digest',True),
 'ec-positive':('ec',True),'ec-changed':('ec',False),
 'rsa-positive':('rsa',True),'rsa-changed':('rsa',False),'rsa-altered':('rsa',False),
 'ed-positive':('ed',True),'ed-changed':('ed',False),'ed-altered':('ed',False),
 'cert-subject':('cert',True),'cert-issuer':('cert',True),'cert-dates':('cert',True),
 'cert-fingerprint':('cert',True),'cert-serial':('cert',True),'cert-ku':('cert',True),
 'cert-checkend':('cert',True),'cert-checkend-late':('cert',False),
 'verify-signer':('cert',True),'verify-wrong-purpose':('cert',False),
 'cms-print':('cms',True),'cms-asn1':('cms',True),'cms-positive':('cms',True),
 'cms-changed':('cms',False),'cms-attached':('cms',True),
 'cades-positive':('cms',True),'cades-missing-ess':('cms',False),
 'ts-query-text':('time',True),'ts-reply-text':('time',True),'ts-verify-query':('time',True),
 'ts-verify-data':('time',True),'ts-verify-changed':('time',False),'ts-nonce-mismatch':('time',False)
}
def case(which):
    if which not in CASES:raise ValueError('caso fijo')
    group,want=CASES[which]
    with workspace() as p:
        l=build()
        if group=='time':
            timestamp.prepare(p,l)
            write(p/'changed.bin',flip(MENSAJE))
            run(p,'ts','-query','-data','doc.bin','-sha256','-cert','-tspolicy',timestamp.POLICY,'-out','other.tsq')
            base=['ts','-verify','-in','resp.tsr','-CAfile','root.pem','-CApath','empty','-untrusted','leaf.pem']
            commands={'ts-query-text':['ts','-query','-in','req.tsq','-text'],'ts-reply-text':['ts','-reply','-in','resp.tsr','-text'],
                      'ts-verify-query':base+['-queryfile','req.tsq'],'ts-verify-data':base+['-data','doc.bin'],
                      'ts-verify-changed':base+['-data','changed.bin'],'ts-nonce-mismatch':base+['-queryfile','other.tsq']}
        else:
            write(p/'msg.bin',MENSAJE);write(p/'changed.bin',flip(MENSAJE))
            if group=='digest':commands={'dgst-sha256':['dgst','-sha256','msg.bin']}
            elif group in ('ec','rsa','ed'):
                if group=='ec':run(p,'genpkey','-algorithm','EC','-pkeyopt','ec_paramgen_curve:P-256','-out','key.pem')
                elif group=='rsa':run(p,'genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:2048','-out','key.pem')
                else:run(p,'genpkey','-algorithm','ED25519','-out','key.pem')
                run(p,'pkey','-in','key.pem','-pubout','-out','pub.pem')
                opt=['-pkeyopt','rsa_padding_mode:pss','-pkeyopt','rsa_pss_saltlen:32','-pkeyopt','rsa_mgf1_md:sha256'] if group=='rsa' else []
                digest=['-digest','sha256'] if group!='ed' else []
                run(p,'pkeyutl','-sign','-rawin',*digest,'-inkey','key.pem','-in','msg.bin','-out','sig.bin',*opt)
                write(p/'corrupt.bin',flip((p/'sig.bin').read_bytes()))
                base=['pkeyutl','-verify','-rawin',*digest,'-pubin','-inkey','pub.pem',*opt]
                commands={group+'-positive':base+['-in','msg.bin','-sigfile','sig.bin'],
                          group+'-changed':base+['-in','changed.bin','-sigfile','sig.bin'],
                          group+'-altered':base+['-in','msg.bin','-sigfile','corrupt.bin']}
            elif group=='cert':
                export(p,l);base=['x509','-in','leaf.pem','-noout']
                commands={x:base+f for x,f in [('cert-subject',['-subject']),('cert-issuer',['-issuer']),('cert-dates',['-dates']),
                 ('cert-fingerprint',['-sha256','-fingerprint']),('cert-serial',['-serial']),('cert-ku',['-ext','keyUsage,extendedKeyUsage']),
                 ('cert-checkend',['-checkend','86400']),('cert-checkend-late',['-checkend','1209600'])]}
                v=['verify','-CAfile','root.pem','-no-CApath','-no-CAstore']
                commands['verify-signer']=v+['-purpose','smimesign','leaf.pem']
                commands['verify-wrong-purpose']=v+['-purpose','timestampsign','leaf.pem']
            else:
                write(p/'root.pem',cert_bytes(l.root.cert))
                write(p/'sig.der',cms.sign(l.signer,MENSAJE))
                write(p/'attached.der',cms.sign(l.signer,MENSAJE,False))
                write(p/'cades.der',cades.sign_der(l,MENSAJE))
                base=['cms','-verify','-binary','-inform','DER','-CAfile','root.pem','-no-CApath','-no-CAstore','-purpose','smimesign','-out','out.bin']
                commands={'cms-print':['cms','-cmsout','-inform','DER','-in','sig.der','-print'],
                  'cms-asn1':['asn1parse','-inform','DER','-in','sig.der','-i'],
                  'cms-positive':base+['-in','sig.der','-content','msg.bin'],'cms-changed':base+['-in','sig.der','-content','changed.bin'],
                  'cms-attached':base+['-in','attached.der'],'cades-positive':base+['-cades','-in','cades.der','-content','msg.bin'],
                  'cades-missing-ess':base+['-cades','-in','sig.der','-content','msg.bin']}
        r=run(p,*commands[which],ok=False)
        return (r.returncode==0)==want,want
if __name__=='__main__':
    import sys
    if len(sys.argv)>2:raise SystemExit('solo caso fijo')
    which=sys.argv[1] if len(sys.argv)==2 else 'cms-positive'
    result=case(which);print('resultado esperado:',result)
    if not result[0]:raise SystemExit(1)
