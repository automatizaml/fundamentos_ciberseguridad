"""Matriz binaria con unknown separado; denominador explícito."""
def scores(rows):
    c={"tp":0,"fp":0,"tn":0,"fn":0,"unknown":0}
    for predicted,label in rows:
        if type(predicted) is not bool or type(label) is not bool: c["unknown"]+=1; continue
        c[("t" if predicted==label else "f")+("p" if predicted else "n")]+=1
    def div(a,b): return a/b if b else None
    return c|{"precision":div(c["tp"],c["tp"]+c["fp"]),"recall":div(c["tp"],c["tp"]+c["fn"])}
