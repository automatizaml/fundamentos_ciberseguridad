"""Evento XML sintético con namespace, sólo perfil cerrado."""
import xml.etree.ElementTree as ET
NS="{http://schemas.microsoft.com/win/2004/08/events/event}"
def parse(text):
    if len(text)>8192 or "<!" in text: raise ValueError("profile")
    e=ET.fromstring(text); system=e.find(NS+"System")
    if e.tag!=NS+"Event" or system is None: raise ValueError("event")
    def field(key):
        elem=system.find(NS+key)
        if elem is None or not elem.text: raise ValueError(key)
        return elem.text
    return {"id":int(field("EventID")),"record":int(field("EventRecordID")),"channel":field("Channel")}
