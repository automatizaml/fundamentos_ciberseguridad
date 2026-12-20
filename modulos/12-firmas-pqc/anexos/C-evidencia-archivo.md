# Anexo C — Evidencia, contexto, auditoría y política histórica

Desde la carpeta del módulo, abre PYTHONPATH=codigo python3 -B. Pega la preparación y ejecuta expresiones (o guárdalas en un script propio con el mismo PYTHONPATH). Cada fila fue evaluada en Linux de referencia. Solo fixtures y vectores públicos; no imprimir privadas ni datos de terceros. Salidas de hashes/curvas/longitudes son evidencia observada, no certificación.

```python
from aula import MENSAJE,flip
from dataclasses import replace
import firmas as f,evidencia as ev,flujo,merkle as mk,validacion as va,archivo as ar
k=f.key('Ed25519');pub=k.public_key()
m=ev.manifest('A','D-001',1,'usuario-A',MENSAJE)
sig=f.sign(k,'Ed25519',ev.binding(m))
def check(**kw):
    args=dict(pub=pub,m=m,signature=sig,content=MENSAJE,tenant='A',document='D-001',actor='usuario-A',revision=1)
    return ev.validate(**(args|kw))

files={'documento.bin':MENSAJE,'informe.json':b'{}'}
archive=ar.seal(k,files)
items=[b'alta',b'aceptacion',b'cierre']
r0=mk.root(items);proof=mk.proof(items,1);e=va.Evidence()
```

