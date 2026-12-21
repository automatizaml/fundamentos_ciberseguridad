"""Aplicación didáctica sin HTTP ni credenciales: API de funciones fija."""
from contextlib import contextmanager
from entrada import identificador
from permisos import sujetos,permitido
from flujo import decidir
from repositorio import preparar,buscar,actualizar,huella_estado
from auditoria import evento,serializar
@contextmanager
def transaccion(c):
    c.execute("BEGIN IMMEDIATE")
    try:
        yield
        c.execute("COMMIT")
    except BaseException:
        if c.in_transaction:c.execute("ROLLBACK")
        raise
def responder(status,**datos):return status,datos
def error(estado):
    return responder(estado,error={400:"entrada",404:"no disponible",409:"conflicto",503:"temporal"}[estado])
class FalloAula(RuntimeError):pass

class Portal:
    """El actor es elegido por un fixture interno, no declarado por un cliente."""
    def __init__(self):
        self.c=preparar();self.identidades=sujetos();self.n=0
    def cerrar(self):self.c.close()
    def registrar(self,s,accion,resultado,version):
        self.n+=1
        x=evento(f"C-{self.n}",s.id,s.tenant,accion,resultado,version)
        self.c.execute("INSERT INTO evento(tenant,actor,correlacion,payload) VALUES(?,?,?,?)",
                       (s.tenant,s.id,x["correlacion"],serializar(x)))
    def operar(self,actor,id,accion,version=None,fallo_aula=False):
        s=self.identidades.get(actor)
        if s is None or accion not in {"leer","enviar","aprobar","archivar"}:return error(404)
        try:identificador(id)
        except ValueError:return error(400)
        try:
            with transaccion(self.c):
                fila=buscar(self.c,s.tenant,id)
                if fila is None or not permitido(s,fila[0],accion):
                    self.registrar(s,accion,"denegado",0)
                    return error(404)
                r,titulo,v=fila
                if accion=="leer":
                    self.registrar(s,accion,"permitido",v)
                    return responder(200,id=r.id,titulo=titulo,estado=r.estado,version=v)
                status,destino=decidir(s,r,accion,version,v)
                if status!=200:
                    self.registrar(s,accion,"conflicto" if status==409 else "entrada",v)
                    return error(status)
                if not actualizar(self.c,r,v,destino):
                    self.registrar(s,accion,"conflicto",v)
                    return error(409)
                # Inyección exclusivamente de fallo operativo de aula, no ataque.
                if fallo_aula:raise FalloAula("fallo simulado antes del evento")
                self.registrar(s,accion,"permitido",v+1)
                return responder(200,id=r.id,estado=destino,version=v+1)
        except FalloAula:
            # Fallo didáctico modelado; errores SQLite inesperados se propagan.
            return error(503)
    def estado(self):return huella_estado(self.c)
    def eventos(self):return self.c.execute("SELECT payload FROM evento ORDER BY seq").fetchall()
def ejemplo():
    p=Portal()
    try:
        return [p.operar("CLARA","D-1","leer"),p.operar("ANA","D-1","enviar",1),
                p.operar("BETO","D-1","aprobar",2,fallo_aula=True),
                p.operar("BETO","D-1","aprobar",2),p.operar("CLARA","D-1","leer")]
    finally:p.cerrar()
if __name__=="__main__":print(ejemplo())
