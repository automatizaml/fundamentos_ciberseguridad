"""Correlación de eventos con reloj monotónico y boot_id de fixture."""
def duracion(a,b):
    if a["boot"]!=b["boot"] or b["mono"]<a["mono"]:return None
    return b["mono"]-a["mono"]
def demo():
    a={"boot":"b1","mono":100,"utc":1000};b={"boot":"b1","mono":160,"utc":990};c={"boot":"b2","mono":10,"utc":1010}
    return {"misma_arranque":duracion(a,b),"otro_arranque":duracion(a,c),"utc_retrocede":b["utc"]<a["utc"]}
if __name__=="__main__":print(demo())
