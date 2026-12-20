"""Decisión de política histórica simplificada, sin consultar certificados ni TSA real."""
from dataclasses import dataclass,replace
from enum import Enum
class Status(Enum):
    VALID='válida según perfil';INVALID='inválida';INDETERMINATE='indeterminada'
@dataclass(frozen=True)
class Evidence:
    integrity:bool=True
    signature:bool=True
    trusted_path:bool=True
    time_trusted:bool=True
    cert_from:int=0
    cert_to:int=100
    reference:int=50
    now:int=200
    revocation_known:bool=True
    revoked_at:int|None=None
    algorithm_allowed:bool=True
    authorization:bool=True
    coverage:bool=True
def assess(e):
    if not all((e.integrity,e.signature,e.coverage,e.authorization)):return Status.INVALID
    if not e.algorithm_allowed or not e.trusted_path:return Status.INDETERMINATE
    if not e.time_trusted or not e.revocation_known:return Status.INDETERMINATE
    if not e.cert_from<=e.reference<=e.cert_to or e.reference>e.now:return Status.INVALID
    if e.revoked_at is not None and e.revoked_at<=e.reference:return Status.INVALID
    return Status.VALID
def demo():
    e=Evidence()
    return tuple(assess(x).value for x in (e,replace(e,time_trusted=False),replace(e,revoked_at=40),replace(e,revoked_at=70),replace(e,integrity=False)))
if __name__=='__main__':print(demo())
