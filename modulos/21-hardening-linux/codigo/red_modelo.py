"""Matriz declarativa de flujo; no socket, netfilter, rutas ni escaneo."""
FLUJOS={("vpn-admin","ssh",22),("publico","proxy",443),("proxy","api",8000),("api","db",5432)}
def permitido(origen,destino,puerto):return (origen,destino,puerto) in FLUJOS
def demo():
    return {"admin":permitido("vpn-admin","ssh",22),"publico_ssh":permitido("publico","ssh",22),
            "https":permitido("publico","proxy",443),"db_publica":permitido("publico","db",5432),
            "api_db":permitido("api","db",5432)}
if __name__=="__main__":print(demo())
