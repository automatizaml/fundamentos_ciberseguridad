# 19.06 — Content Security Policy: directivas, nonce, hashes y rollout

[Índice](README.md) · [Laboratorio 06](laboratorios/L06-csp.md) · [Código](codigo/csp.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

CSP permite al servidor describir restricciones de carga y ejecución en el navegador. Es defensa en profundidad: si existe una entrada mal renderizada, una política efectiva puede limitar ciertas consecuencias, pero no convierte markup inseguro en datos. El documento puede seguir alterando interfaz, formularios, recursos permitidos o semántica de negocio. No sustituir codificación contextual, validación y autorización.

default-src define fallback para varias directivas de fetch, no para todas; base-uri restringe base del documento, frame-ancestors controla quién puede embeberlo y form-action limita destinos de formularios. script-src controla fuentes de scripts; object-src puede denegar plugins/objetos; connect-src limita destinos de ciertas APIs de red; style-src/img-src regulan sus categorías. Diferenciar frame-src (qué marcos carga una página) de frame-ancestors (quién puede enmarcarla). Una política que sólo dice default-src no cubre automáticamente todas las superficies. Las directivas deben corresponder a funcionalidad necesaria y análisis de riesgos.

Una política de scripts puede usar hashes de contenido o nonce impredecible por respuesta. El nonce se genera criptográficamente, se incluye en la política y en etiquetas de script específicamente aprobadas en ese documento. No hacer un nonce global permanente ni atribuirlo a script provisto por usuario. Su reutilización entre respuestas debilita el modelo; caché de HTML debe coordinar cabecera/cuerpo inseparables y política de frescura. Los hashes corresponden exactamente al contenido autorizado; cambian cuando cambia el script. strict-dynamic permite extender confianza desde scripts autorizados conforme a soporte, requiere entender efectos y compatibilidad. Evitar default permisivo, comodines generales, scripts inline no justificados y excepciones que anulan intención. Separar CSP de recursos de CSP para visores de archivos.

En auditoría, empezar con inventario de fuentes legítimas y directivas deseadas. Report-Only puede ayudar a observar violaciones antes de enforcement, pero un reporte no bloquea tráfico; los reportes pueden contener URLs u otros detalles sensibles y son entrada no confiable. Limitar y proteger endpoint de reportes. No confundir directivas entregadas vía cabecera y meta: algunas como frame-ancestors requieren cabecera, y política de reporte no se establece con meta de la misma forma. Si se envían múltiples políticas, restricciones pueden combinarse; inspeccionar respuesta efectiva del borde, no sólo config del backend. Pruebas en navegador de versión declarada: recursos necesarios cargan, recursos no permitidos no cargan, ausencia de violaciones inesperadas, render correcto y políticas de report-only vs enforcement.

csp.py construye una política estática de aula sin scripts, y variante con nonce de 24 bytes aleatorios codificados. Verifica longitud, vínculo y no repetición sin imprimir el nonce. No se sirve cabecera de nonce junto a una etiqueta real; el ejercicio comprueba construcción. La API ASGI entrega política estática y comprueba cabeceras, no enforcement navegador. Para Next.js, revisar requerimientos de nonce, rendering dinámico, caching y scripts del framework con documentación de la versión que despliegues; no copiar una CSP estricta sin comprobar funcionalidad. Los ensayos navegador quedan pendientes.

## Referencias

R329, R335, R336; consultar [fuentes primarias](../../docs/referencias.md).
