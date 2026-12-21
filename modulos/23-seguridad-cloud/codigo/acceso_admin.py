"""Matriz JIT/break-glass: no autentica ni ejecuta cambios."""
def decide(actor,action,approved,mfa,expires,now,emergency=False):
    if expires<=now or not mfa:return "DENY"
    if emergency:return "REGISTRAR_EMERGENCIA" if actor=="custodio" and action=="recover" and approved else "DENY"
    return "ALLOW" if actor=="operador" and action in {"read","deploy"} and approved else "DENY"
def demo():return {"normal":decide("operador","deploy",True,True,20,10),"vencido":decide("operador","deploy",True,True,20,20),"emergencia":decide("custodio","recover",True,True,20,10,True)}
if __name__=="__main__":print(demo())
