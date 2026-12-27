# Runbook 02 · Compose, Nginx y monitoreo (candidato no ejecutado)

**Prerrequisitos:** VM propia aislada Linux con Docker/Compose verificados, usuario no root UID/GID válido, venv y archivos del módulo; no habilitar daemon a terceros, no usar socket Docker expuesto. Build puede necesitar red autorizada para dependencias; durante runtime limitar egreso, verificar configuración efectiva.

1. Completar init/TLS como en runbook 01, detener Uvicorn host.
2. Fijar versiones/digests concretos de imágenes, revisar advisories, generar lock y verificar hashes antes de aprobación. El Dockerfile es referencia, no release.
3. Confirmar UID/GID propios no cero y permisos exclusivos de .lab32 y .lab32-tls. El archivo hermano .lab32-credentials.json NO se monta en API.
4. Validar configuración renderizada; no enviar su salida si contiene datos sensibles.
~~~bash
export LAB_UID="$(id -u)"
export LAB_GID="$(id -g)"
test "$LAB_UID" != 0
test "$LAB_GID" != 0
docker compose config --quiet
docker compose build api
docker compose up -d api edge
docker compose ps
docker compose exec edge nginx -t -c /etc/nginx/lab.conf
~~~
Los pasos de build/up cambian únicamente servicios del proyecto LAB, no se ejecutaron aquí. Si un componente no arranca no quitar read_only/cap_drop a ciegas: revisar UID, tmpfs, bind, health y logs mínimos; ajustar diseño y repetir pruebas.

Opcionalmente usa [configuración central v1.1](09-ampliacion-v1.1.md) con compose.policy.yaml. Para una base SQLite v1 antigua migra offline antes de iniciar el contenedor; no reinicializar.

5. Desde host local con venv:
~~~bash
python -m app.client --edge
curl --cacert .lab32-tls/ca.pem https://127.0.0.1:8443/ready
~~~
Para un fixture nuevo independiente se añade la prueba web de identidad: python -m app.web_check --fresh-lab --edge, descrita en runbook 09; no ejecutarla después de app.client porque ya habrá creado un documento.

Esperado: create201, own200, cross404, metrics404, logout204, revoked401. API no publica 8000; edge sólo 127.0.0.1:8443. Validar con ss y compose ps. Comprobar usuario efectivo, no-root, capacidades, NNP, filesystem RO, cgroups y mounts específicos sin volcar environment completo. Las salidas de logs pueden incluir detalle: no copiar contenido sensible.
6. Monitor opcional:
~~~bash
docker compose --profile monitor up -d prometheus
docker compose ps
docker compose exec prometheus promtool check config /etc/prometheus/prometheus.yml
docker compose exec prometheus promtool check rules /etc/prometheus/rules.yml
~~~
Scrape privado; no puerto de host. Comprobar up, series y alertas en sandbox autorizado, no enviar alertas externas. Storage tmpfs no persistente.
7. Cierre: docker compose --profile monitor down (sin -v, sólo proyecto propio). No borrar volumen o imagen de otras cargas. Comprobar puertos. Registrar cada resultado NO_EJECUTADO/PASA_STAGING/FALLA. No activar producción.
