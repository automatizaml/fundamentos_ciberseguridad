import importlib
def demo():
    criterios={
        "identidad":("identidad",lambda d:d["otro"] and d["baja"]),
        "password":("passwords",lambda d:d["valida"] and d["distinta"] and d["sales_distintas"]),
        "cuotas":("cuotas",lambda d:d["A"]==[True,True,True,False]),
        "totp":("totp",lambda d:d["acepta"] and not d["replay"]),
        "recuperacion":("recuperacion",lambda d:d["primero"] and not d["repetido"]),
        "firma_modelo":("passkey_modelo",lambda d:d["valida"] and not d["repetida"]),
        "sesion":("sesion",lambda d:d["antiguo"] is None and d["nuevo"]=="u1" and d["idle"] is None),
        "stepup_modelo":("stepup",lambda d:d["firma_fresca"] and not d["firma_antigua"]),
        "pkce":("pkce",lambda d:d["verifier"] and not d["otro"] and not d["replay"]),
        "codigo_modelo":("codigo_oauth",lambda d:d["canje"] and not d["replay"]),
        "jwt":("jwt_seguro",lambda d:all(d.values())),
        "oidc_modelo":("oidc",lambda d:all(d.values())),
        "key_lifecycle":("jwks",lambda d:d["solapamiento"]==[True,True] and d["retirado"] and d["nuevo"]),
        "refresh_sqlite":("refresh",lambda d:d["reuso"]=="REUSO" and d["familia"]=="INVALIDO"),
        "api_key_modelo":("api_keys",lambda d:d["valido"] and not d["revocada"] and not d["otro_tenant"]),
        "politica":("politica",lambda d:d["leer_A"] and not any(d[x] for x in ("otro","firmado","scope","bot"))),
        "delegacion":("delegacion",lambda d:d["scope"]==["rag:read"] and d["otro_tenant"]),
        "webhook":("webhook",lambda d:d["valido"] and not d["repetido"] and not d["alterado"]),
        "rag_acl":("rag_acl",lambda d:d["A"]==["a1"] and d["B"]==["b1"] and not d["otro"]),
        "rag_cache":("rag_cache",lambda d:all(d.values())),
        "herramientas":("herramientas",lambda d:d["lee"]=="PERMITIDO_LECTURA" and d["otro"]=="DENEGADO"),
        "aprobacion":("aprobacion",lambda d:d["aprobado"] and not d["argumentos"] and not d["repetido"]),
        "refresh_concurrente":("concurrencia_refresh",lambda d:d["estados"]==["REUSO","ROTADO"] and d["familia_revocada"] and d["sucesor"]=="INVALIDO"),
        "autz_transaccion":("autoridad_sqlite",lambda d:d["permitido"] and not any(d[x] for x in ("otro","firmado","version_antigua","baja")) and d["docs"]==[["A",1,2,"A-v2"],["A",2,1,"A-final"],["B",1,1,"B-v1"]]),
        "aprobacion_transaccion":("aprobacion_sqlite",lambda d:d["bien"] and d["efectos"]==1 and not any(d[x] for x in ("cambio","version","sin_permiso","repetida"))),
        "asgi":("api_aula",lambda d:d["estados"]==[401,401,200,404,404,404,404,422,413,200,200,200,403,200,200,401] and d["intacto"] and d["B"]=="Contrato B" and d["rag_A"]==["a1"] and d["rag_B"]==["b1"]),
    }
    r={k:"PASA_LOCAL" if check(importlib.import_module(m).demo()) else "FALLA" for k,(m,check) in criterios.items()}
    r.update({k:"NO_EJECUTADO" for k in ("idp_oidc","browser_bff","webauthn_real","mfa_provision_real","sender_binding_real","redis_concurrencia","postgres_rls","vector_store","llm_real","egreso_mcp","kms_rotacion","observabilidad_staging")})
    return {"controles":r,"locales":sum(v=="PASA_LOCAL" for v in r.values()),"total":len(r),"gate":"PENDIENTE"}
if __name__=="__main__":print(demo())
