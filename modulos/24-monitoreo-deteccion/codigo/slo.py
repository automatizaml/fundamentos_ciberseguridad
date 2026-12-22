"""SLI request-based y burn-rate; None indica denominador ausente."""
def evaluate(good,total,target):
    if type(good)!=int or type(total)!=int or not 0<=good<=total or not 0<target<1:raise ValueError("rango")
    if total==0:return {"sli":None,"burn":None}
    return {"sli":good/total,"burn":((total-good)/total)/(1-target)}
def multiwindow(short,long,threshold):
    if threshold<=0:raise ValueError("umbral")
    if short is None or long is None:return "UNKNOWN"
    return "FIRING" if min(short,long)>=threshold else "OK"
def demo():
    a=evaluate(9900,10000,.999);b=evaluate(990,1000,.999)
    return {"sli":a["sli"],"burn":round(a["burn"],2),"alerta":multiwindow(a["burn"],b["burn"],6),"no_data":multiwindow(None,10,6)}
if __name__=="__main__":print(demo())
