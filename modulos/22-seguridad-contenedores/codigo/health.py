"""Máquina de estados ilustrativa, no healthcheck Docker completo."""
def sequence(results,retries=3,start_samples=1):
    if retries<1 or start_samples<0:raise ValueError("periodo")
    fail=0;state="starting";states=[]
    for i,ok in enumerate(results):
        if ok:fail=0;state="healthy"
        elif i<start_samples and state=="starting":pass
        else:
            fail+=1
            if fail>=retries:state="unhealthy"
        states.append(state)
    return states
def demo():return {"estados":sequence([False,True,False,False,False,True]),"no_reinicia":True}
if __name__=="__main__":print(demo())
