# Runbook 08 · Interfaz web del proyecto integrador

## 1. Qué se implementó

LAB32 incorpora un panel de administración didáctico en español, servido desde FastAPI en la misma procedencia. HTML accesible, CSS adaptable y módulos ES JavaScript, sin CDN, bundler ni dependencias Node en ejecución. Esta edición usa JavaScript nativo en vez de Next.js/TypeScript para conservar la instalación Python reproducible y no añadir dependencias Node no disponibles en el entorno editorial. Es una decisión de implementación, no una recomendación universal para SaaS de producción.

| Pantalla | Implementación |
|---|---|
| Panel general | Contadores de documentos autorizados, intenciones, actividad y estado; agregados reales de SQLite |
| Documentos | Crear, listar, leer, editar con versión esperada; supresión lógica sólo gestor |
| Firma simulada | Visualiza contenido, versión y SHA-256; confirmación explícita; reintento idempotente de la misma intención |
| Búsqueda RAG | Recuperación léxica local, limitada a cinco resultados, con ACL antes de descifrado |
| Usuarios y tenant | Identidad actual, altas ficticias de lectores/editores, roles y estado, sesiones revocables; ver [runbook 09](09-ampliacion-v1.1.md) |
| Seguridad de acceso | MFA TOTP propio, enrolamiento/sustitución, recuperación de un uso y renovación; [runbook 10](10-identidad-mfa-v1.2.md) |
| Auditoría | Últimos 100 eventos autorizados; gestor verifica la cadena HMAC de su tenant (máx. 5.000) |
| Monitoreo | Agregaciones de eventos del ámbito autorizado; no son métricas históricas de disponibilidad ni estadísticas globales del servidor |
| Continuidad | Ensayo aislado real de backup y restore de fixture nuevo; runbook de CLI separado |
| Cumplimiento | Matriz de evidencias locales y pendientes; no certificación ni evaluación jurídica |
| Laboratorios | Guía de prácticas interactivas, ensayo de aislamiento y restauración; no ejecución arbitraria de comandos |

## 2. Arranque en Mac o Linux

Desde la raíz del repositorio:

~~~bash
cd modulos/32-proyecto-integrador
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
~~~

Antes de inicializar, comprueba que no existen las rutas .lab32, .lab32-tls y .lab32-credentials.json. Si ya tienes un laboratorio existente, conserva sus datos y no lo reinicialices; para v1/v2 anteriores, aplica la migración explícita con respaldo verificado del [runbook 10](10-identidad-mfa-v1.2.md). Nunca reutilices una ruta que contenga producción.

~~~bash
python -m app.cli init
python -m app.tls_lab .lab32-tls
python -m uvicorn app.api:factory --factory --host 127.0.0.1 --port 9443 --ssl-certfile .lab32-tls/server.pem --ssl-keyfile .lab32-tls/server-key.pem --no-access-log --no-proxy-headers --limit-concurrency 32
~~~

Abre https://127.0.0.1:9443/ desde la misma máquina. Usa un navegador/perfil de laboratorio donde puedas confiar exclusivamente en la CA pública efímera generada en .lab32-tls/ca.pem mediante el procedimiento de confianza local de tu navegador; no instales la clave privada ni la CA como confianza global permanente. El certificado de servidor dura tres días. Si aparece error TLS, verifica origen, fecha, huella y CA; no desactives la validación. En un entorno donde no puedas confiar en la CA de forma controlada, usa la prueba HTTPX con CA explícita.

Consulta localmente .lab32-credentials.json con un editor. Contiene seis credenciales nuevas aleatorias, no ejemplos de contraseñas reutilizables. Usa lab-a-manager para el recorrido completo, lab-a-editor para edición y lab-a-reader/lab-b-reader para observar restricciones. No publiques este archivo ni lo copies a documentación. El puerto Compose candidato es 8443; no se ha probado el proxy ni los contenedores.

## 3. Recorrido pedagógico

