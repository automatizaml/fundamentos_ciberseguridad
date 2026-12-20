"""Modelo de presupuesto y priorización de migración criptográfica. No estima fecha cuántica."""
from dataclasses import dataclass
SIZES={'Ed25519':64,'RSA-2048':256,'ML-DSA-44':2420,'ML-DSA-65':3309,'ML-DSA-87':4627,
       'SLH-DSA-SHA2-128s':7856,'SLH-DSA-SHA2-128f':17088}
def sig_budget(algorithm,documents,signatures=1):
    if algorithm not in SIZES or type(documents) is not int or not 0<=documents<=10**9 or type(signatures) is not int or not 1<=signatures<=100:raise ValueError('presupuesto')
    return SIZES[algorithm]*documents*signatures
def base64_size(n):
    if type(n) is not int or not 0<=n<=10**12:raise ValueError('tamaño')
    return 4*((n+2)//3)
@dataclass(frozen=True)
class Asset:
    name:str
    secrecy_years:int
    mig_years:int
    evidence_years:int
def priority(a,hypothetical_horizon):
    if any(type(x) is not int or not 0<=x<=100 for x in (a.secrecy_years,a.mig_years,a.evidence_years,hypothetical_horizon)):raise ValueError('escenario')
    return (max(0,a.secrecy_years+a.mig_years-hypothetical_horizon),
            max(0,a.evidence_years+a.mig_years-hypothetical_horizon))
def demo():
    a=Asset('archivo aula',8,3,12)
    return priority(a,10),sig_budget('ML-DSA-65',365000,2),sig_budget('Ed25519',365000,2)
if __name__=='__main__':print('brechas hipotéticas y bytes por año:',demo())
