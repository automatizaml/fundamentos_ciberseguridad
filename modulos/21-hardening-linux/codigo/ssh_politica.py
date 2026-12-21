"""Evalúa mapa explícito de política sshd; no parser ni cambio real."""
def evaluar(p):
    esperado={"permitrootlogin":"no","passwordauthentication":"no","pubkeyauthentication":"yes",
             "permitemptypasswords":"no","allowagentforwarding":"no"}
    return {k:("PENDIENTE" if k not in p else "COINCIDE" if p[k]==v else "REVISAR") for k,v in esperado.items()}
def demo():
    return evaluar({"permitrootlogin":"no","passwordauthentication":"yes","pubkeyauthentication":"yes","permitemptypasswords":"no"})
if __name__=="__main__":print(demo())
