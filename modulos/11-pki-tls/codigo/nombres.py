"""Modelo reducidísimo de DNS-ID / IP-ID; validación real en ssl/cadena."""
import re,ipaddress
def normalize(s):
    if type(s) is not str or not s.isascii() or len(s)>253 or s.endswith('.'):
        raise ValueError('solo DNS ASCII sin punto final')
    s=s.lower()
    if any(not re.fullmatch(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?',x) for x in s.split('.')):
        raise ValueError('etiqueta inválida')
    return s

def dns_match(reference,presented):
    try:
        ref=normalize(reference)
        # Si es IP, no aplicar comodines DNS a la referencia.
        try:ipaddress.ip_address(ref);return False
        except ValueError:pass
        if presented.startswith('*.'):
            base=normalize(presented[2:])
            return len(base.split('.'))>=2 and ref.split('.')[1:]==base.split('.')
        return ref==normalize(presented)
    except (ValueError,AttributeError):return False

def ip_match(reference,presented):
    try:return ipaddress.ip_address(reference)==ipaddress.ip_address(presented)
    except ValueError:return False

if __name__=='__main__':
    for x in ('portal.test','a.example.test','a.b.example.test','example.test'):
        print(x,dns_match(x,'*.example.test'))
    print('IP-ID:',ip_match('127.0.0.1','127.0.0.1'))
