# Verificaciones pendientes fuera del laboratorio

No ejecutadas. Realizarlas únicamente en ambiente aislado propio, autorizado, con tenants, personas, archivos y destinos de email ficticios. No se interactuó con ANCI, DT ni proveedores. No se afirma cumplimiento, certificación o validez probatoria.

| ID | Prueba | Oráculo / evidencia | Estado |
|---|---|---|---|
| S01 | inventario de tratamiento real revisado | datos, roles, finalidad y versión | NO_EJECUTADO |
| S02 | base de licitud por actividad | opinión documentada por fecha | NO_EJECUTADO |
| S03 | clasificación de datos sensibles | categorías y alternativas | NO_EJECUTADO |
| S04 | consentimiento previo y revocación | registro por propósito/versión | NO_EJECUTADO |
| S05 | canal de derechos | identidad, reloj, resolución | NO_EJECUTADO |
| S06 | identidad representante | prueba de caso positivo y negativo | NO_EJECUTADO |
| S07 | exportación del titular | sin datos de otros tenants | NO_EJECUTADO |
| S08 | actualización/versión | derivados y evidencia histórica | NO_EJECUTADO |
| S09 | plazos retención por categoría | tabla jurídica, hold | NO_EJECUTADO |
| S10 | restore y supresión | documento + índice + caché | NO_EJECUTADO |
| S11 | PostgreSQL RLS | rol app, owner, FORCE, pool | NO_EJECUTADO |
| S12 | cache y autorización | no compartir entre tenants | NO_EJECUTADO |
| S13 | cifrado y KMS | recuperación tras rotación | NO_EJECUTADO |
| S14 | observabilidad | no tokens/cuerpos en logs | NO_EJECUTADO |
| S15 | analítica | riesgo de reidentificación | NO_EJECUTADO |
| S16 | DPIA | revisión independiente | NO_EJECUTADO |
| S17 | contrato encargado | cláusulas realmente ejecutadas | NO_EJECUTADO |
| S18 | subencargados | destinos y retención | NO_EJECUTADO |
| S19 | transferencia | mecanismo y jurisdicción revisados | NO_EJECUTADO |
| S20 | ANCI alcance | calificación/actividad documentada | NO_EJECUTADO |
| S21 | incidentes significativos | criterios legales y ensayo | NO_EJECUTADO |
| S22 | escalamiento ANCI | contacto y reloj, simulación | NO_EJECUTADO |
| S23 | brecha de privacidad | riesgo y comunicación según fecha | NO_EJECUTADO |
| S24 | cliente/proveedor | procedimiento y tiempos contractuales | NO_EJECUTADO |
| S25 | evidencia | ancla, custodia, fuente | NO_EJECUTADO |
| S26 | FES | acto/versión/identidad y evidencia | NO_EJECUTADO |
| S27 | móvil | reanudación segura, doble apertura | NO_EJECUTADO |
| S28 | enlace/OTP | caducidad, consumo atómico, reintentos | NO_EJECUTADO |
| S29 | lote | CAS, cambios, representación | NO_EJECUTADO |
| S30 | DT autorización previa | anterior al flujo, papel | NO_EJECUTADO |
| S31 | DT remisión final | destino personal ficticio, fallo | NO_EJECUTADO |
| S32 | DT fiscalizador | acceso directo, cobertura, tenant | NO_EJECUTADO |
| S33 | DT impresión/ratificación | procedimiento y manual | NO_EJECUTADO |
| S34 | DT dossier y centralización | revisión jurídica, autoridad según caso | NO_EJECUTADO |
| S35 | marketing | lista de supresión en todos los canales | NO_EJECUTADO |
| S36 | RAG | filtrado anterior al modelo y herramientas | NO_EJECUTADO |
| S37 | RAG revocación | eliminar derivados/autorización cache | NO_EJECUTADO |
| S38 | revisión dirección | riesgos, plan, fuentes actualizadas | NO_EJECUTADO |

Gate: 34 prácticas locales verificadas, 38 criterios de staging no ejecutados. No aprobar un despliegue mediante este cuadro. Una prueba técnica no valida los criterios jurídicos ni la aplicabilidad por sí sola.
