"""Firma HMAC real de evento ficticio, reloj lógico y consumo secuencial."""
import hmac,hashlib,secrets
class Receptor:
    def __init__(self):self.key=secrets.token_bytes(32);self.vistos=set()
    def mac(self,event,t,body):
        # Formato de aula delimitado; event tiene alfabeto cerrado.
        return hmac.new(self.key,f"{event}:{t}:".encode()+body,hashlib.sha256).hexdigest()
    def recibir(self,event,t,body,mac,ahora):
        if event not in {"evt1","evt2","evt3"} or type(t) is not int or not isinstance(body,bytes) or len(body)>1024:return False
        if not isinstance(mac,str) or len(mac)!=64 or not mac.isascii():return False
        if abs(ahora-t)>60 or event in self.vistos:return False
        if not hmac.compare_digest(self.mac(event,t,body),mac):return False
        self.vistos.add(event);return True
def demo():
    r=Receptor();body=b'{"estado":"listo"}';m=r.mac("evt1",100,body)
    return {"alterado":r.recibir("evt1",100,b"otro",m,100),"valido":r.recibir("evt1",100,body,m,100),
            "repetido":r.recibir("evt1",100,body,m,100),"vencido":r.recibir("evt2",0,body,r.mac("evt2",0,body),100)}
if __name__=="__main__":print(demo())
