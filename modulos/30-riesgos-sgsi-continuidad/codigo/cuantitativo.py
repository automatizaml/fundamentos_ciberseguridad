"""Modelos de aula offline; unidades explícitas, no calibrados a un negocio real."""
import math
import random
import statistics
from itertools import combinations

def number(x, lo=0, hi=math.inf):
    if isinstance(x,bool) or not isinstance(x,(int,float)) or not math.isfinite(x) or not lo<=x<=hi:
        raise ValueError(f"valor fuera de dominio: {x!r}")
    return x

def positive(x):
    number(x)
    if x<=0: raise ValueError("se requiere valor positivo")
    return x

def integer(x, lo=0, hi=1000000):
    number(x,lo,hi)
    if not isinstance(x,int): raise ValueError("entero requerido")
    return x

def probability(p): return number(p,0,1)

def any_event(rate, years=1):
    return -math.expm1(-number(rate)*number(years))

def rate_for(p, years=1):
    probability(p); positive(years)
    if p==1: raise ValueError("p=1 no tiene tasa finita")
    return -math.log1p(-p)/years

def common_failure(p1,p2,q):
    # Causa común de probabilidad q; fuera de ella fallas propias p1/p2 independientes.
    return probability(q)+(1-q)*probability(p1)*probability(p2)

def zero_poisson(exposure, detection=1, alpha=.05):
    positive(exposure); positive(detection); probability(detection)
    positive(alpha); probability(alpha)
    if alpha==1: raise ValueError("nivel unilateral degenerado")
    return -math.log(alpha)/(exposure*detection)

def zero_binomial(n,alpha=.05):
    integer(n,1); positive(alpha); probability(alpha)
    if alpha==1: raise ValueError("nivel unilateral degenerado")
    return -math.expm1(math.log(alpha)/n)

def beta_update(a,b,n,x):
    positive(a); positive(b); integer(n); integer(x,0,n)
    a,b=a+x,b+n-x
    return {"a":a,"b":b,"mean":a/(a+b),"sd":math.sqrt(a*b/((a+b)**2*(a+b+1)))}

def cost_event(hours,arrival,recovered,margin,extra_hours,extra_rate,external,penalty=0):
    vals=(hours,arrival,margin,extra_hours,extra_rate,external,penalty)
    for x in vals: number(x)
    lost=hours*arrival*(1-probability(recovered))*margin
    labor=extra_hours*extra_rate
    return {"lost_margin":lost,"extra_labor":labor,"external":external,"penalty":penalty,
            "total":lost+labor+external+penalty}

def triangle(a,m,b):
    for x in (a,m,b): number(x)
    if not a<=m<=b: raise ValueError("mínimo <= moda <= máximo")
    # Diferencias, mejor estabilidad que cuadrados absolutos grandes y cercanos.
    return ((a+m+b)/3, ((a-m)**2+(a-b)**2+(m-b)**2)/36)

def compound_moments(rate,mean,variance):
    number(rate); number(mean); number(variance)
    return {"ale":rate*mean,"variance":rate*(variance+mean**2)}

def lognormal_params(median,p95):
    positive(median); positive(p95)
    if p95<median: raise ValueError("p95 menor que mediana")
    sigma=math.log(p95/median)/1.6448536269514722
    return {"mu_log":math.log(median),"sigma_log":sigma,"mean":median*math.exp(sigma**2/2)}

def discrete_mean(points):
    if not points: raise ValueError("distribución vacía")
    for x,p in points: number(x); probability(p)
    if not math.isclose(sum(p for _,p in points),1,abs_tol=1e-12,rel_tol=0):
        raise ValueError("probabilidades no suman 1")
    return sum(x*p for x,p in points)

def poisson(rng,rate):
    number(rate,0,30)
    if rate==0: return 0
    limit=math.exp(-rate)
    product=1.; k=0
    while product>limit:
        k+=1
        product*=rng.random()
    return k-1

def simulate(rate,a,m,b,n=20000,seed=30):
    integer(n,1,200000); integer(seed,0,2**32-1)
    number(rate,0,30); triangle(a,m,b)
    rng=random.Random(seed)
    return [sum(rng.triangular(a,b,m) for _ in range(poisson(rng,rate))) for _ in range(n)]

def validate_losses(xs):
    if not xs: raise ValueError("muestra vacía")
    for x in xs: number(x)
    return sorted(xs)

def alpha_level(alpha):
    positive(alpha); probability(alpha)
    if alpha==1: raise ValueError("cola vacía")
    return alpha

