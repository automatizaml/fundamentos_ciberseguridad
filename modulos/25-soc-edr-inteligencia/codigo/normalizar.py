"""Dos perfiles de simulación Windows/Linux. Campos estrictos, ninguna consulta SO."""
def normalize(row):
    if row.get("source")=="windows" and row.get("provider")=="Microsoft-Windows-Sysmon" and row.get("event_id")==1:
        required={"source","provider","event_id","host","boot","guid","parent_guid","pid","time"}
        if set(row)!=required:raise ValueError("schema")
        return dict(source="endpoint",host=row["host"],boot=row["boot"],id=row["guid"],parent=row["parent_guid"],pid=row["pid"],time=row["time"],kind="process_start")
    if row.get("source")=="linux" and row.get("kind")=="process_start":
        required={"source","kind","host","boot","process_ref","parent_ref","pid","time"}
        if set(row)!=required:raise ValueError("schema")
        return dict(source="endpoint",host=row["host"],boot=row["boot"],id=row["process_ref"],parent=row["parent_ref"],pid=row["pid"],time=row["time"],kind="process_start")
    raise ValueError("source")
WIN=dict(source="windows",provider="Microsoft-Windows-Sysmon",event_id=1,host="lab-a",boot="b1",guid="p2",parent_guid="p1",pid=11,time=100)
LIN=dict(source="linux",kind="process_start",host="lab-a",boot="b1",process_ref="p2",parent_ref="p1",pid=11,time=100)
def demo():return {"equal_profile":normalize(WIN)==normalize(LIN),"kind":normalize(WIN)["kind"]}
if __name__=="__main__":print(demo())
