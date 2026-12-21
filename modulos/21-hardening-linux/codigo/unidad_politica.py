"""Política declarativa para servicio de sólo lectura; no score systemd."""
def evaluar(config):
    esperado={"User":"app-aula","NoNewPrivileges":"yes","ProtectSystem":"strict","ProtectHome":"yes",
              "PrivateTmp":"yes","CapabilityBoundingSet":"","UMask":"0077"}
    return {k:"PENDIENTE" if k not in config else ("COINCIDE" if config[k]==v else "REVISAR") for k,v in esperado.items()}
def demo():return evaluar({"User":"app-aula","NoNewPrivileges":"yes","ProtectSystem":"strict","ProtectHome":"yes",
        "PrivateTmp":"yes","CapabilityBoundingSet":"","UMask":"0022"})
if __name__=="__main__":print(demo())