| Expresión Python | Resultado comprobado | Interpretación |
|---|---|---|
| `sorted(m)` | `['actor', 'consent_text', 'document', 'event', 'intent', 'revision', 'sha256', 'tenant', 'time_claim', 'v']` | Campos de evidencia |
| `len(ev.hashhex(MENSAJE))` | `64` | Digest documento hex |
| `check()` | `True` | Contexto autorizado |
| `check(content=b"otro")` | `False` | Contenido ajeno |
| `check(tenant="B")` | `False` | Tenant ajeno |
| `check(document="D-002")` | `False` | Documento ajeno |
| `check(actor="usuario-B")` | `False` | Actor ajeno |
| `check(revision=2)` | `False` | Revision distinta |
| `check(m=m.copy() \| {"consent_text":"v2"})` | `False` | Texto firmado no coincide |
| `check(m=m.copy() \| {"event":"E-002"})` | `False` | Evento cambiado |
| `check(m=m.copy() \| {"time_claim":"2027-01-01T00:00:00Z"})` | `False` | Fecha declarada cambiada |
| `check(signature=flip(sig))` | `False` | Firma alterada |
| `check(pub=f.key("Ed25519").public_key())` | `False` | Servicio con otra clave |
| `flujo.demo()` | `(True, 'pendiente', 'completo', 2)` | Idempotencia y dos actores |
| `len(proof)` | `2` | Cantidad de hermanos |
| `len(r0)` | `32` | Raíz SHA256 |
| `mk.verify(items[1],1,3,proof,r0)` | `True` | Inclusión |
| `mk.verify(b"otra",1,3,proof,r0)` | `False` | Hoja ajena |
| `mk.verify(items[1],0,3,proof,r0)` | `False` | Índice cambiado |
| `mk.verify(items[1],1,3,proof[:-1],r0)` | `False` | Prueba incompleta |
| `mk.verify(items[1],1,3,proof+(bytes(32),),r0)` | `False` | Prueba extra |
| `mk.verify(items[2],2,3,mk.proof(items,2),r0)` | `True` | Última impar |
| `mk.root(items)==mk.root(items+[items[-1]])` | `True` | Raíz colisión estructural al duplicar |
| `mk.checkpoint(items)!=mk.checkpoint(items+[items[-1]])` | `True` | Vinculación del tamaño |
| `mk.root([])` | `ValueError (rechazo)` | Árbol vacío fuera del modelo |
| `ar.check(pub,files,archive)` | `True` | Paquete íntegro |
| `ar.check(pub,{"documento.bin":MENSAJE},archive)` | `False` | Archivo omitido |
| `ar.check(pub,files \| {"informe.json":b"otro"},archive)` | `False` | Informe modificado |
| `ar.check(pub,files \| {"firma.der":b"extra"},archive)` | `False` | Archivo extra |
| `ar.check(f.key("Ed25519").public_key(),files,archive)` | `False` | Otra pública |
| `ar.manifest(files)==ar.manifest(dict(reversed(list(files.items()))))` | `True` | Orden de entradas |
| `ar.manifest({"../documento.bin":MENSAJE})` | `ValueError (rechazo)` | Ruta fuera del perfil |
| `va.assess(e).value` | `'válida según perfil'` | Histórico con evidencia |
| `va.assess(replace(e,reference=101)).value` | `'inválida'` | Vencido en referencia |
| `va.assess(replace(e,reference=90,now=80)).value` | `'inválida'` | Referencia futura |
| `va.assess(replace(e,revoked_at=0)).value` | `'inválida'` | Revocación en relación a t=50; modelo acotado |
| `va.assess(replace(e,revoked_at=40)).value` | `'inválida'` | Revocación en relación a t=50; modelo acotado |
| `va.assess(replace(e,revoked_at=50)).value` | `'inválida'` | Revocación en relación a t=50; modelo acotado |
| `va.assess(replace(e,revoked_at=51)).value` | `'válida según perfil'` | Revocación en relación a t=50; modelo acotado |
| `va.assess(replace(e,revoked_at=70)).value` | `'válida según perfil'` | Revocación en relación a t=50; modelo acotado |
| `va.assess(replace(e,revoked_at=100)).value` | `'válida según perfil'` | Revocación en relación a t=50; modelo acotado |
| `va.assess(replace(e,revoked_at=None)).value` | `'válida según perfil'` | Revocación en relación a t=50; modelo acotado |
| `va.assess(replace(e,integrity=False)).value` | `'inválida'` | Falta de integrity |
| `va.assess(replace(e,signature=False)).value` | `'inválida'` | Falta de signature |
| `va.assess(replace(e,trusted_path=False)).value` | `'indeterminada'` | Falta de trusted_path |
| `va.assess(replace(e,time_trusted=False)).value` | `'indeterminada'` | Falta de time_trusted |
| `va.assess(replace(e,revocation_known=False)).value` | `'indeterminada'` | Falta de revocation_known |
| `va.assess(replace(e,algorithm_allowed=False)).value` | `'indeterminada'` | Falta de algorithm_allowed |
| `va.assess(replace(e,authorization=False)).value` | `'inválida'` | Falta de authorization |
| `va.assess(replace(e,coverage=False)).value` | `'inválida'` | Falta de coverage |
| `len(mk.proof([str(i).encode() for i in range(1)],0))` | `0` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(1)]))` | `1` | Capas de árbol según tamaño |
| `len(mk.proof([str(i).encode() for i in range(2)],0))` | `1` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(2)]))` | `2` | Capas de árbol según tamaño |
| `len(mk.proof([str(i).encode() for i in range(3)],0))` | `2` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(3)]))` | `3` | Capas de árbol según tamaño |
| `len(mk.proof([str(i).encode() for i in range(4)],0))` | `2` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(4)]))` | `3` | Capas de árbol según tamaño |
| `len(mk.proof([str(i).encode() for i in range(5)],0))` | `3` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(5)]))` | `4` | Capas de árbol según tamaño |
| `len(mk.proof([str(i).encode() for i in range(8)],0))` | `3` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(8)]))` | `4` | Capas de árbol según tamaño |
| `len(mk.proof([str(i).encode() for i in range(9)],0))` | `4` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(9)]))` | `5` | Capas de árbol según tamaño |
| `len(mk.proof([str(i).encode() for i in range(16)],0))` | `4` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(16)]))` | `5` | Capas de árbol según tamaño |
| `len(mk.proof([str(i).encode() for i in range(32)],0))` | `5` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(32)]))` | `6` | Capas de árbol según tamaño |
| `len(mk.proof([str(i).encode() for i in range(64)],0))` | `6` | Cantidad de hermanos según tamaño |
| `len(mk.levels([str(i).encode() for i in range(64)]))` | `7` | Capas de árbol según tamaño |

**Total: 70 expresiones evaluadas.** Los rechazos forman parte de la evidencia. No alteres validaciones para evitar excepciones.
