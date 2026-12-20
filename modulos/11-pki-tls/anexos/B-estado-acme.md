# Anexo B — Estado, ACME y ciclo de vida

Ejecuta desde la carpeta del módulo: PYTHONPATH=codigo python3 -B. Primero pega la preparación; luego ejecuta las expresiones individualmente. Todas fueron evaluadas en el entorno de referencia. Los booleanos y excepciones son observaciones, no prueba de seguridad universal. Datos propios de aula; no imprime privadas.

```python
import pki as p, revocacion as rv, acme_model as ac, inventario as inv
from cryptography.x509.ocsp import OCSPCertStatus
from datetime import timedelta
l=p.build(); c=l.server.cert; i=l.intermediate.cert
root=l.root.cert; cli=l.client.cert
```

| Expresión Python | Salida observada | Interpretación |
|---|---|---|
| `inv.classify(root,l.now,0)` | `'vigente'` | Umbral 0 días para root |
| `inv.classify(root,l.now,7)` | `'vigente'` | Umbral 7 días para root |
| `inv.classify(root,l.now,14)` | `'vigente'` | Umbral 14 días para root |
| `inv.classify(root,l.now,30)` | `'renovar'` | Umbral 30 días para root |
| `inv.classify(root,l.now+timedelta(days=-2))` | `'aun no valido'` | Estimación temporal root: día -2 |
| `inv.classify(root,l.now+timedelta(days=8))` | `'vigente'` | Estimación temporal root: día 8 |
| `inv.classify(root,l.now+timedelta(days=31))` | `'vencido'` | Estimación temporal root: día 31 |
| `inv.classify(i,l.now,0)` | `'vigente'` | Umbral 0 días para i |
| `inv.classify(i,l.now,7)` | `'vigente'` | Umbral 7 días para i |
| `inv.classify(i,l.now,14)` | `'renovar'` | Umbral 14 días para i |
| `inv.classify(i,l.now,30)` | `'renovar'` | Umbral 30 días para i |
| `inv.classify(i,l.now+timedelta(days=-2))` | `'aun no valido'` | Estimación temporal i: día -2 |
| `inv.classify(i,l.now+timedelta(days=8))` | `'renovar'` | Estimación temporal i: día 8 |
| `inv.classify(i,l.now+timedelta(days=31))` | `'vencido'` | Estimación temporal i: día 31 |
| `inv.classify(c,l.now,0)` | `'vigente'` | Umbral 0 días para c |
| `inv.classify(c,l.now,7)` | `'renovar'` | Umbral 7 días para c |
| `inv.classify(c,l.now,14)` | `'renovar'` | Umbral 14 días para c |
| `inv.classify(c,l.now,30)` | `'renovar'` | Umbral 30 días para c |
| `inv.classify(c,l.now+timedelta(days=-2))` | `'aun no valido'` | Estimación temporal c: día -2 |
| `inv.classify(c,l.now+timedelta(days=8))` | `'vencido'` | Estimación temporal c: día 8 |
| `inv.classify(c,l.now+timedelta(days=31))` | `'vencido'` | Estimación temporal c: día 31 |
| `inv.classify(cli,l.now,0)` | `'vigente'` | Umbral 0 días para cli |
| `inv.classify(cli,l.now,7)` | `'renovar'` | Umbral 7 días para cli |
| `inv.classify(cli,l.now,14)` | `'renovar'` | Umbral 14 días para cli |
| `inv.classify(cli,l.now,30)` | `'renovar'` | Umbral 30 días para cli |
| `inv.classify(cli,l.now+timedelta(days=-2))` | `'aun no valido'` | Estimación temporal cli: día -2 |
| `inv.classify(cli,l.now+timedelta(days=8))` | `'vencido'` | Estimación temporal cli: día 8 |
| `inv.classify(cli,l.now+timedelta(days=31))` | `'vencido'` | Estimación temporal cli: día 31 |
| `inv.same_key(c,l.server.private)` | `True` | Par servidor correcto |
| `inv.same_key(c,l.client.private)` | `False` | Par mezclado |
| `inv.same_key(cli,l.client.private)` | `True` | Par cliente correcto |
| `inv.spki(c.public_key())==inv.spki(l.server.private.public_key())` | `True` | SPKI público |
| `len(inv.inventory(c,l.now)["fingerprint_sha256"])` | `64` | Huella 64 hex |
| `sorted(inv.inventory(c,l.now))` | `['fingerprint_sha256', 'issuer', 'not_after', 'status', 'subject']` | Campos de inventario |
| `inv.classify(c,l.now,-1)` | `ValueError (rechazo)` | Umbral inválido |
| `inv.classify(c,l.now,366)` | `ValueError (rechazo)` | Límite inválido |
| `rv.crl_status(c,i,rv.crl(l),l.now)` | `'no listado'` | No listado |
| `rv.crl_status(c,i,rv.crl(l,[c.serial_number]),l.now)` | `'revocado'` | Revocación real |
| `rv.crl_status(cli,i,rv.crl(l,[c.serial_number]),l.now)` | `'no listado'` | Otro serial |
| `rv.crl_status(c,i,rv.crl(l,stale=True),l.now)` | `'fuera de vigencia'` | Evidencia vencida |
| `rv.crl_status(c,i,rv.crl(p.build()),l.now)` | `'firma invalida'` | CRL de otra CA |
| `len(rv.crl(l))` | `0` | CRL sin entradas |
| `len(rv.crl(l,[c.serial_number]))` | `1` | CRL con una entrada |
| `rv.crl(l).issuer==i.subject` | `True` | Emisor CRL |
| `rv.crl(l).is_signature_valid(i.public_key())` | `True` | Firma CRL |
| `rv.crl(l).next_update_utc>l.now` | `True` | Ventana CRL |
| `rv.ocsp_status(c,i,rv.response(l),l.now)` | `'GOOD'` | GOOD local |
| `rv.ocsp_status(c,i,rv.response(l,OCSPCertStatus.REVOKED),l.now)` | `'REVOKED'` | REVOKED local |
| `rv.ocsp_status(c,i,rv.response(l,OCSPCertStatus.UNKNOWN),l.now)` | `'UNKNOWN'` | UNKNOWN local |
| `rv.ocsp_status(c,i,rv.response(l,stale=True),l.now)` | `'fuera de vigencia'` | OCSP vencido |
| `rv.ocsp_status(cli,i,rv.response(l),l.now)` | `'CertID distinto'` | CertID distinto |
| `rv.response(l).response_status.name` | `'SUCCESSFUL'` | Estado de respuesta OCSP |
| `rv.response(l).certificate_status.name` | `'GOOD'` | Estado de certificado |
| `rv.response(l).serial_number==c.serial_number` | `True` | Serial de SingleResponse |
| `rv.response(l).next_update_utc>l.now` | `True` | Ventana OCSP |
| `ac.Order(["portal.test"]).status.value` | `'pending'` | Orden inicial |
| `ac.Order(["portal.test","api.test"]).names==frozenset(("portal.test","api.test"))` | `True` | Conjunto de identificadores |
| `ac.Order(["otro.test"])` | `ValueError (rechazo)` | Fuera de alcance aula |
| `ac.Order([])` | `ValueError (rechazo)` | Sin nombres |
| `ac.Order(["portal.test"]).finalize(["portal.test"])` | `ValueError (rechazo)` | Finalización prematura |
| `ac.Order(["portal.test"]).authorization("api.test",True)` | `ValueError (rechazo)` | Autorización ajena |
| `len(ac.dns_value(b"token.thumbprint"))` | `43` | 43 caracteres base64url |
| `ac.dns_value(b"token.thumbprint")==ac.dns_value(b"token.thumbprint")` | `True` | Determinista |
| `ac.dns_value(b"token.thumbprint")!=ac.dns_value(b"otro.thumbprint")` | `True` | Cambiar token cambia digest |
| `ac.dns_value(b"")` | `ValueError (rechazo)` | Vector vacío rechazado |
| `ac.dns_value(bytes(1025))` | `ValueError (rechazo)` | Vector sobredimensionado |

**Total: 66 expresiones evaluadas.** Las excepciones esperadas se documentan como rechazo; no modifiques verificadores para evitarlas.
