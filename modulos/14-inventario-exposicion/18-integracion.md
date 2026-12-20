# 18. Caso integrador: inventario defensivo de un SaaS en VPS

## Objetivos

Combinar identidades, fuentes, endpoints, perfiles esperados y snapshots; generar diagnóstico de cambios sin sondear red; redactar informe limitado y plan de retest. Caso ficticio inspirado en infraestructura típica Linux/VPS, reverse proxy, API, Postgres, cache y RAG, no en servicios reales.

## 1. Arquitectura de referencia conceptual

```mermaid
flowchart LR
 C[Clientes de aula] --> P[Proxy, VM1]
 P --> A[API, namespace APP]
 A --> D[BD, VM2 zona datos]
 A --> Q[Cache y cola, concepto]
 A --> O[Almacenamiento / RAG, concepto]
 G[Operación autorizada] --> P
 A --> L[Auditoría]
```

El diagrama describe relaciones de negocio, no despliegue. Fixture no contiene red, IP, tokens ni servicios externos. VM3 es activo en universo sin cobertura. Las zonas se declaran conceptualmente: clientes autorizados acceden al proxy, aplicación al servicio de datos, administración por acceso de gestión. Definir contrato por entorno, no copiar una regla de producción. Para Firmatraza/Deepquery, la arquitectura propia requeriría revisar contratos, tenant, RLS, dependencias y datos; aquí no se evalúan esos sistemas.

## 2. Datos del ejercicio

[fixtures/portal.json](fixtures/portal.json) contiene únicamente evaluación LAB14-001, universo VM1–VM3, snapshots S1/S2 y baseline esperado. S1 cubre VM1/VM2 para perfil; VM1 proxy perímetro aprobado, API interna; VM2 BD interna. S2 cubre VM1, proxy igual, API cambió a publicación no aprobada. VM2 sin observación y VM3 nunca cubierta. No son resultados de una consulta real; son entradas de diseño para demostrar lógica. Los IDs de servicio son simbólicos y no representan puertos, procesos ni recursos alcanzables.

| Asset y namespace | Servicio | S1 | S2 | Lectura |
|---|---|---|---|---|
| VM1 HOST | proxy | perímetro aprobado | igual | sin cambio observado |
| VM1 APP | api | interna | publicación no aprobada | cambio y discrepancia |
| VM2 DB | bd | interna | falta | actual desconocido |
| VM3 | — | no cubierto | no cubierto | no inferir |

[integrador.py](codigo/integrador.py) lee únicamente fixture fijo relativo a su ubicación, valida ID, construye snapshots, compara y obtiene discrepancias vs esperados; además simula modelo de capas con evidencia perimetral vencida. Devuelve alcance_modelado desconocido aunque perfil de API no aprobado: un perfil discrepante no prueba puerto realmente expuesto. El modelo de capas es demostración separada vinculada a hipótesis de caso, no evidencia real de infraestructura. Baseline esperado es especificación, no verdad de runtime. No ejecuta programas de red/HTTP o DB. No recibe destino o archivo del usuario.

## 3. Resultado registrado

- Alcance L4 modelado desconocido (perímetro no vigente).
- Deriva: cambió VM1 / APP / api; igual VM1 / HOST / proxy; VM2 / DB / bd actual desconocido; ningún retiro observado.
- Discrepancia con baseline: API de VM1; falta observación de BD.
- Cobertura S2 1 de 3 activos, 33,33% para ese perfil; no 100% ni 0% de seguridad.
- Salida JSON determinista; comparaciones de clave compuesta y estado. No se exporta información real.

## 4. Hallazgo y acción

Puedes redactar una **observación confirmada del fixture**: la cadena de perfil de API en S2 difiere del baseline. Impacto potencial: contradicción de intención de exposición; evidencia adicional necesaria para concluir red efectiva. Responsable de API, revisar cambio autorizado, configuración efectiva de publicación, namespace, política por familia y perímetro; completar evidencia dentro RoE. No hacer prueba de otro destino, ni eliminar servicio. Para BD y VM3, estado desconocido obliga a completar inventario, no afirmar retirada. Plan de retest: nueva revisión/version autorizada, repetir examen de configuración y comprobar contrato de cliente permitido, denegación de zona no aprobada y mantenimiento de funcionalidad, con casos controlados propios conforme módulo 13. No se realizan pruebas de red de este ejemplo.

Un informe ejecutivo útil: «El universo de aula tiene tres objetos; S2 cubre uno. Se detectó cambio no alineado con baseline en API. No se puede determinar acceso efectivo debido a evidencia perimetral faltante. VM2/VM3 requieren completar observación, sin inferir ausencia. Se asigna revisión al dueño y retest de nueva versión». No afirmar que hubo incidente o vulnerabilidad confirmada. Si se trata de infraestructura real, seguir proceso de autorización y normativa; no publicar inventario.

## 5. Plan transferible

- Crear CMDB y contratos de exposición por zona, versionados.
- Integrar inventario administrativo, manifiestos, metadatos de runtime y observaciones propias autorizadas; normalizar claves.
- Registrar certificados, paquetes/digest, owners y dependencias.
- Controlar deriva y excepciones; indicadores de cobertura y frescura.
- Revisión y retest antes de cerrar. Usar plantillas del módulo y módulo 13.
- Preparar módulo 15 con identificación exacta de componente/build, fuentes y contexto; no inferir CVE por parecido de nombre.

**Práctica:** [Laboratorio Q](laboratorios/Q-integrador.md). Ejecuta reporte y completa evaluación; distingue discrepancia documental de exposición real y evidencia faltante. [Índice](README.md).