def tail(xs,alpha=.95,threshold=20000000):
    s=validate_losses(xs); n=len(s); alpha_level(alpha); number(threshold)
    # Estabilizar frontera de masas que deberían ser enteras.
    pos=alpha*n
    if 0<round(pos)<n and math.isclose(pos,round(pos),abs_tol=1e-10,rel_tol=0): pos=round(pos)
    var=s[math.ceil(pos)-1]
    mass=n-pos if pos<n else n*(1-alpha)
    whole=math.floor(mass); frac=mass-whole
    worst=sum(s[n-whole:]) if whole else 0
    if frac: worst+=frac*s[n-whole-1]
    return {"n":n,"mean":statistics.fmean(s),"var":var,"es":worst/mass,
            "exceedance":sum(x>threshold for x in s)/n,"zero":s.count(0)/n}
    
def wilson(x,n,z=1.959963984540054):
    integer(n,1); integer(x,0,n); positive(z)
    p=x/n; denom=1+z*z/n
    center=(p+z*z/(2*n))/denom
    width=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/denom
    return [max(0,center-width),min(1,center+width)]

def convergence(rate,a,m,b,ns,seed,threshold):
    out=[]
    for n in ns:
        integer(n,2,200000)
        xs=simulate(rate,a,m,b,n,seed)
        estimate=tail(xs,.95,threshold)
        k=sum(x>threshold for x in xs)
        out.append({"n":n,"mean":estimate["mean"],"se_mean":statistics.stdev(xs)/math.sqrt(n),
                    "p_exceed":k/n,"wilson":wilson(k,n),"var95":estimate["var"],"es95":estimate["es"]})
    return out

def dependence(p,q,loss=10000000):
    probability(p); number(q,0,p); number(loss)
    if q==1: r=0
    else: r=(p-q)/(1-q)
    both=q+(1-q)*r*r
    one=2*(p-both)
    none=1-one-both
    return {"conditional":r,"none":none,"one":one,"both":both,
            "mean":loss*(one+2*both)}

def sensitivity(rate,mean,rate_range,mean_range):
    number(rate); number(mean)
    for lo,hi in (rate_range,mean_range):
        number(lo); number(hi,lo)
    if not rate_range[0]<=rate<=rate_range[1] or not mean_range[0]<=mean<=mean_range[1]:
        raise ValueError("base fuera del rango")
    factors=[{"factor":"rate","low":rate_range[0]*mean,"high":rate_range[1]*mean},
             {"factor":"severity","low":mean_range[0]*rate,"high":mean_range[1]*rate}]
    return sorted(factors,key=lambda f:f["high"]-f["low"],reverse=True)

def parameter_uncertainty(a,m,b,severity,n=2000,seed=30):
    triangle(a,m,b); number(b,0,30); number(severity); integer(n,1,50000); integer(seed,0,2**32-1)
    rng=random.Random(seed)
    rates=[rng.triangular(a,b,m) for _ in range(n)]
    # Dos distribuciones diferentes: expectativa condicional y predictiva anual.
    conditional=[r*severity for r in rates]
    predictive=[poisson(rng,r)*severity for r in rates]
    return {"conditional_ale":tail(conditional,.95,10000000),
            "predictive":tail(predictive,.95,10000000)}

def treatment(rate,mean,reduce_rate,reduce_severity,cost,initial,years,discount):
    number(rate); number(mean); probability(reduce_rate); probability(reduce_severity)
    number(cost); number(initial); integer(years,1,100); number(discount,0,1)
    now=rate*mean
    target=rate*(1-reduce_rate)*mean*(1-reduce_severity)
    benefit=now-target-cost
    return {"current_ale":now,"target_ale":target,"annual_net":benefit,
            "npv":-initial+sum(benefit/(1+discount)**t for t in range(1,years+1))}

def portfolio(options,budget,required):
    """Beneficios aditivos SOLO para opciones declaradas disjuntas; enumerate <=15."""
    number(budget); required=set(required)
    if len(options)>15 or len({o["id"] for o in options})!=len(options):
        raise ValueError("opciones demasiadas o duplicadas")
    for o in options:
        number(o["cost"]); number(o["benefit"])
        if not isinstance(o["covers"],list): raise ValueError("covers requiere lista")
    best=None
    for n in range(len(options)+1):
        for group in combinations(options,n):
            cost=sum(o["cost"] for o in group)
            covers=set().union(*(set(o["covers"]) for o in group))
            if cost<=budget and required<=covers:
                benefit=sum(o["benefit"] for o in group)
                result={"chosen":[o["id"] for o in group],"cost":cost,"benefit":benefit}
                if best is None or (benefit,-cost)>(best["benefit"],-best["cost"]): best=result
    return best

def transfer(loss,deductible,limit,premium):
    for value in (loss,deductible,limit,premium): number(value)
    paid=min(max(loss-deductible,0),limit)
    return {"payout":paid,"retained_plus_premium":loss-paid+premium}
