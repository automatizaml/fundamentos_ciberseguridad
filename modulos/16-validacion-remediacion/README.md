# Módulo 16 — Validación controlada de vulnerabilidades y remediación

[Volver al curso](../../README.md) · [Módulo 15](../15-vulnerabilidades/README.md)

**Propósito:** convertir hallazgos en propiedades verificables, diseñar oráculos independientes y probar que una corrección preserva confidencialidad, integridad, disponibilidad y auditoría en un ámbito acotado. Cierra la parte IV del curso y prepara los controles específicos de aplicaciones de los módulos 17–20.

**Competencias:** delimitar un ensayo por contexto y revisión; definir resultados y efectos observables; distinguir cobertura y tasas de aprobación; comprobar validación de entrada y autorización por recurso/tenant; usar SQLite en memoria con claves compuestas, restricciones y actualización condicional; verificar transacciones, estados, versionado y recuperación ante fallo operativo; razonar sobre idempotencia, caché y presupuestos; minimizar registros; construir evidencia y decidir retest y cambio sin confundir demostraciones con cierres de vulnerabilidades.

**Prerrequisitos:** módulos 03, 04, 08, 10 y 13–15. **Dedicación orientativa:** 28–40 horas (estimación no pilotada). **Entorno:** Python 3.12 y biblioteca estándar; SQLite incluido en Python; Bash para los comandos de ejemplo.

## Alcance

Aplicación de funciones didácticas, sin HTTP, autenticación real, infraestructura, servicios, secretos ni destinos externos. Cinco identidades sintéticas, dos tenants, tres documentos, cuatro estados y cuatro acciones. SQLite real solo en memoria. No se ejecutan escaneo, explotación, cargas, consultas de feeds, cambios del sistema, despliegue ni pruebas de activos reales. Se prueban controles y una excepción operativa de aula para rollback. Los baselines de fallas de seguridad son registros simulados, no una versión vulnerable ejecutada. La caché, cuotas, idempotencia y parser completo son modelos separados; no se integran en la aplicación. No se declara conformidad ASVS, aislamiento de PostgreSQL/RLS ni seguridad de un sistema desplegable.

## Teoría — 18 lecciones

- [16.01 — La validación como afirmación verificable](01-validacion.md)
- [16.02 — Alcance, ventana y detención](02-alcance.md)
- [16.03 — Contratos, oráculos y efectos laterales](03-oraculos.md)
- [16.04 — Cobertura y denominadores](04-cobertura.md)
- [16.05 — Fronteras de entrada: bytes, Unicode y esquema](05-entrada.md)
- [16.06 — Autorización multitenant](06-politica.md)
- [16.07 — Identidad de fila, restricciones y aislamiento](07-persistencia.md)
- [16.08 — Máquinas de estado y consistencia temporal](08-flujo.md)
- [16.09 — Atomicidad y recuperación de operaciones](09-transacciones.md)
- [16.10 — Idempotencia y repetición](10-idempotencia.md)
- [16.11 — Caché, ámbito y revocación](11-cache.md)
- [16.12 — Presupuestos de recursos y disponibilidad](12-presupuesto.md)
- [16.13 — Auditoría y minimización](13-auditoria.md)
- [16.14 — Restauración y verificación lógica](14-restauracion.md)
- [16.15 — Evidencia estructurada e integridad](15-evidencia.md)
- [16.16 — Retest y revisión de causa raíz](16-retest.md)
- [16.17 — Liberación y reversión](17-liberacion.md)
- [16.18 — Caso integrador: portal documental multitenant](18-integrador.md)

## Práctica — 18 laboratorios

Cada práctica tiene objetivo, mecanismo, código, salida comprobada, experimento, caso negativo, oráculo y límites.

- [Laboratorio A — Alcance y ventana](laboratorios/A-alcance.md)
- [Laboratorio B — Oráculos y efectos laterales](laboratorios/B-contratos.md)
- [Laboratorio C — Cobertura y denominadores](laboratorios/C-cobertura.md)
- [Laboratorio D — Entrada y esquema](laboratorios/D-entrada.md)
- [Laboratorio E — Matriz de autorización](laboratorios/E-permisos.md)
- [Laboratorio F — Identidad de fila y restricciones SQLite](laboratorios/F-repositorio.md)
- [Laboratorio G — Flujo y versión](laboratorios/G-flujo.md)
- [Laboratorio H — Transacción, fallo y recuperación](laboratorios/H-app.md)
- [Laboratorio I — Idempotencia](laboratorios/I-idempotencia.md)
- [Laboratorio J — Caché y autorización fresca](laboratorios/J-cache.md)
- [Laboratorio K — Cuotas simbólicas](laboratorios/K-cuotas.md)
- [Laboratorio L — Auditoría y campos mínimos](laboratorios/L-auditoria.md)
- [Laboratorio M — Restauración en memoria](laboratorios/M-restauracion.md)
- [Laboratorio N — Evidencia y manifiesto](laboratorios/N-evidencia.md)
- [Laboratorio O — Retest y comparabilidad](laboratorios/O-retest.md)
- [Laboratorio P — Compuerta de cambio](laboratorios/P-cambio.md)
- [Laboratorio Q — Doce contratos en el portal](laboratorios/Q-integrador.md)
- [Laboratorio R — Expediente comparativo](laboratorios/R-expediente.md)

