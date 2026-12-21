"""Matriz de almacenamiento delimitada: sólo describe mounts ficticios."""
def decide(service,kind,source,mode):
    rules={("api","volume","docs","ro"),("worker","volume","docs","rw"),("db","volume","pgdata","rw"),("api","tmpfs","tmp","rw")}
    return (service,kind,source,mode) in rules
def demo():return {"lectura":decide("api","volume","docs","ro"),"escritura_api":decide("api","volume","docs","rw"),"bind_no_previsto":decide("api","bind","host","ro")}
if __name__=="__main__":print(demo())
