# Soluciones y rúbrica de evaluación

[Volver](README.md) · [Evaluación](evaluacion.md)

1. **10:** dos claves inequívocamente distintas, aunque recurso e IP coincidan (4); conservar colisión sin fusionar (3); aserción IP mutable (3).
2. **12:** conflicto a corte T0 con E1/E2 (4); conocido si se selecciona explícitamente una fuente sin otras observaciones, no si se descarta arbitrariamente un conflicto (2); vencido a T0+2h, vigente en frontera +1h (3); sin dato desconocido (3).
3. **12:** un wildcard no implica alcance (3); V6ONLY y namespace como factores distintos (3); protocolo independiente, TCP acepta y estado 0A, UDP no acepta y estado 07 (3); evidencia vinculada al inode propio y filtro ss, sin ruta ni autorización (3). Si ss no está disponible declarar no ejecutada esa comprobación.
4. **10:** enabled no equivale active, socket puede activar (4); A válido en t=20, AAAA vencido en t=30 y CNAME vencido en t=60 (4); sin registro no equivale a respuesta negativa DNS (2).
5. **14:** declaración loopback frente a wildcard, puertos distintos (3); modelo SG unión de permisos, ACL primera coincidencia con colección completa (4); una capa faltante no prueba alcance ni rechazo (4); aplicación denegada con L4 permitido (3).
6. **10:** ruta sin autenticación declarada = revisar, no hallazgo de acceso indebido (3); fecha y SAN en metadata no prueban cadena (3); cobertura IAM incompleta, ausencia None, adicionales conocidos solo del conjunto observado (4).
7. **10:** tag mutable, digest explícito no certifica confianza (3); componente C2 sin versión (3); consumidores API y portal de BD, orden de impacto declarado y no verificado en producción (4).
8. **10:** BD no observada no equivale a retiro (4); 1/3 = 33,33% con 1 vencida y 1 desconocida (4); excepción que vence al corte está vencida (2).
9. **12:** 3 recursos, 1 cubierto (3); API discrepante (2), BD sin observación (2), proxy igual (1); alcance desconocido por evidencia de perímetro no vigente (2); responsable, evidencia y revisión siguiente, sin inferir exposición real (2).

No se penaliza una limitación de plataforma comunicada correctamente si se entrega la interpretación del modelo. No otorgar puntos por afirmar auditoría, cumplimiento o alcance real a partir de fixtures.
