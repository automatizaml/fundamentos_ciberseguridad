# 18. Caso integrador: evaluación de un portal documental y retest

## Objetivos

Aplicar autorización, matrices, configuración, evidencia, priorización, flujo y exportación en una ejecución completa. Diseñar un retest independiente y reconocer límites. Este caso es un precursor metodológico a los módulos 14–16 y al proyecto 32, no una evaluación de Firmatraza u otro servicio real.

## 1. Contexto de negocio ficticio

PortalLab presta un servicio documental hipotético para dos empresas de aula. Se desea evaluar específicamente si su perfil de configuración exige deshabilitar caché para datos reservados y mantiene registro. No hay correos, personas, archivos laborales reales, bases externas ni conexión pública. Ambiente fixture Python B1 y B2, que representan valores declarados/observados sintéticos. Se elige una evaluación de caja blanca y revisión de casos; se complementa conceptualmente con los experimentos HTTP y SQLite del módulo, sin afirmar que se integran en una API real.

| Caso | Control | Esperado | B1 | B2 |
|---|---|---|---|---|
| T1 | C-CACHE-01 | cache_reservada=False | True | False |
| T2 | C-LOG-01 | registro=True | True | True |

Los IDs pertenecen exclusivamente a este ejercicio. En otros laboratorios T1/T2 representan casos distintos: en un sistema real se usa un ID global o compuesto evaluación+caso+revisión para impedir colisión. El integrador no requiere persistencia ni red. La decisión es un examen de valores observados del fixture; para concluir sobre un SaaS, se requerirían configuración efectiva y comportamiento en todos los caminos pertinentes.

## 2. Plan y preflight

El [integrador.py](codigo/integrador.py) crea un objeto de alcance simbólico y consulta permiso de examen para A1 portal-lab con actor evaluador-a en el instante UTC de aula. Si la operación no está autorizada, lanza excepción antes de procesar. La matriz de pruebas contiene dos reglas; aplica el comparador tipado. Un preflight real también necesita comprobar entorno, firma/revisión, identidad, salud, dependencias y presupuesto. Aquí se modela un subconjunto.

B1: T1 falla, T2 pasa. La cobertura concluyente es 2/2=100%, tasa de aprobación 1/2=50%. B2: ambos pasan; cobertura 100%, aprobación 100%. El universo es dos casos, no toda aplicación. La corrección de configuración es conceptual, B2 un nuevo diccionario sintético, no modificación de archivo ni infraestructura.

## 3. Evidencia y hallazgo canónico

Para cada build y caso se produce un objeto de evidencia mínimo con ID (E-B1-T1, E-B1-T2, E-B2-T1, E-B2-T2). Se serializa por esquema cerrado, manifiesto calculado y verificación de conjunto exacto. No guardar textos ni credenciales. En memoria verificamos consistencia; el hecho de que esperado se derive en el mismo proceso no lo hace independiente. Para cadena de custodia real se requiere almacén protegido, acceso, firma, seguridad de origen y revisión.

H1 se confirma con referencia E-B1-T1. La prioridad P1 se obtiene por política local de aula para impacto 3 interno y sin control verificado. Se exporta hallazgo histórico B1 a JSON y CSV. El responsable ficticio dev-a declara B2; evaluador eval-b observa T1 y control base T2. Si ambos pasan, cierre para B2. El reporte exportado conserva desviación anterior; el estado final se comunica por separado en resumen. No sobrescribe B1 con B2.

```mermaid
flowchart LR
 A[Alcance v1] --> B[Examen B1]
 B --> M[4 evidencias B1/B2]
 B --> H[H1 confirmado]
 H --> D[Corrección declarada B2]
 D --> C[Examen B2]
 C --> M
 C --> R[Retest y control base]
 R --> S[Estado cerrado para B2]
 M --> I[Informe histórico]
```

El diagrama simplifica el orden: objetos se generan después de ambas observaciones y el manifiesto se verifica antes de cierre en el programa. Los tests comprueban tasa, estado final, número de objetos y salida determinista.

## 4. Retest profesional

Un retest requiere identificar exactamente defecto, criterio, ambiente, nueva versión y autorización. Replicar caso con condiciones comparables; si cambia fixture o especificación, documentar diferencias y revisar si concluye sobre causa anterior. Verificar efecto y caso positivo para detectar regresión. No cerrar solo por declaración de desarrollo. Un retest que no puede reproducirse por evidencia insuficiente es inconcluso; investigar si el entorno no representa la condición original. Una falla repetida reabre hallazgo, mientras que riesgo mitigado requiere registro separado.

Matriz conceptual de retest:

| Caso | B1 | B2 | Acción |
|---|---|---|---|
| condición original falla | falla | pasa | revisar criterios restantes |
| base legítima | pasa | pasa | no regresión observada |
| vecino no evaluado | pendiente | pendiente | no inferir |
| condición original indeterminada | falla | indeterminado | no cerrar |
| base legítima falla | pasa | falla | reabrir |

No se debe ejecutar una prueba nueva fuera del alcance para buscar un motivo de cierre. El hallazgo cerrado no prueba que la condición no reemerja por otra ruta o versión. Mantener prueba de regresión, revisión por despliegue y dueño del control.

## 5. Aplicación a infraestructura SaaS propia (diseño, no intervención)

En una arquitectura ficticia basada en Linux, reverse proxy, aplicación Python/Next.js, PostgreSQL y colas, un equipo de evaluación puede planificar controles observables: aislamiento de tenant a nivel de recurso, privacidad de caché, TLS entre componentes, gestión de secretos, rol de servicio, eventos, recuperación y evidencia de firma. Cada control debe ligarse a versión, componente, clasificación, actor, flujo y caso. Depende de autorización propia y contratos; no se conectará a producción ni a proveedores. Postgres/RLS, Docker, Nginx y servicios de IA no se desplegaron en este módulo. Los módulos 17–24 ampliarán esos mecanismos.

## 6. Entregable

Ejecutar [Laboratorio Q](laboratorios/Q-integrador.md), conservar salida mínima, redactar un informe con criterios, alcance, casos, resultado y evidencia, indicar qué no fue probado y proponer seguimiento. El objetivo pedagógico es demostrar un proceso completo sin depender de una herramienta de intrusión. La [evaluación](evaluacion.md) verifica proceso, diseño, estadística y evidencia.

**Referencias:** R192–R204. [Índice del módulo](README.md).
