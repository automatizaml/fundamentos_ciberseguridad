# Runbook 01 · Arranque y validación local

**Ambiente:** carpeta del módulo, estación propia, sin datos reales. La prueba automatizada no instala servicios, genera datos en temporal y TLS loopback efímero. El recorrido manual crea una DB persistente de aula. Nunca ejecutar en carpeta que contenga datos efectivos ni publicar puertos.

## Paso 1 · Dependencias
En Linux/macOS, crear venv local. Revisar disponibilidad, origen y avisos de versiones; el archivo lista versiones observadas, no lock con hashes. No se ejecutó pip install en el entorno editorial porque ya estaban instaladas. En Windows, activar venv según shell, Python 3.12, validar permisos; no se probó.

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes --only-binary=:all: -r requirements-tooling.txt
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
python -m app.demo
python -m app.ops
python -m app.supply
~~~

Si falla TLS por certificados/fecha, verificar hora y CA propia, nunca desactivar verificación. Si fallan dependencias, no modificar versiones sin registrar cambio y retest.

## Paso 2 · Instancia persistente exclusivamente local
Antes de hacer init, asegurarse de que .lab32, .lab32-credentials.json y .lab32-tls no existen. No reutilizar una carpeta con datos. El CLI genera credenciales ficticias aleatorias privadas en archivo hermano del directorio montado.

~~~bash
python -m app.cli init
python -m app.tls_lab .lab32-tls
python -m uvicorn app.api:factory --factory --host 127.0.0.1 --port 9443 --ssl-certfile .lab32-tls/server.pem --ssl-keyfile .lab32-tls/server-key.pem --no-access-log --no-proxy-headers --limit-concurrency 32
~~~

**Actualización de LAB32 existente:** detener servidor, realizar respaldo verificado y migración explícita antes de arrancar según [runbook 15](15-siem-v1.7-operacion.md). Instalaciones nuevas inicializan v8. El runbook 10 documenta los fundamentos de MFA de v1.2.

La [interfaz web](08-frontend.md) se sirve en la raíz HTTPS del mismo proceso (https://127.0.0.1:9443/). Usa exclusivamente las credenciales de fixture y la CA local controlada.

En otra terminal, mismo entorno:
~~~bash
python -m app.client
curl --cacert .lab32-tls/ca.pem https://127.0.0.1:9443/ready
~~~

Cliente no imprime tokens; sólo status de seis contratos. No usar curl -k. Sin CA, rechazo esperado. Client crea un nuevo documento ficticio cada vez; usar sólo sandbox, controlar intentos login (ventana 60 s) y no loguear repetidamente sin pausa. Endpoint /metrics está accesible en loopback directo y no contiene doc/usuario.

Para autonomía de SIEM en VM Linux propia, privada, aislada y autorizada, iniciar en otra terminal: 

~~~bash
python -m app.siem_worker --dir .lab32 --authorized-isolated-linux-vm --continuous
~~~

Detener primero colector y worker al migrar o restaurar. No usar como root ni con PostgreSQL. Ver runbook 15.

## Paso 3 · Evidencia y cierre
Registrar versión Python, motor SQLite, commit, pruebas, hora y limitaciones. Detener Uvicorn con Ctrl-C, verificar que puerto ya no escucha. Conservar o limpiar manualmente sólo los archivos del laboratorio después de confirmar ruta/propietario; nunca ejecutar borrado recursivo indiscriminado. No incluir archivos privados en Git. La regresión automática y demo limpian sus temporales, El recorrido manual equivalente se comprobó por CLI en directorio temporal y TLS localhost:9443, con cierre y limpieza; no se ejecutó la instalación de paquetes ni el uso de curl en esa sesión.

## LAB32 v1.8 · Métricas del worker SQLite

SQLite conserva esquema 8. Opcionalmente crear directorio privado .lab32-metrics (modo 0700) y pasar --metrics-dir .lab32-metrics al worker. Arrancar proceso exporter separado con python -m app.siem_metrics --dir .lab32-metrics --authorized-isolated-linux-vm; scrape loopback 9464. [Runbook 16](16-siem-v1.8-escala.md). No exponer puerto. El nuevo worker PostgreSQL sólo es candidato, no sustituye el funcionamiento local.
