"""Compara evidencia declarativa con baseline, distingue ausente de falla."""
BASE={"ssh_root":"no","ssh_password":"no","app_usuario":"no_root","backup_restore":"ok","audit":"activo"}
def comparar(actual):
    return {k:("NO_OBSERVADO" if k not in actual else "COINCIDE" if actual[k]==v else "REVISAR") for k,v in BASE.items()}
def demo():return comparar({"ssh_root":"no","ssh_password":"yes","app_usuario":"no_root","backup_restore":"ok"})
if __name__=="__main__":print(demo())
