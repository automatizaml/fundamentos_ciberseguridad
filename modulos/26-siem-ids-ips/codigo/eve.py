"""Extrae metadatos EVE permitidos; conserva flow_id como texto exacto."""
import ipaddress
from eventos import utc
def project(e,sensor,epoch):
    utc(e["timestamp"])
    if not sensor or not epoch: raise ValueError("sensor scope")
    f=e.get("flow_id")
    if type(f) is not int or not 0<=f<2**64: raise ValueError("flow_id")
    typ=e.get("event_type")
    if typ not in {"alert","flow","dns","tls"}: raise ValueError("event type")
    result={"key":(sensor,epoch,str(f)),"event_type":typ,"timestamp":utc(e["timestamp"]).isoformat()}
    for k in ("src_ip","dest_ip"):
        result[k]=str(ipaddress.ip_address(e[k]))
    if typ=="alert":
        a=e["alert"]
        if type(a["signature_id"]) is not int or a["signature_id"]<1 or a["action"] not in {"allowed","blocked"}: raise ValueError("alert")
        result.update(sid=a["signature_id"],action=a["action"])
    return result
