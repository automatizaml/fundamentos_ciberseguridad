"""Comparación de configuración declarada y evidencia observada, sin state real."""
def diff(expected,observed):
    return {"missing":sorted(expected.keys()-observed.keys()),"extra":sorted(observed.keys()-expected.keys()),"changed":sorted(k for k in expected.keys()&observed.keys() if expected[k]!=observed[k])}
def demo():return diff({"db.public":False,"audit":True,"region":"cl-aula"},{"db.public":True,"audit":True,"extra":True})
if __name__=="__main__":print(demo())
