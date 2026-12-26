"""Comprueba dependencias de un plan simulado, no modifica reglas ni red."""
REQUIRED={("api","db"),("agent","manager"),("monitor","api")}
def review(removed):
    lost=sorted(REQUIRED&set(removed))
    return {"lost_required":lost,"status":"REVIEW_DEPENDENCIES" if lost else "PROPOSAL_ONLY"}
def demo():return {"bad":review({("api","db")}),"other":review({("test","test")})}
if __name__=="__main__":print(demo())
