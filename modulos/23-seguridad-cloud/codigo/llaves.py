"""Separación de deberes y ciclo de claves KMS de modelo."""
def permit(actor,action,status):
    if status!="active":return False
    return (actor,action) in {("crypto-app","encrypt"),("crypto-app","decrypt"),("key-admin","rotate"),("audit","describe")}
def destroy(status,approval_a,approval_b,recoverable,now,eligible):
    return status=="disabled" and approval_a=="owner" and approval_b=="security" and recoverable and now>=eligible
def demo():return {"app":permit("crypto-app","decrypt","active"),"admin_decrypt":permit("key-admin","decrypt","active"),"disabled":permit("crypto-app","decrypt","disabled"),"destroy_sin_restore":destroy("disabled","owner","security",False,20,10)}
if __name__=="__main__":print(demo())
