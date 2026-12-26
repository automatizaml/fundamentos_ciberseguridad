"""Diferencia de inventario sintético: versión esperada vs observada."""
def diff(expected,observed):
    return {"missing":sorted(expected.keys()-observed.keys()),"extra":sorted(observed.keys()-expected.keys()),"changed":sorted(k for k in expected.keys()&observed.keys() if expected[k]!=observed[k])}
def demo():return diff({"api":"v1","agent":"v2"},{"api":"v2","helper":"v1"})
if __name__=="__main__":print(demo())
