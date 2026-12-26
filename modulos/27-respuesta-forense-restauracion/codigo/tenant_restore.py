"""Reconciliación por tenant de referencias DB/objetos, no RLS."""
def check(rows,objects):
    missing=[];unexpected=[];duplicate=[]
    expected=set()
    for r in rows:
        k=(r["tenant"],r["id"])
        if k in expected: duplicate.append(k)
        expected.add(k)
    actual=set(objects)
    return {"missing":sorted(expected-actual),"unexpected":sorted(actual-expected),"duplicate":sorted(duplicate)}
