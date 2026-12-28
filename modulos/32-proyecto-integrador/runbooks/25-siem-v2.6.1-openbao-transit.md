# LAB32 v2.6.1 — Custodia externa con OpenBao Transit (candidato)

**Alcance:** laboratorio propio y descartable, datos sintéticos, SQLite y almacenamiento de laboratorio.
No sustituye la autorización y pruebas de despliegue en producción. No es un HSM ni una garantía de
independencia física. El proveedor HTTP está deliberadamente limitado a TLS local en la VM,
y conserva el socket Unix, control de UID y ancla de v2.6.

## 1. Por qué un KMS

En v2.6 la API no dispone de claves históricas, pero el custodio todavía lee archivos AES locales.
En esta versión, quien posee la credencial operativa puede solicitar operaciones criptográficas,
no exportar la clave. OpenBao Transit realiza AES-GCM y conserva los materiales; WORM retiene
los objetos y SQLite registra su estado. La API no recibe ni la credencial del KMS ni la clave.
La credencial sigue siendo sensible: un atacante con acceso al proceso custodio podría invocar
las operaciones que permite su ACL, de modo que esto no equivale a impedir todo descifrado.

```mermaid
flowchart LR
 A[SIEM API y worker] -->|UID + socket Unix| B[Custodio]
 B -->|TLS CA fijada + token limitado| C[OpenBao Transit]
 A --> D[SQLite: ancla y outbox]
 A --> E[Archivos WORM: bytes originales]
 F[Operador offline] -->|BYOK envuelto| C
 F --> G[Manifiesto y hash verificados]
 G --> B
```

## 2. Compatibilidad exacta y comprobación de identidad

El histórico LAB32V1 tiene cabecera de 7 bytes, nonce de 12 bytes, cifrado y etiqueta de 16 bytes.
LAB32V2 agrega una generación de 4 bytes big-endian. La AAD original (incluye propósito, tenant y
lote; v2 incluye generación) se preserva literalmente. Transit presenta el cuerpo en base64 con
prefijo vault:v1:; adaptamos el contenedor, no los datos históricos. Cada generación se importa
como clave AES-256-GCM de una versión (nombre que incorpora el ancla completa y generación).
No se rota internamente esa clave ni se permite exportación o backup en texto claro.

La operación BYOK usa la clave pública RSA-4096 de envoltura del servidor, RSA-OAEP SHA-256
sobre una llave AES efímera y AES-KWP sobre la clave histórica. La clave histórica no se envía
en claro. Por cada generación se genera un desafío aleatorio de 32 bytes localmente, se cifra
con AES-GCM bajo AAD separada del histórico y se conserva sólo cifrado y hash. El operador
exige que OpenBao lo descifre y que una segunda prueba, en sentido inverso, pueda descifrarse
con la implementación local. Así no depende de una etiqueta de inventario del KMS.
El manifiesto contiene fingerprints, ancla, generación y desafíos; se verifica contra su SHA-256
fijado por el operador y la ancla existente de SQLite. No es una atestación de hardware ni prueba
independiente si alguien controla simultáneamente manifiesto, pin y KMS.

## 3. Preparación y migración offline

1. Detener API y workers. Verificar restaurabilidad de la copia cifrada existente, ancla,
   inventario y scrub. Conservar una copia de claves bajo custodia independiente; no destruir.
2. Preparar OpenBao en VM de laboratorio propia, TLS obligatorio, CA de esa VM, listener
   accesible únicamente por loopback en 18200. Inicializar y desbloquear fuera del servicio.
   Montar Transit en ruta transit. No usar token root como credencial del runtime.
3. Preparar directorios privados, no symlinks, propietario correspondiente, modo 0700:
   custodio original (history.key y history.keys.*), importador (ca.pem y admin.token),
   destino (sin archivos de clave ni token de importación). Archivos 0600.
4. La ACL del importador temporal autoriza lectura de transit/wrapping_key, lectura de cada
   transit/keys/NOMBRE, creación/actualización de transit/keys/NOMBRE/import, cifrado y descifrado
   de cada nombre. La ACL operativa autoriza lectura de metadatos y actualización decrypt para
   cada generación; encrypt sólo para la activa. No conceder wildcard general, export,
   rotate, config, delete, gestión de tokens ni políticas. Para la forma exacta de los nombres
   y las ACL véase tests/transit_native.py. Emitir credenciales de vida limitada.
