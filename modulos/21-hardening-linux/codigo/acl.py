"""ACL de acceso simplificada: usuario nombrado y máscara; sólo modelo."""
def acceso(owner,own_bits,uid,users,group_bits,mask,other,op):
    if op not in (1,2,4):return False
    if uid==owner:perms=own_bits
    elif uid in users:perms=users[uid]&mask
    elif group_bits:perms=0
    else:perms=other
    if group_bits and uid!=owner and uid not in users:
        for x in group_bits:perms|=x
        perms&=mask
    return bool(perms&op)
def demo():
    return {"dueno_w":acceso(10,6,10,{11:6},[],4,0,2),
            "nombrado_r":acceso(10,6,11,{11:6},[],4,0,4),
            "nombrado_w":acceso(10,6,11,{11:6},[],4,0,2),
            "grupo_w":acceso(10,6,12,{},[2,4],4,0,2),
            "ajeno_r":acceso(10,6,12,{},[],4,0,4)}
if __name__=="__main__":print(demo())
