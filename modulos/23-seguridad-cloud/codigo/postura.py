"""CSPM de contrato cerrado: distingue falta de evidencia de falla."""
EXPECTED={"mfa":True,"db_publica":False,"storage_publico":False,"audit":True,"backup_restore":True,"metadata_restringida":True}
def check(observed):
    return {k:"NO_OBSERVADO" if k not in observed else "COINCIDE" if type(observed[k]) is type(v) and observed[k]==v else "REVISAR" for k,v in EXPECTED.items()}
def demo():return check({"mfa":True,"db_publica":True,"storage_publico":False,"audit":True})
if __name__=="__main__":print(demo())
