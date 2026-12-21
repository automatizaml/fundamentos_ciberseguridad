"""Modelo de ejecuciones de mantenimiento con lease; no instala timers."""
class Tareas:
    def __init__(self):self.en_curso=set();self.terminadas=set()
    def iniciar(self,id):
        if id in self.en_curso or id in self.terminadas:return False
        self.en_curso.add(id);return True
    def terminar(self,id):
        if id not in self.en_curso:return False
        self.en_curso.remove(id);self.terminadas.add(id);return True
def demo():
    t=Tareas();a=t.iniciar("dia1");b=t.iniciar("dia1");c=t.terminar("dia1");d=t.iniciar("dia1")
    return {"primera":a,"solapada":b,"fin":c,"duplicada":d,"siguiente":t.iniciar("dia2")}
if __name__=="__main__":print(demo())