## Aplicación y programas

| Componente | Qué enseña |
|---|---|
| [alcance.py](codigo/alcance.py) | Compuerta de ámbito/revisión |
| [contratos.py](codigo/contratos.py) | Oráculo independiente |
| [cobertura.py](codigo/cobertura.py) | Denominadores y estados |
| [entrada.py](codigo/entrada.py) | Contrato de bytes y JSON |
| [permisos.py](codigo/permisos.py) | Predicado sujeto/objeto/acción |
| [repositorio.py](codigo/repositorio.py) | SQLite real, claves, FK y actualización |
| [flujo.py](codigo/flujo.py) | Estados y versión esperada |
| [app.py](codigo/app.py) | Portal local con transacción y auditoría |
| [idempotencia.py](codigo/idempotencia.py) | Intención, repetición y ámbito |
| [cache_control.py](codigo/cache_control.py) | Caché y autorización vigente |
| [cuotas.py](codigo/cuotas.py) | Presupuesto lógico por tenant |
| [auditoria.py](codigo/auditoria.py) | Eventos de esquema cerrado |
| [restauracion.py](codigo/restauracion.py) | Backup y comprobación real en memoria |
| [evidencia.py](codigo/evidencia.py) | Manifiesto y digest |
| [retest.py](codigo/retest.py) | Comparación y procedencia |
| [cambio.py](codigo/cambio.py) | Criterios de candidato |
| [integrador.py](codigo/integrador.py) | Doce contratos, estado exacto y eventos |
| [expediente.py](codigo/expediente.py) | Baseline simulado frente a observación de aula |

## Catálogos y diagnóstico

- [A — Alcance, oráculos, cobertura, entrada (66 expresiones)](anexos/A-alcance-contratos-entrada.md)
- [B — Matriz de política, persistencia, transacción (115 expresiones)](anexos/B-politica-persistencia.md)
- [C — Resiliencia, evidencia y cambio (64 expresiones)](anexos/C-regresion-evidencia.md)
- [D — 87 comandos ejecutados](anexos/D-comandos.md)
- [E — 20 referencias de plataforma no ejecutadas](anexos/E-plataformas.md)
- [F — 32 recetas de diagnóstico](anexos/F-recetas.md)

Las 245 expresiones de A–C se comprobaron individualmente; algunas observan variantes de un mismo control. Usar [preparación](anexos/preparacion.py) para reproducir resultados. No equivalen a 245 controles independientes.

## Plantillas

- [Alcance](plantillas/01-alcance.md)
- [Contratos](plantillas/02-contratos.csv)
- [Observaciones](plantillas/03-observaciones.csv)
- [Cobertura](plantillas/04-cobertura.csv)
- [Retest](plantillas/05-retest.md)
- [Cambio](plantillas/06-cambio.md)
- [Restauración](plantillas/07-restauracion.md)
- [Informe](plantillas/08-informe.md)

## Ejecución y evaluación

Desde la raíz **del módulo**:

```bash
python3 -B -m unittest discover -s tests -v
python3 -B codigo/app.py
python3 -B codigo/integrador.py
python3 -B codigo/expediente.py
```

**Resultado verificado:** 130 métodos de prueba sin saltos, uno de los cuales recorre 80 celdas independientes de la matriz; 12/12 contratos de integración con observación real en memoria. La excepción operativa produjo 503, cero cambios de documento y cero eventos de transacción; una aprobación posterior autorizada se confirmó. Tres comparaciones del expediente quedan como DEMOSTRACION por baseline simulado; gate PENDIENTE. No se prueba seguridad de un sistema real, concurrencia ni restauración operativa.

[Evaluación (100 puntos)](evaluacion.md) · [Soluciones](soluciones.md) · [Glosario](glosario.md) · [Registro técnico](registro-pruebas.md) · [Referencias R255–R272](../../docs/referencias.md)

**Siguiente unidad:** [módulo 17, arquitectura web, modelado de amenazas y DevSecOps](../17-arquitectura-devsecops/README.md).
