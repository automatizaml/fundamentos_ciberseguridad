"""Negociación SNI y ALPN real en memoria, sin DNS ni servidores externos."""
import ssl
from pki import build,files,HOST
from tls_bio import contexts,connect

def run(alpn=('http/1.1',),hostname=HOST):
    l=build();names=[]
    with files(l) as p:
        c,s=contexts(p,alpn=alpn)
        def callback(obj,server_name,ctx):
            names.append(server_name)
            if server_name!=HOST:return ssl.ALERT_DESCRIPTION_UNRECOGNIZED_NAME
        s.sni_callback=callback
        a,b,_,_=connect(c,s,hostname)
        return names[0],a.sslobj.selected_alpn_protocol(),b.sslobj.selected_alpn_protocol()

if __name__=='__main__':
    print('solo HTTP/1.1:',run())
    print('ambos:',run(('http/1.1','h2')))
    print('sin coincidencia:',run(('curso-test',)))
