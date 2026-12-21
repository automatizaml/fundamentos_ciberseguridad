# 15.20 — Caso integrador: cartera de vulnerabilidades de un SaaS ficticio

[Volver al módulo](README.md) · [Laboratorio Q](laboratorios/Q-integrador.md)

**Objetivos.** Integrar inventario, severidad, señales, aplicabilidad, impacto y política de corrección; producir un informe honesto y útil.

El portal de aula ofrece gestión documental, acceso multitenant y persistencia. Sus activos preidentificados se llaman VM1–VM4, builds B1–B4. Usa solo el JSON sintético provisto. Ningún dato refleja el estado de Firmatraza, Deepquery u otra infraestructura. La idea es trasladar un método, no hacer una auditoría de esos servicios.

## Expediente de cada caso

| ID ficticio | Artefacto | Estado de aula | Base 3.1 | Señal KEV | EPSS sim | Decisión |
|---|---|---|---:|---|---:|---|
| LAB-0001 | VM1/B1 | Afectado | 6.1 | Sí | .08 | P1 |
| LAB-0002 | VM2/B2 | Afectado | 9.8 | No | .02 | P1 |
| LAB-0003 | VM3/B3 | Indeterminado | — | — | — | VALIDAR |
| LAB-0004 | VM4/B4 | Afectado | 1.6 | No | .01 | P3 |

No existe CVE real tras los IDs. El JSON incluye vectores CVSS 3.1 de aula; las señales ya se presentan como clasificadas al corte de ejemplo. Las evidencias E1–E4 son referencias ficticias, no documentos auténticos ni mediciones. El script integrador no importa catálogos de red ni explota condiciones. No puntúa CVSS 4.0 porque su implementación es de clasificación, no scoring. Usa identidad compuesta para no aceptar filas duplicadas. La severidad produce columna independiente de decisión, y None se serializa como null. El resultado P1 puede incluir gravedad media y crítica por reglas de política explícitas.

```mermaid
flowchart TD
 A[Inventario y revisión] --> B[Conciliar build y aviso]
 B --> C[Aplicabilidad y controles]
 D[CVSS vector] --> E[Severidad]
 F[EPSS y KEV con corte] --> G[Señales]
 C --> H[Política de atención]
 E --> I[Informe con columnas separadas]
 G --> H
 H --> I
 I --> J[Decisión humana y cambio autorizado]
 J --> K[Retest y actualización del expediente]
```

## Entregable técnico

1. Tabla de activos y build con origen/fecha, incluso si falta dato.
2. Registro de los cuatro avisos de aula y rutas de decisión. No llamar "verificado" a una afirmación de fuente ficticia; usar `modelo`.
3. Vector, versión, puntuación y grupo cualitativo de gravedad (no inventar score del caso 3).
4. Contexto de exposición del módulo 14: permitido/denegado/desconocido por perfil.
5. Estado de afectación y justificación, señales globales de aula, prioridad, propietario y acción.
6. Evidencia requerida para reconsiderar: cambio de build, nueva referencia de proveedor, configuración, señales nuevas y revisión de control.
7. Plan de retest y criterios de continuidad; no ejecutar cambios de plataforma.

## Lectura ejecutiva

El resultado indica dos casos P1 que requieren abordar condiciones distintas: señal global positiva y gravedad/impacto/alcance del contexto, en ambos casos bajo supuesto de afectación. Hay una incertidumbre explícita de aplicabilidad, que exige validar sin esperar a recibir puntuación; y un caso P3 sujeto a seguimiento. No significa que el 50% de la infraestructura esté comprometida. Es una distribución de agenda de cuatro expedientes. Una métrica debe identificar si está contando avisos, activos, componentes o casos.

### Preguntas de revisión

- ¿Qué pasa si la exportación KEV del primer caso deja de estar vigente? Debe reanalizarse según fuente y política; el integrador recibe estados preprocesados, no actualiza señal.
- ¿Cambiar el EPSS de LAB-0003 permite cerrar la incertidumbre? No: la aplicabilidad faltante es otra variable.
- ¿Una denegación de red en LAB-0004 garantiza que nunca sea susceptible? No: solo representa un perfil de aula y fecha de evidencia; otras condiciones o cambios requieren revisión.
- ¿Cuál sería el criterio de cierre? Evidencias de cambio autorizado, build nuevo, estado corregido, runtime y regresión comparable, y aprobación responsable.

Ejecuta `python3 -B codigo/integrador.py` y compara con el fixture. Para realizar un experimento, usa copias de estructuras Python del programa N, manteniendo los archivos de referencia intactos. El proyecto integrador no escanea ni calcula riesgo monetario. Referencias R226–R252.
