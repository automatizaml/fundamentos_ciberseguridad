# 20.14 — Canje único, redirect exacto, mix-up y PAR

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L14-codigo_oauth.md) · [Código](codigo/codigo_oauth.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### El código representa concesión pendiente

Code es opaco, breve y específico; no es access token. Token endpoint verifica código, cliente, redirect cuando corresponda, PKCE y autenticación de cliente confidencial. Scopes/sujeto vienen de concesión original, no del cuerpo de canje. Estados EMITIDO → CANJEADO o EXPIRADO. Error no emite autoridad ni consume otro código. En AS real, CAS/lock transaccional garantiza un ganador de canjes simultáneos; detección de reuso se maneja conforme BCP y estado de concesión.

Multi-issuer: un code de un AS no se canjea en otro. Configura issuer/endpoints/client_id por tenant, vincula transacción al issuer. RFC 9207 iss en respuesta de autorización ofrece identificación de emisor cuando el perfil lo admite; redirects distintos por AS pueden ser otra medida conforme modelo. No elegir destino mediante parámetro libre de usuario; no exponer credenciales a un destino imprevisto. PAR RFC 9126 lleva parámetros a canal directo AS y devuelve request_uri acotada; no sustituye PKCE o correlación. JAR/PAR y perfiles de alta garantía requieren selección conforme riesgo; no se implementan aquí.

### Ejemplo

Código t=0 exp=60, cliente portal y redirect esperado. Otro cliente false, estado aún EMITIDO; correcto con verifier true y CANJEADO; segundo canje false. En instante 60 expira. Código_oauth.py usa digest del raw efímero y comprobación secuencial, no devuelve token ni se expone como endpoint. No prueba carreras, confidencialidad, IdP o conexión. En staging autorizado prueba canje repetido, callback sin correlación, falta PKCE, issuer/callback equivocado, expiración, respuesta sin audiencia esperada. Conservar correlación, client_id registrado, etapa y error tipado; nunca code/verifier.

**Pregunta:** code replay y refresh replay comparten idea de consumo, pero estados distintos. Una política de revocación se aplica a concesión/familia conforme protocolo, no indiscriminadamente a todas las cuentas.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L14-codigo_oauth.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R399, R402, R403 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
