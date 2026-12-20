"""Un HTTPS de aula en 127.0.0.1, puerto SO; un cliente y una petición, cierre acotado."""
import socket,ssl,threading,subprocess,shutil
from pki import build,files,HOST
from tls_bio import contexts

BODY=b'aula PKI TLS'
RESPONSE=b'HTTP/1.1 200 OK\r\nContent-Length: '+str(len(BODY)).encode()+b'\r\nConnection: close\r\nContent-Type: text/plain\r\n\r\n'+BODY

def run(kind='python'):
    if kind not in ('python','curl','openssl'):raise ValueError('cliente fijo')
    l=build();errors=[];state={}
    with files(l) as p, socket.socket() as listener:
        cctx,sctx=contexts(p,alpn=('http/1.1',))
        sctx.set_alpn_protocols(['http/1.1'])
        listener.bind(('127.0.0.1',0));listener.listen(1);listener.settimeout(4)
        port=listener.getsockname()[1]
        def serve():
            try:
                conn,_=listener.accept()
                with conn:
                    conn.settimeout(4)
                    with sctx.wrap_socket(conn,server_side=True) as tls:
                        state['version']=tls.version();data=b''
                        # s_client con entrada vacía se cierra tras handshake, no HTTP.
                        while b'\r\n\r\n' not in data and len(data)<4096:
                            part=tls.recv(1024)
                            if not part:break
                            data+=part
                        if data.startswith(b'GET / HTTP/1.1\r\n') and b'\r\n\r\n' in data:
                            tls.sendall(RESPONSE)
            except Exception as e:errors.append(type(e).__name__)
        th=threading.Thread(target=serve,daemon=True);th.start()
        try:
            if kind=='python':
                with socket.create_connection(('127.0.0.1',port),timeout=4) as raw:
                    with cctx.wrap_socket(raw,server_hostname=HOST) as t:
                        t.sendall(b'GET / HTTP/1.1\r\nHost: portal.test\r\nConnection: close\r\n\r\n')
                        result=b''
                        while True:
                            part=t.recv(1024)
                            if not part:break
                            result+=part
                            if len(result)>4096:raise RuntimeError('respuesta enorme')
                ok=result==RESPONSE
            elif kind=='curl':
                result=subprocess.run(['curl','--disable','--noproxy','*','--max-time','4',
                    '--proto','=https','--http1.1','--cacert',str(p/'root.pem'),
                    '--resolve',f'{HOST}:{port}:127.0.0.1','--silent','--show-error','--fail',
                    f'https://{HOST}:{port}/'],capture_output=True,timeout=6)
                ok=result.returncode==0 and result.stdout==BODY
            else:
                result=subprocess.run(['openssl','s_client','-connect',f'127.0.0.1:{port}',
                    '-servername',HOST,'-verify_hostname',HOST,'-verify_return_error',
                    '-CAfile',str(p/'root.pem'),'-no-CApath','-no-CAstore','-tls1_3','-brief'],
                    input=b'',capture_output=True,timeout=6)
                ok=result.returncode==0 and b'Verification: OK' in result.stderr
        finally:
            th.join(6)
        if th.is_alive() or errors:raise RuntimeError(f'error servidor de aula: {errors}')
        return ok,state.get('version')

if __name__=='__main__':
    import sys
    print('HTTPS propio:',run(sys.argv[1] if len(sys.argv)==2 else 'python'))
