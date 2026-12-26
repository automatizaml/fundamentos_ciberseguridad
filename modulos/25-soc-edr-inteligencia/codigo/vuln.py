"""Orden local explicable: afectación confirmada, KEV, exposición, criticidad. No feeds."""
def prioritize(affected,kev,exposed,critical,cvss,epss):
    if type(affected)!=bool or any(type(x)!=bool for x in (kev,exposed,critical)) or not 0<=cvss<=10 or not 0<=epss<=1:raise ValueError("domain")
    if not affected:return "VERIFY_INVENTORY"
    if kev and exposed:return "URGENT_REVIEW"
    if critical and (kev or exposed or cvss>=9):return "HIGH_REVIEW"
    if epss>=.5:return "SCHEDULE_REVIEW"
    return "NORMAL_REVIEW"
def demo():return {"kev":prioritize(True,True,True,False,6,.02),"unconfirmed":prioritize(False,True,True,True,10,.9),"critical":prioritize(True,False,False,True,9,.01)}
if __name__=="__main__":print(demo())
