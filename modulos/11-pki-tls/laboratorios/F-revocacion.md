# Laboratorio F — CRL y OCSP firmados

[Índice](../README.md) · [Teoría](../07-revocacion.md) · [Código fuente](../codigo/revocacion.py)

**Objetivo:** Comprobar estado con emisor, vigencia y CertID.

## Preparación

Desde la carpeta del módulo, activa el entorno aislado con la dependencia indicada en README. Usa Linux/macOS con Python 3.12 o entorno equivalente, OpenSSL/curl solo para O y P. Los scripts trabajan con claves efímeras, datos .test, memoria o loopback local (O). No instales una raíz ni emplees credenciales productivas.

## Paso 1 — Ejecutar el programa

```bash
python3 -B codigo/revocacion.py
```

Lee el código vinculado: identifica la entrada, el límite del modelo y las verificaciones. El programa principal imprime solo resultados didácticos.

## Paso 2 — Comprobar con aserciones

Abre un intérprete con PYTHONPATH=codigo python3 -B, o guarda temporalmente este bloque como script propio y ejecútalo con el mismo PYTHONPATH.

```python
from pki import build
from revocacion import crl,crl_status,response,ocsp_status
from cryptography.x509.ocsp import OCSPCertStatus
l=build(); c=l.server.cert; i=l.intermediate.cert
for obj,want in ((crl(l),'no listado'),(crl(l,[c.serial_number]),'revocado'),(crl(l,stale=True),'fuera de vigencia')):
    assert crl_status(c,i,obj,l.now)==want
for state in OCSPCertStatus:
    assert ocsp_status(c,i,response(l,state),l.now)==state.name
assert ocsp_status(l.client.cert,i,response(l),l.now)=='CertID distinto'
print('estados independientes comprobados')
```

**Resultado esperado y verificado:** Tres estados CRL y tres estados OCSP, rechazo de serial distinto.

## Paso 3 — Contraste y evidencia

Plantea acciones ante unknown vs firma inválida. Comprobadores de perfil limitado, sin consultas reales.

Entrega una tabla de comprobación esperada/observada y una explicación de qué propiedad se demuestra y cuál queda fuera. No guardes claves ni material sensible. Los controles negativos no deben resolverse desactivando verificación; ajusta el dato sintético para el siguiente caso.

## Cierre

Finaliza el intérprete. Los contextos cierran recursos y eliminan temporales propios; no hay garantía de borrado forense. No hay cambios persistentes de confianza. Para regresión, ejecuta python3 -B -m unittest discover -s tests -v.
