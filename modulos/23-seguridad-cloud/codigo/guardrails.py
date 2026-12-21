"""Modelo organizacional de controles de cuenta/proyecto."""
def check(action,account,approved):
    if action in {"disable-audit","public-db","delete-vault"}:return False
    return account in {"prod-aula","dev-aula"} and action in {"read","deploy"} and (action=="read" or approved is True)
def demo():return {"read":check("read","prod-aula",False),"deploy":check("deploy","prod-aula",True),"deny":check("disable-audit","prod-aula",True)}
if __name__=="__main__":print(demo())
