# 13. Comprobación efectiva de un servicio HTTP propio

## Objetivos

Diseñar una prueba de un contrato HTTP con destino y casos fijos, contrastar una versión antes/después, separar estado HTTP, comportamiento y política. Prerrequisito: 06, 08, 11 y 12 del curso.

## 1. Qué mide una prueba HTTP

Una respuesta se compone de status, headers y cuerpo. Sus campos tienen semánticas distintas. Un 200 indica éxito según la operación HTTP, pero no valida automáticamente el contenido, identidad o autorización. Un 403 indica que no se concede esa solicitud; no demuestra ausencia de cambios en otro estado interno. Un 5xx puede reflejar infraestructura y producir resultado indeterminado. Una cabecera Cache-Control indica una política que los componentes conformes deben interpretar en su contexto; no borra copias previas ni garantiza que todos los clientes o proxies implementen correctamente esa política.

El contrato de aula: un servicio HTTP que entrega únicamente un pequeño JSON sintético con identificador de fixture y booleano permitido. Respuesta de estado y cabecera no-store de acuerdo con política interna de ejemplo. Una petición de salud siempre 200; una operación de lectura ficticia de estado admite rol lector, deniega observador. No hay documentos, usuarios, secretos ni persistencia. No es un diseño de autenticación: el header X-Rol-Aula solo selecciona un rol de prueba, nunca debe usarse como fuente de identidad en producción. En un sistema real, una identidad viene de un mecanismo autenticado y roles se revocan y validan en backend.

## 2. Arquitectura de ensayo

```mermaid
flowchart LR
 T[Harness Python en VM aislada] -->|3 GET fijos| S[HTTPServer 127.0.0.1:puerto efímero]
 S -->|estado, JSON mínimo y política| T
 T --> O[Oráculo y resultado]
```

El programa [http_local.py](codigo/http_local.py) crea HTTPServer con dirección literal loopback y puerto 0 (asignación por SO), sin depender de un puerto abierto previamente. No recibe hostname, URL, puerto, rutas ni headers por CLI; conoce la instancia que acaba de crear. No sigue redirecciones ni usa proxy, DNS o TLS. Tres solicitudes secuenciales y timeouts acotados. Cierra las conexiones y espera el hilo; el servidor desaparece al salir del contexto. Ejecutar exclusivamente en VM aislada que no tenga otros procesos de prueba concurrentes; loopback evita tráfico fuera, no autentica otros procesos del mismo host. No presuponer protección si otro usuario local puede interferir.

Se fijan tres casos de aula:

| ID | Ruta propia | Rol ficticio | Estado esperado | Cabecera requerida |
|---|---|---|---:|---|
| T1 | /health | observador | 200 | Cache-Control: no-store |
| T2 | /estado | lector | 200 | Cache-Control: no-store |
| T3 | /estado | observador | 403 | Cache-Control: no-store |

El código inicial omite deliberadamente la cabecera solo en /estado con contenido ficticio. No implementa una autorización defectuosa ni expone datos. La versión corregida añade no-store a las respuestas. El oráculo comprueba JSON con ID LAB-13, estado y booleano semántico, cabecera exacta de este perfil. Un JSON extraño o error de transporte es indeterminado. La comparación de cabecera es deliberadamente estricta; políticas reales deben interpretar sintaxis según RFC 9111 y no confundir orden, case o múltiples directivas semánticamente equivalentes.

## 3. Lectura de evidencia

Salida comprobada:

```text
antes  [('T1','pasa',200), ('T2','falla',200), ('T3','falla',403)]
después [('T1','pasa',200), ('T2','pasa',200), ('T3','pasa',403)]
```

El hallazgo hipotético «ausencia de no-store de B1 en respuestas reservadas del perfil» tiene dos observaciones; no se debe reportar dos debilidades si comparten la misma causa comprobada (política no aplicada a esa rama). La respuesta de denegación sigue siendo 403 en ambas versiones: una cabecera ausente no prueba vulneración del aislamiento. El fixture de B2 agrega la cabecera y mantiene funcionalidad; se retestea también T1. Un cliente no debe asumir que el valor de no-store hace imposible toda retención, ni inferir cifrado o confidencialidad de transporte. El HTTP no usa TLS porque se limita al propio proceso y datos sintéticos.

## 4. Diagnóstico por etapas

- No se creó servidor: preflight faltante; no usar otro servidor como sustituto.
- Timeout/HTTPException: indeterminado; revisar recursos de VM y restaurar fixture.
- Fixture distinto o no parseable: indeterminado; no intentar identificar servicios externos.
- Status esperado pero semántica distinta: desviación del contrato con evidencia; revisar handler.
- Política ausente: confirmar especificación y build, observar cabecera sin datos reales.
- B2 cumple pero T1 dejó de funcionar: regresión, no cerrar hallazgo.
- El harness no termina: excepción de recuperación; no continuar ni abrir otro destino.

Mantener salida pequeña, no registrar headers completos, cuerpos o cookies. Si alguna prueba fuera de scope requiere HTTP real externo, no se ejecuta en esta unidad. No convertir el ejemplo en un cliente genérico o control de carga. El objetivo es la lógica de prueba y retest.

## 5. Relación con evaluación web

OWASP WSTG y ASVS permiten seleccionar requisitos y métodos; no obligan a tratar cada ausencia de header como hallazgo de igual gravedad. Una cabecera de caché se evalúa según tipo de contenido, proxies, política, rutas, autorización y contexto. Revisión de transporte TLS pertenece al módulo 11; más adelante se verá seguridad web. La prueba actual no evalúa certificados, privacidad de navegadores, cachés efectivas, sesiones reales ni ataques de red.

**Práctica:** [Laboratorio K](laboratorios/K-http.md). Ejecuta las dos versiones sin abrir el puerto a terceros. Interpreta la diferencia como falla de política de aula y retest exitoso limitado, no como exploit o certificación. **Fuentes:** R194, R195, R200. [Siguiente](14-sqlite.md).
