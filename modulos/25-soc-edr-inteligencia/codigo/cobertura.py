"""Capacidad defensiva basada en fuente, parser, prueba y atención."""
def status(asset,source,parser,positive,negative,owner):
    if not asset:return "NOT_APPLICABLE"
    if not source:return "NO_TELEMETRY"
    if not parser:return "NO_PARSER"
    if not positive or not negative:return "UNTESTED"
    if not owner:return "UNOWNED"
    return "VERIFIED_FIXTURE"
def demo():return {"ready":status(True,True,True,True,True,True),"incomplete":status(True,True,True,True,False,True),"blind":status(True,False,False,False,False,True)}
if __name__=="__main__":print(demo())