1. Accede como gestor de lab-a. Comprueba contadores inicialmente vacíos salvo actividad de autenticación.
2. Crea un documento de operaciones con texto ficticio "contrato alfa operaciones". Lee el documento. El navegador muestra datos como texto, no HTML.
3. Edita a versión 2. Compara SHA-256 y versión. La operación exige versión esperada; si otro actor editó antes, se rechaza con 409.
4. Abre Firma simulada, selecciona la versión, lee contenido y confirma. Repite el envío sin seleccionar de nuevo el documento: misma clave de idempotencia y mismo identificador; una nueva selección genera una nueva clave. Esta confirmación no es una firma legal ni OTP.
5. Busca "alfa", observa las coincidencias limitadas; abre un resultado. Consulta Auditoría y verifica la cadena de tu tenant.
6. Ejecuta Continuidad. El servidor genera una base y llaves temporales, crea dos sesiones en tenants diferentes, comprueba que el otro tenant recibe 404, cifra un snapshot, registra supresión posterior, restaura en otro archivo y comprueba cuarentena, revocación y ledger. La instancia activa nunca se copia ni se modifica por este ensayo. Un ensayo simultáneo por proceso; espera de diez segundos entre ejecuciones (no es rate limit distribuido).
7. Cierra sesión y accede como lab-b-reader: no debería haber documentos de lab-a; las operaciones de escritura están prohibidas en servidor incluso si se manipula la UI.
8. Consulta la matriz de Cumplimiento. Identifica controles pendientes antes de preparar un entorno de staging.

## 4. Fronteras de confianza y contrato

