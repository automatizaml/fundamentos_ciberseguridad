"""Modelo de distribución FIRST TLP 2.0, no cifrado ni permiso legal."""
def share(mark,recipient,necessary,community=False):
    # recipient describes explicit recipient scope, not an inferred identity
    if mark not in {"TLP:RED","TLP:AMBER+STRICT","TLP:AMBER","TLP:GREEN","TLP:CLEAR"}:raise ValueError("mark")
    if recipient not in {"original","organization","client","community","public"}:raise ValueError("scope")
    if recipient=="original":return True
    if mark=="TLP:RED":return False
    if mark=="TLP:AMBER+STRICT":return necessary and recipient=="organization"
    if mark=="TLP:AMBER":return necessary and recipient in {"organization","client"}
    if mark=="TLP:GREEN":return recipient!="public" and community
    return True
def demo():return {"red":share("TLP:RED","organization",True),"strict":share("TLP:AMBER+STRICT","client",True),"amber":share("TLP:AMBER","client",True),"green":share("TLP:GREEN","public",True,True),"clear":share("TLP:CLEAR","public",False)}
if __name__=="__main__":print(demo())
