"""Modelo de trust y permisos de una sesión temporal, no STS."""
def assume(actor,role,approved,mfa,now,ttl):
    if (actor,role)!=("operator","deploy") or not approved or not mfa or type(ttl)!=int or not 1<=ttl<=900:return None
    return {"role":role,"scope":["deploy-aula"],"iat":now,"exp":now+ttl}
def authorize(session,action,now):
    return bool(session and session["iat"]<=now<session["exp"] and action in session["scope"])
def demo():
    s=assume("operator","deploy",True,True,100,300)
    return {"vigente":authorize(s,"deploy-aula",399),"vencida":authorize(s,"deploy-aula",400),"otra":authorize(s,"delete-aula",200),"sin_mfa":assume("operator","deploy",True,False,100,300) is None}
if __name__=="__main__":print(demo())
