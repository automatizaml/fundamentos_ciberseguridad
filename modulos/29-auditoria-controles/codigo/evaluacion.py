"""Estados y métricas originales de aula (no scoring NIST, ISO ni CIS)."""
def test_verdict(expected,observed,evidence_status):
    if evidence_status!="ADMISSIBLE":return "UNKNOWN"
    if observed is None:return "UNKNOWN"
    if type(expected)!=type(observed):return "FAIL"
    return "PASS" if expected==observed else "FAIL"
def control_verdict(required,results,applicable=True,na_approved=False):
    if applicable is not True:return "NA" if applicable is False and na_approved is True else "UNKNOWN"
    if not required or len(set(required))!=len(required):raise ValueError("required")
    states=[results.get(k,"UNKNOWN") for k in required]
    if any(s not in {"PASS","FAIL","UNKNOWN","NOT_RUN"} for s in states):raise ValueError("state")
    if "FAIL" in states:return "FAIL"
    if all(s=="PASS" for s in states):return "PASS"
    if "PASS" in states:return "PARTIAL"
    return "UNKNOWN"
def dashboard(statuses):
    valid={"PASS","FAIL","PARTIAL","UNKNOWN","NA"}
    if any(s not in valid for s in statuses):raise ValueError("state")
    counts={k:statuses.count(k) for k in sorted(valid)}
    n=len(statuses)-counts["NA"];conclusive=counts["PASS"]+counts["FAIL"]
    return {"counts":counts,"applicable":n,"conclusive_coverage":conclusive/n if n else None,"pass_of_applicable":counts["PASS"]/n if n else None,"pass_of_conclusive":counts["PASS"]/conclusive if conclusive else None}
def priority(impact,exposure,confidence):
    if impact not in ("high","medium","low","unknown") or exposure not in ("known","limited","unknown") or confidence not in ("confirmed","credible","unknown"):raise ValueError("scale")
    if impact=="high" and exposure=="known" and confidence=="confirmed":return "P1"
    if impact in ("high","unknown") or exposure=="unknown":return "P2_REVIEW"
    if impact=="medium":return "P2"
    return "P3"
def finding(criterion,observation,expected,evidence,impact,owner):
    if any(not isinstance(x,str) or not x.strip() for x in (criterion,observation,expected,evidence,impact,owner)):raise ValueError("incomplete")
    return {"criterion":criterion,"observed":observation,"expected":expected,"evidence":evidence,"impact":impact,"owner":owner,"state":"OPEN_REVIEW"}
def retest(original,after,required,approval):
    if original["criterion"]!=after["criterion"] or original["asset"]!=after["asset"] or original["tenant"]!=after["tenant"]:return "WRONG_SCOPE"
    if not after.get("version") or after.get("version")==original.get("version") or not after.get("ref"):return "HOLD_EVIDENCE"
    v=control_verdict(required,after["results"])
    return "CLOSED_CANDIDATE" if v=="PASS" and approval is True else "OPEN"
def exception(expiry,now,owner,compensating,reviewed):
    from plan import utc
    if utc(now)>=utc(expiry):return "EXPIRED"
    if not owner or not compensating or reviewed is not True:return "HOLD"
    return "ACCEPTANCE_REVIEW" # no cambia el hallazgo a PASS
