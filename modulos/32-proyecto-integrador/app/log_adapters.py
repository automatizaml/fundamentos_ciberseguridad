"""Adaptadores defensivos de perfil cerrado. Entrada local no confiable; salida sin texto libre."""
import json
import re
from datetime import datetime
from .siem_model import WireEvent,CATALOG,LOCAL_MAX_AGE,LOCAL_FUTURE

LINE_MAX=16384
INPUTS=("journal.jsonl","syslog.log","nginx.jsonl","postgres.jsonl","docker.jsonl","application.jsonl")
# Syslog y journald son rutas alternativas; no duplicar la misma evidencia Linux.
AUTH_FAILURE=re.compile(r"^(?:Failed (?:password|publickey|keyboard-interactive(?:/pam)?) for )")
AUTH_SUCCESS=re.compile(r"^Accepted (?:password|publickey|keyboard-interactive(?:/pam)?) for ")
RFC5424=re.compile(r"^<([0-9]{1,3})>1 ([^ ]+) [^ ]+ (sshd|sshd-session) [^ ]+ [^ ]+ - (.*)$")
EPOCH=re.compile(r"^[0-9]{1,12}(?:\.[0-9]{1,9})?$")
SQLSTATES={"28P01":"postgres_auth_failure","28000":"postgres_auth_failure",
           "08000":"postgres_connection_error","08001":"postgres_connection_error",
           "08003":"postgres_connection_error","08004":"postgres_connection_error",
           "08006":"postgres_connection_error","08007":"postgres_connection_error","08P01":"postgres_connection_error"}
APP_CODES={"auth_failure":"application_auth_failure","auth_success":"application_auth_success",
           "access_denied":"application_access_denied","error":"application_error"}

class ParseError(ValueError):
    """Sólo código constante; nunca contenido del registro."""

def unique(pairs):
    result={}
    for key,value in pairs:
        if key in result:raise ParseError("DUPLICATE_FIELD")
        result[key]=value
    return result

def reject_constant(_):raise ParseError("NON_JSON_NUMBER")
def object_line(line):
    try:obj=json.loads(line,object_pairs_hook=unique,parse_constant=reject_constant)
    except (ValueError,RecursionError,UnicodeError):raise ParseError("INVALID_JSON") from None
    if not isinstance(obj,dict):raise ParseError("INVALID_OBJECT")
    return obj

def val(obj,key):
    value=obj.get(key)
    if not isinstance(value,str):raise ParseError("INVALID_FIELD")
    return value
def epoch(value):
    if type(value) is int and 0<=value<=4_102_444_800:return value
    if isinstance(value,str) and EPOCH.fullmatch(value):return int(value.split(".")[0])
    raise ParseError("INVALID_TIMESTAMP")
def iso(value):
    if not isinstance(value,str) or len(value)>64:raise ParseError("INVALID_TIMESTAMP")
    # PostgreSQL jsonlog: YYYY-MM-DD HH:MM:SS.mmm UTC; other profiles explicit offset.
    if value.endswith(" UTC"):value=value[:-4]+"+00:00"
    try:
        dt=datetime.fromisoformat(value)
        if dt.tzinfo is None:raise ValueError()
        return int(dt.timestamp())
    except (ValueError,OverflowError,OSError):raise ParseError("INVALID_TIMESTAMP") from None

def auth(message):
    if AUTH_FAILURE.match(message):return "linux_auth_failure"
    if AUTH_SUCCESS.match(message):return "linux_auth_success"
    return None

def project(source,line,now):
    """Devuelve evento, None (evento fuera del catálogo) o ParseError; nunca copia la línea."""
    if source not in INPUTS:raise ParseError("INVALID_SOURCE")
    if not isinstance(line,bytes) or len(line)>LINE_MAX:raise ParseError("LINE_LIMIT")
    try:line=line.decode("utf-8",errors="strict").rstrip("\r\n")
    except UnicodeError:raise ParseError("INVALID_UTF8") from None
    code=None
    if source=="syslog.log":
        # Perfil RFC5424 sin structured-data ni BOM, no autodetección ambigua RFC3164.
        m=RFC5424.fullmatch(line)
        if not m or int(m[1])>191:raise ParseError("SYSLOG_PROFILE")
        code=auth(m[4]);stamp=iso(m[2])
    else:
        d=object_line(line)
        if source=="journal.jsonl":
            producer=d.get("_COMM")
            if producer not in ("sshd","sshd-session"):return None
            code=auth(val(d,"MESSAGE"))
            micros=val(d,"__REALTIME_TIMESTAMP")
            if not re.fullmatch(r"[0-9]{1,16}",micros):raise ParseError("INVALID_TIMESTAMP")
            stamp=int(micros)//1_000_000
        elif source=="nginx.jsonl":
            status=val(d,"status")
            if not re.fullmatch(r"[1-5][0-9]{2}",status):raise ParseError("INVALID_STATUS")
            code="nginx_http_5xx" if status[0]=="5" else "nginx_http_4xx" if status[0]=="4" else None
            stamp=epoch(d.get("msec"))
        elif source=="postgres.jsonl":
            if d.get("error_severity") not in ("ERROR","FATAL","PANIC"):return None
            state=val(d,"state_code")
            if not re.fullmatch(r"[0-9A-Z]{5}",state):raise ParseError("INVALID_SQLSTATE")
            code=SQLSTATES.get(state);stamp=iso(d.get("timestamp"))
        elif source=="docker.jsonl":
            # Perfil Docker Engine events (no compose events). Ignorar Actor/Attributes.
            if d.get("Type")!="container":return None
            action=val(d,"Action")
            code={"start":"docker_service_started","die":"docker_service_stopped"}.get(action)
            # 'die' evita contar stop+die como dos detenciones.
            stamp=epoch(d.get("time"))
        else:
            # Contrato explícito de aplicación: evento semántico, no texto de petición.
            event=val(d,"event")
            code=APP_CODES.get(event);stamp=iso(d.get("timestamp"))
    if code is None:return None
    if not 0<=stamp<=4_102_444_800 or not -LOCAL_FUTURE<=now-stamp<=LOCAL_MAX_AGE-600:
        raise ParseError("OUTSIDE_TIME_PROFILE")
    return WireEvent(source=CATALOG[code][0],code=code,observed_at=stamp,count=1)