5. Ejecutar como usuario no-root, con procesos detenidos:

```bash
python -m app.history_transit --authorized-disposable-linux-vm \
  --offline-api-and-workers-stopped --keys-dir /ruta/privada/custodia \
  --admin-dir /ruta/privada/importador --manifest-dir /ruta/privada/transit
```

6. Registrar por canal independiente el hash presentado por el importador, contrastar el
   manifiesto y preparar transit-pin.json canónico: exactamente
   {"manifest_sha256":"HASH_VERIFICADO","version":1}. Colocar ca.pem y runtime.token
   sin salto de línea, modo 0600. Revocar credencial de importación. Guardar el original en
   custodia externa, no en el directorio de servicio. No publicar secretos en Git ni consoles.
7. Arrancar broker con proveedor explícito:

```bash
python -m app.history_kms --authorized-disposable-linux-vm serve \
  --transit-dir /ruta/privada/transit --socket-dir /ruta/privada/socket \
  --writer-uid UID_WORKER
```

   Para separación efectiva de roles, aplicar también los UID lectores y controles de
   directorios de v2.6; no ejecutar todo con el mismo usuario salvo fixture descartable.
   Si la instancia estaba en v2.5, ejecutar la configuración offline de v2.6 según runbook 24.
   Una instancia v2.6 ya vinculada al mismo socket y ancla no necesita reescribir los índices.
8. Validar consultas históricas, integridad, nuevo archivado, inventario, estado y scrub.
   Comparar hash de todos los objetos preexistentes. Reiniciar servicio sólo tras aceptación.

## 4. Fallos y recuperación segura

Cualquier error de TLS, autorización, respuesta, versión, manifiesto, identidad del material
o conexión produce error de custodia. No hay fallback de OpenBao a AES local. El proveedor
verifica metadatos y desafío antes de las operaciones; no mantiene una caché de claves.
El pipeline conserva eventos pendientes y no confirma si no puede verificar lo publicado.
Un fallo parcial de importación requiere HOLD y revisión humana: no se borra o sustituye
automáticamente las claves, ni se repite a ciegas. Un reintento exige revisión de cada nombre
y un plan verificado. No se promete disponibilidad de históricos ante caída de OpenBao.

## 5. Pruebas reproducibles

- tests/test_history_transit.py: servidor de contrato independiente con RSA-OAEP, AES-KWP y
  AES-GCM reales; verifica ambas generaciones, AAD, manifiesto, metadata, permisos del
  broker, fallo cerrado y ausencia de fallback.
- tests/transit_native.py: servidor OpenBao real 2.7.4 con imagen fijada por digest, TLS de CA
  efímera, almacenamiento en memoria y root token sólo en el bootstrap del fixture.
  Importación offline mediante CLI, ACL negativa y revocación del importador, broker real
  por socket Unix, SQLite y archivos reales, comparación de bytes antes/después, scrub
  y caída deliberada tras publicación de lote. No es prueba S3 o HA.
- .github/workflows/lab32-v261.yml: regresión completa y prueba native OpenBao separadas.

La imagen de prueba usa almacenamiento volátil para no dejar secretos, no para producción.
No desplegar esa configuración como servicio persistente. Se debe validar recuperación de
un KMS persistente, renovación de token, HA, latencia/capacidad, rotación coordinada,
independencia de identidades y un host separado antes de producción. No existe aún doble
autorización para operaciones sensibles; será la siguiente etapa.

## 6. Fuentes de implementación

La prueba usa una versión actualizada respecto al primer ensayo 2.5.3. Revisar siempre avisos de seguridad y ciclo de soporte antes de cualquier despliegue.

- https://github.com/openbao/openbao/releases/tag/v2.7.4
- https://github.com/openbao/openbao/security/advisories/

- https://openbao.org/docs/secrets/transit/
- https://openbao.org/docs/secrets/transit/keys/
- https://openbao.org/api-docs/secret/transit/
- https://openbao.org/docs/configuration/listener/tcp/
