"""Registro de plano control ficticio, no API ni formato cloud específico."""
def change(event,binding):
    if event.get("account")!=binding["account"] or event.get("tenant")!=binding["tenant"]: return "REJECT_SCOPE"
    if event.get("action") not in {"policy_change","snapshot_create","role_change"}: return "UNKNOWN"
    if event.get("result")!="ok": return "NOT_CONFIRMED"
    return "REVIEW_CHANGE" if not event.get("approved_ticket") else "MATCH_TICKET_REVIEW"
