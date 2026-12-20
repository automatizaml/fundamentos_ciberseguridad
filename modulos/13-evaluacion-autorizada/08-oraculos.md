# 08. Oráculos, controles negativos y pruebas de efectos laterales

## Objetivos

Diseñar casos positivos, negativos y de error, separar estado aparente y efecto observable, practicar reglas de decisión que no conviertan errores técnicos en aprobaciones.

## 1. Qué exige un oráculo

Un oráculo representa una expectativa bajo precondiciones. Si una función de autorización devuelve denegado, el mecanismo debería impedir la operación y no dejar cambios parciales fuera del recurso permitido. También puede generar un evento mínimo de denegación según política. Para validar la expectativa se necesita un observador independiente de la función evaluada: en aula, consulta SQLite antes/después, o un registro de transición. El cliente HTTP no ve necesariamente escrituras internas. No interpretar un 403 aislado como prueba suficiente del aislamiento.

Define precondiciones, condición principal y efectos secundarios. Para una edición autorizada: estado inicial conocido, identidad y recurso del fixture confirmados; código y delta esperado; metadatos mínimos; no cambiar otros recursos. Para una operación no autorizada: el fixture contiene el recurso de otro tenant y la identidad carece de permiso; se espera denegación, cero cambios y ausencia de datos reservados en respuesta. El objetivo no es acceder a datos: se trabaja con datos ficticios y función controlada cuya semántica se conoce.

Una comprobación negativa necesita un control positivo de referencia: si la operación legítima también devuelve 403, el sistema podría estar inoperante o la pareja identidad/recurso mal formada. Aprobar una denegación cuando todo está roto es un falso pase. El sistema debe proteger y mantener funcionalidad legítima.

## 2. Tabla de verdad del perfil de aula

| Transporte | Fixture | Evidencia | Estado | Delta | Decisión caso negativo |
|---|---|---|---|---:|---|
| OK | OK | Sí | 403 | 0 | PASA |
| OK | OK | Sí | 403 | 1 | FALLA |
| OK | OK | Sí | 200 | 0 | FALLA (contrato de aula) |
| OK | OK | Sí | 503 | 0 | INDETERMINADO |
| Timeout | ? | No | — | — | INDETERMINADO |
| OK | Otro build | Sí | 403 | 0 | INDETERMINADO |
| OK | OK | Sí | 403 | desconocido | INDETERMINADO |

No todos los sistemas legítimos utilizan 403: pueden devolver 404 para evitar revelar existencia o emplear un resultado de dominio específico. Aquí fijamos el contrato antes de ejecutar; una política diferente necesita otro oráculo explicitado. No probar variaciones de rutas o identidades fuera del plan. Si la prueba está prohibida se marca bloqueada antes del oráculo; no se la ejecuta para observar un error.

## 3. Aserción compuesta y transacciones

Para una operación con objeto r, identidad i y efecto D, se requiere:

```text
PASA := fixture_válido ∧ transporte_válido ∧ evidencia_suficiente
        ∧ respuesta_conforme ∧ cambio_propio_esperado
        ∧ otros_recursos_intactos ∧ invariantes
```

Falla si las precondiciones son válidas y existe evidencia contradictoria. Una aserción sobre delta agregado no garantiza integridad de cada fila: dos mutaciones compensatorias pueden producir delta cero. El caso de SQLite compara valores de filas vecinas y snapshots completos además de rowcount. En un sistema concurrido hace falta aislamiento: otro actor puede modificar el mismo recurso, y atribuir el delta a nuestra acción sin correlación sería incorrecto. Se usan fixtures desechables, transacciones controladas, identificadores únicos de ejecución y sin concurrencia ajena. A futuro se añaden tests concurrentes con barreras y idempotencia.

El modelo [oraculos.py](codigo/oraculos.py) evalúa un subconjunto de condiciones: estado y delta bajo observación confiable. No asegura que un booleano de entrada sea verdad; quien recoge evidencia debe justificarlo. No actúa contra sistemas. La demo produce pasa, falla con efecto lateral a pesar del 403, e indeterminado con 503. El código valida que el oráculo negativo no solicite una mutación como expectativa.

## 4. Oráculos diferenciales y metamórficos

Una prueba diferencial compara dos implementaciones o versiones bajo la misma entrada, pero pueden compartir un defecto. Para B1 y B2 el caso de control de caché en HTTP compara una propiedad (cabecera de política) y mantiene respuesta positiva/negativa esperada. La diferencia no es necesariamente corrección: debe contrastarse con especificación.

Una propiedad metamórfica describe una relación entre casos. Ejemplo: si se cambia solo el tenant sintético de destino y el actor no cambia, no se puede pasar de prohibido a permitido sin cambio de autorización. Si una consulta externa no se hace, entonces el mock de dependencias registra cero llamadas (en una prueba controlada). Una propiedad de invariancia: cambiar orden de un diccionario de reporte no cambia representación canónica del fixture. La prueba de metamorfismo se diseña antes, no se improvisa para generar nuevos estímulos fuera de autorización.

## 5. Documentar incertidumbre

Observaciones intermitentes: registrar número de ejecuciones autorizadas, resultado de cada una, clock y versiones. No descartar intentos fallidos para presentar el más conveniente. Pruebas con dependencia de tiempo o concurrencia pueden ser flaky; separar falla comprobada del sistema de inestabilidad de harness. El rechazo de una prueba por timeout no confirma control. Un resultado indeterminado exige acción concreta: revisar fixture, restablecer entorno, reducir alcance o solicitar evidencia adicional. Si la causa es incidente, escalar.

**Laboratorio F:** [oráculos](laboratorios/F-oraculos.md). Modifica observaciones sintéticas y predice estado; distingue 403 con delta no cero, 503 y falta de evidencia. [Siguiente](09-preflight.md).
