"""Validación X.509 de servidor por biblioteca, sin acceso a stores del host."""
import ipaddress
from cryptography import x509
from cryptography.x509.verification import Store,PolicyBuilder,VerificationError
from pki import build,HOST,issue

def validate(leaf,intermediates,anchors,now,hostname=HOST):
    try: reference=x509.IPAddress(ipaddress.ip_address(hostname))
    except ValueError: reference=x509.DNSName(hostname)
    verifier=(PolicyBuilder().store(Store(anchors)).time(now).max_chain_depth(3)
              .build_server_verifier(reference))
    return verifier.verify(leaf,intermediates)

def check(leaf,intermediates,anchors,now,hostname=HOST):
    try:return len(validate(leaf,intermediates,anchors,now,hostname))
    except VerificationError:return 0

if __name__=='__main__':
    l=build();root=[l.root.cert];inter=[l.intermediate.cert]
    print('cadena correcta:',check(l.server.cert,inter,root,l.now))
    print('sin intermedio:',check(l.server.cert,[],root,l.now))
    print('SAN distinta:',check(l.server.cert,inter,root,l.now,'otro.test'))
    expired=issue('expirado',l.intermediate,l.now,dns=HOST,before=-3,after=-1)
    print('expirado:',check(expired.cert,inter,root,l.now))
