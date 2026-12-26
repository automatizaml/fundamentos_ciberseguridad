"""Imagen binaria EN MEMORIA con formato LAB27, no imagen de disco real."""
import struct
from huella import sha
HEADER=b"LAB27IMG"
def build(records):
    return HEADER+struct.pack(">H",len(records))+b"".join(struct.pack(">H",len(r))+r for r in records)
def parse(data):
    if not data.startswith(HEADER) or len(data)<10: raise ValueError("header")
    n=struct.unpack_from(">H",data,8)[0]; offset=10; rows=[]
    for i in range(n):
        if offset+2>len(data): raise ValueError("record header")
        length=struct.unpack_from(">H",data,offset)[0]; offset+=2
        if offset+length>len(data): raise ValueError("truncated")
        rows.append({"index":i,"offset":offset,"size":length,"sha256":sha(data[offset:offset+length])});offset+=length
    if offset!=len(data): raise ValueError("trailing bytes")
    return rows
