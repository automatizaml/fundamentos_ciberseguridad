# Guía aplicada · Nómina, ERP y BI

## Separación de responsabilidades
El operador de remuneraciones necesita cálculo, no necesariamente diagnóstico médico. Control de gestión necesita agregados y desvíos por grupo, no todo identificador. Soporte administra disponibilidad y esquema, no contenido por defecto. Gerencia recibe salidas acordadas. El alta/baja de usuarios, elevación temporal, exportación y revisión trimestral son procesos distintos.

## Datos y derivados
| Familia | Riesgo | Control a probar |
|---|---|---|
| maestro de personas | identificación | roles, enmascaramiento de interfaces |
| remuneración | exposición económica | alcance empresa, exportación controlada |
| licencia/beneficios | salud y terceros | mínima información necesaria, segregación |
| datos de dependientes | menores/terceros | finalidad, representación y acceso |
| registros históricos | reaparición/borrado incorrecto | matriz jurídica de retención y restore |
| BI | inferencia y drill-through | agregación, exclusión de grupos pequeños, RLS y exportación |

Separar fecha efectiva de negocio y tiempo de corrección. No sobrescribir documento firmado ni borrar un asiento exigible por sola solicitud; analizar y documentar alcance y obligaciones. Una parada de ERP puede afectar pago oportuno, continuidad y derechos: probar RPO/RTO y consistencia de cálculo/periodo. El backup con datos ficticios se recupera en sandbox; nunca descargar nómina real a laptop para ejercicio.

## People Analytics
Construir tabla de hechos con identificadores controlados, dimensiones mínimas y finalidades explícitas. Antes de publicar, revisar cardinalidad y combinaciones únicas; comparar dos periodos para analizar revelación por diferencia. Suprimir grupos insuficientes no garantiza anonimato. Modelos de riesgo de rotación requieren validación y supervisión; no entregar recomendación de despido automática. Revisar art. 154 bis CT, régimen actual de datos y reforma prevista en fecha.
