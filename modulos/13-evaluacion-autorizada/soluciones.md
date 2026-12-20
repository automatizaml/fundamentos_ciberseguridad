# Soluciones razonadas y rúbrica

[Evaluación](evaluacion.md). Las soluciones muestran criterios, no autorizan ninguna acción real. Aceptar enfoques equivalentes debidamente justificados.

## A — 14 puntos

4: autoridad del titular, alcance y participantes, exclusiones explícitas, tratamiento de datos y tercero fuera. 4: ventana [inicio,fin) y método exacto, denegación predeterminada, presupuesto, parada y recuperación. 3: cuatro negativas (actor incorrecto, exclusión que prevalece, fuera de ventana, no aprobado). 3: propuesta liga revisión anterior, dos aprobaciones simuladas, rechazo de versión antigua. No confundir credencial, acceso o URL pública con autorización. Las reglas legales requieren revisión contextual.

## B — 12 puntos

4 por mapa lógico con fronteras y datos, dependencias no evaluadas; 5 por ocho pruebas con criterio y oráculo, controles positivos/negativos, estado y evidencia; 3 por diferenciación de examen, entrevista y prueba. Una configuración declarada no es efectiva. En un control de aislamiento, no comprobar solo salida HTTP. ID compuesto por evaluación/caso/build y revisión evita mezcla.

## C — 14 puntos

5 por P(X=0|D)=comb(N-D,n)/comb(N,n), mínimo n=45 para N100,D5,alfa=.05, P≈0.046206 y n44 excede umbral. 2 por D1 requiere 95 (P de omisión = (100-n)/100). 3 por advertir supuestos de muestreo uniforme sin reemplazo y prueba perfecta, desconocimiento de defecto; Wilson bilateral para 0/30 límite superior ~0.1135 bajo Bernoulli, no aplicable automáticamente a selección deliberada. 4 por población A=28, concluyentes18, C=64,29%, aprobación14/18=77,78%, I/B/Q=10; 2 NA no son fallas ni pases. No combinar porcentajes en un índice de seguridad.

## D — 12 puntos

5 por tabla con fixture/transporte/evidencia, 403 sin efecto pasa, 403 con efecto falla, 200 en negativo falla por contrato, 503 y falta de evidencia indeterminan; estado bloqueado antes de acción. 4 por distinguir reservas activas y cuota consumida, lock, tiempo monotónico de duración y UTC para vigencia, parada enclavada por latencia. 3 por preflight y recuperación del único servicio efímero propio; no continuar ante destino ajeno ni reabrir automáticamente.

## E — 14 puntos

5 por esquema cerrado y SHA-256 de bytes exactos, conjunto exacto y tres rechazos, limitación integridad vs autenticidad. 5 por precisión 9/108=8,33%, sensibilidad9/10=90%, especificidad891/990=90%, prevalencia1%; siempre negativo tendría 99% exactitud pero sensibilidad 0. 4 por agrupar identidad (activo, componente, control, build) conservando evidencias, no declarar todos como confirmados ni descartar candidatos por falta de versión.

## F — 14 puntos

7 por HTTP B1 T1 pasa; T2 y T3 fallan por cabecera ausente con 200/403 correctos. B2 tres pasan. No prueba retención real, no usa TLS, roles de aula no autentican, solo política del fixture; revisar regresión T1. 7 por SQLite: clave compuesta A/D1 vs B/D1; modificación propia rowcount=1 y B intacto; A/D2 no existe en A pero sí B, rowcount=0, snapshot intacto; estado 403 es semántica modelada, no HTTP. Parámetros previenen concatenación, no conceden por sí solos autorización. Sin RLS real ni concurrencia externa.

## G — 10 puntos

4 por separar CVSS severidad, EPSS actividad observada en 30 días para CVE, KEV confirmación de explotación conocida y contexto local; no hay CVE en el fixture. 3 por regla reproducible P1/P0 o validar urgente según condición, vigencia y evidencia. 3 por hallazgo: criterio, condición, pruebas, impacto limitado, causa y tratamiento medible con dueño. No declarar inseguridad universal por cabecera faltante.

## H — 10 puntos

4 por integrador B1 concluyentes2/2 aprobación1/2, B2 2/2 aprobación2/2, cuatro objetos, H1 cerrado en B2; JSON y CSV mismos registros; el registro B1 permanece. 3 por controlar independencia, build, evidencia, mismo control y casos base/negativo; inconcluso no cierra y regresión reabre. 3 por informe con alcance, criterios/versiones, población, limitaciones y estado. Si fecha de corte anterior a cierre, ticket aún abierto; cumplimiento de cerrados no incluye abiertos.

**Cierre:** conservar expediente sintético reproducible. Si hay error crítico de autorización o inferencia, corregir antes de considerar aprobado.
