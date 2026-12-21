"""Modelo WORM/retención y hold, sin storage real."""
def can_delete(obj,role,now):
    return role=="retention-admin" and obj.get("hold") is False and now>=obj.get("until",float("inf"))
def demo():
    o={"version":"v2","hold":False,"until":30}
    return {"antes":can_delete(o,"retention-admin",29),"despues":can_delete(o,"retention-admin",30),"hold":can_delete(o|{"hold":True},"retention-admin",90),"app":can_delete(o,"api",90)}
if __name__=="__main__":print(demo())