~~~text
Navegador ── HTTPS loopback ── FastAPI
   GET /                          HTML + CSS + JS del mismo origen
   /ui/api/*                      Cookie opaca __Host-lab32
                                  │
                                  Service: identidad, ACL, auditoría
                                  │
                                  SQLite/AES-GCM
Clientes técnicos ── /login, /docs, ... ── Bearer (sin cookie)
~~~

La pantalla nunca recibe el token en JSON. La cookie HttpOnly, Secure, SameSite=Strict, Path=/, sin Domain, dura 900 s; el servidor comprueba vigencia, revocación y rol, no acepta Authorization en rutas web y rechaza cookies ambiguas. Cerrar sesión revoca el token en DB y elimina la cookie. La cookie es compartida por pestañas del mismo host: no simular tenants distintos en pestañas simultáneas del mismo perfil; usar perfiles separados. Los tokens de API siguen siendo independientes en transporte, no en política de autorización.

Todos los fetch autenticados llevan X-Lab32-Request: 1; los POST/PUT/DELETE requieren además Origin exacto de la lista cerrada de loopback HTTPS en puertos 9443/8443. Sin CORS. No se infiere el origen de un Host suministrado por el cliente. El encabezado no es un secreto ni autentica por sí solo: reduce invocaciones desde otras procedencias en navegadores; el token, sesión y ACL siguen siendo obligatorios. Las listas/lecturas existentes escriben auditoría, por ello también se aplica encabezado a GET autenticado. No usar los puertos de origen permitidos para otros servicios no confiables.

CSP de la página permite sólo scripts, CSS y conexiones del mismo origen, bloquea frames y otros tipos; no usa inline ni eval. La API mantiene su CSP restrictiva. El DOM inserta datos con textContent/nodos de texto; no usa innerHTML. No se almacenan tokens, documentos ni claves en Web Storage. El control visual de botones no es autorización; todas las operaciones llamarán Service. Las tablas de auditoría y agregaciones SQL usan tenant y rol del servidor, y parámetros, nunca un tenant elegido por el navegador.

La verificación HMAC local comprueba integridad hasta el último evento disponible, no detecta por sí sola un truncado de cola consistente ni constituye no repudio. El ancla externa está pendiente. El gestor de tenant no es operador global: no hay rutas web para descargar la DB, restaurar datos activos, rotar claves, ejecutar shell, gestionar otros tenants o revelar métricas globales. Desde v1.1 administra sólo lectores y editores propios, sin modificar cuentas gestoras.

Referencias para estudiar: [OWASP CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html), [MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie), [MDN Secure cookie configuration](https://developer.mozilla.org/en-US/docs/Web/Security/Practical_implementation_guides/Cookies).

## 5. Pruebas y verificación visual

~~~bash
python -m unittest discover -s tests -v
node --check app/web_static/app.js
~~~

Las pruebas web ejercitan contratos ASGI y HTTP real/TLS, no la ejecución de JS en un navegador. Para smoke visual opcional hay un script Playwright en tests/browser/smoke.cjs. Requiere Playwright y Chromium instalados y una instancia nueva por ensayo; no se añaden al runtime de LAB32. El script exige un servidor TLS local en 9443, credenciales generadas en un entorno temporal, y pin SHA-256 SPKI de ese certificado efímero únicamente. El pin de prueba no equivale a validación de CA; la prueba HTTPX verifica CA y hostname. No utilizar flags de confianza indiscriminada ni otros sitios con ese perfil.

Para ejecutar el smoke, crear un directorio temporal de aula con subdirectorio data y tls mediante los comandos CLI anteriores con --dir RUTA/data y app.tls_lab RUTA/tls. Arrancar Uvicorn con LAB32_DIR=RUTA/data y su certificado. En otra terminal, con Playwright instalado y Chromium accesible:

~~~bash
export LAB32_BROWSER_ROOT=/ruta/temporal/de/aula
export LAB32_BROWSER_PIN=$(openssl x509 -in "$LAB32_BROWSER_ROOT/tls/server.pem" -pubkey -noout | openssl pkey -pubin -outform DER | openssl dgst -sha256 -binary | openssl base64 -A)
node tests/browser/smoke.cjs
~~~

Opcionales LAB32_CHROMIUM (ruta del binario), LAB32_PLAYWRIGHT (módulo instalado) y LAB32_SCREENSHOTS (directorio privado existente). No guardar capturas con información real. El entorno editorial no tenía ejecutable Chromium: el script se intentó lanzar, no llegó a renderizar; navegación, layout y Safari pendientes de comprobación visual. 

## 6. Criterios pendientes para producción

No publicar la aplicación en Internet. Además de todas las puertas del módulo 32: validar en navegadores reales, ejecutar controles de accesibilidad y seguridad de frontend, revisión independiente de autorización, gestión de sesiones/CSRF distribuida, límites de concurrencia, validación nativa RLS, IdP/MFA, gestión de claves centralizada, SBOM/CI, observabilidad real, pruebas de carga, backup operativo separado y revisión jurídica. Los archivos estáticos no convierten LAB32 en Firmatraza o Deepquery productivos.

## Ampliación v1.3 · Activos y agentes

La duodécima pantalla permite enrolar activos, emitir o rotar credenciales, deshabilitar, revisar el historial y hallazgos. Sólo gestores, datos sintéticos y transporte HTTPS local. Ver [runbook 11](11-activos-agentes-v1.3.md). La aceptación visual sigue pendiente.

## Ampliación v1.4 · Centro SOC

La decimotercera pantalla incorpora una cola filtrable, indicadores operativos, evidencia de primera/última evaluación, cronología, responsable, reglas declarativas y notificaciones internas. Los gestores ven todo su tenant; los editores sólo casos asignados. El recorrido HTTP/TLS real pasó; smoke_soc.cjs preparado, navegador local no ejecutable. Ver [runbook 12](12-soc-v1.4.md).

## Ampliación v1.5 · Explorador SIEM

La decimocuarta pantalla ofrece estado de cola, procesamiento acotado, búsqueda por fuente/código/activo/ventana y cursor, HMAC de detalle y métricas de latencia. Sólo gestor. El SOC recibe los casos; el editor conserva sólo casos asignados. Smoke HTTPS pasó, smoke_siem.cjs candidato visual sin navegador ejecutable. Ver [runbook 13](13-siem-v1.5.md).

## Ampliación v1.6 · Procedencia en Explorador SIEM

Nuevo filtro de origen declarado (simulación/exportación local), etiqueta junto a evento y fuente, desglose por fuente y modo; detalle conserva timestamps, integridad y límite de atribución. Prueba HTTPS de archivo y filtro aprobada; smoke_logs.cjs preparado y se intentó con Chromium, cuyo lanzador no encuentra el binario subyacente. La aceptación visual no llegó a ejecutarse. Ver [runbook 14](14-siem-v1.6-recoleccion.md).

## LAB32 v1.7 · Estado operativo del SIEM

El panel añade programación autónoma por tenant, colectores, fecha del último lote, cola pendiente/retenida, y tabla de progreso por fuente (antigüedad del informe, estado, leídos, ignorados, inválidos, bytes pendientes y rotaciones). Un origen declarado agotado no acredita cobertura. Un informe no actual, parcial, antiguo o sin observación no permite inferir seguridad. El backend se verificó con HTTPS real, sin pulsar Procesar cola; node --check aprobado, render real y Safari pendientes. [Runbook 15](15-siem-v1.7-operacion.md).
