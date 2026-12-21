# 15.16 — Triage, duplicados, conflictos y falsos positivos

[Volver al módulo](README.md) · [Laboratorio M](laboratorios/M-triage.md)

**Objetivos.** Transformar observaciones heterogéneas en expedientes trazables y separar evidencia de inferencia.

En un programa de gestión de vulnerabilidades, un reporte inicial puede venir de revisión de SBOM, análisis de código propio, aviso de proveedor, revisión de configuración o auditoría autorizada. Las fuentes pueden observar distintas cosas: SCA relaciona componentes y avisos; SAST examina código sin ejecución; DAST examina comportamiento de aplicación en alcance preaprobado; inventario de runtime observa artefactos; pruebas de control enfocan invariantes. Ninguna herramienta tiene cobertura perfecta ni sustituye al análisis técnico. La unidad no ejecuta escáneres ni pruebas contra servicios reales.

Si dos observaciones mencionan el mismo aviso, no fusionar necesariamente. Clave de triage: (activo, build, componente, aviso). Opcionalmente agregar instancia/namespace y perfil de prueba si la decisión difiere. Por ejemplo, el mismo componente está en dos builds de FastAPI, uno desplegado ayer y otro archivado. El caso de cada runtime es distinto. Una alerta de dos fuentes sobre el mismo build puede ser un único expediente con dos evidencias; conservar ambas. Repetir exactamente la misma fila no aumenta gravedad ni corroboración independiente.

| Caso | Decisión |
|---|---|
| Coincidencia sin build confirmado | Candidato, validar identidad |
| Aviso aplicable y evidencia suficiente | Afectado en alcance declarado |
| Proveedor no afectado y build coincide | Revisar justificación y fuente |
| Una fuente afectado y otra no afectado | Conflicto, reconciliar |
| Registro de versión en disco pero runtime antiguo | Evaluar instancias por separado |
| Ningún resultado por falta de cobertura | Indeterminado |
| Revisión corregida y regresión satisfactoria | Proponer cierre con evidencia |

La noción de falso positivo depende del oráculo y del alcance. Una regla que marca todos los paquetes con versión upstream inferior puede generar candidaturas legítimas aunque algunos estén retroportados; no declarar que la herramienta es falsa si informa exactamente su límite. Otro caso: un control compensatorio bloquea una ruta, pero el componente continúa afectado; esto no es necesariamente falso positivo de SCA. Una aceptación de riesgo no es falso positivo. Mantener códigos: identidad errónea, rango/método incompatible, corrección distribucional confirmada, VEX sustentado, cobertura insuficiente, evidencia contradictoria.

El [modelo triage.py](codigo/triage.py) conserva observaciones únicas como (fuente, estado, evidencia) y agrupa por clave. Si coexisten afectado/no_afectado indica conflicto; candidato sin otras afirmaciones → indeterminado; no aplica arbitraje automático entre fuentes. El modelo presupone instantánea de evidencia vigente ya evaluada, no implementa semántica temporal (ver módulos 14 y lección 15). El responsable debe revisar fuente, autoridad, alcance, vigencia y procedencia antes de tomar decisiones. No usar el orden de llegada como criterio de verdad.

## Control de calidad del expediente

Cada caso debe tener hipótesis inicial, observación, oráculo, estado de confirmación, referencia de proveedor, revisiones, evidencia mínima, corte UTC y decisión. No incluir datos de clientes, direcciones o credenciales en un expediente público. Cuando la evidencia contradice un resultado inicial, documentar corrección del registro y conservar original según política. Un falso negativo requiere igualmente analizar cobertura y método: ¿quedó una imagen o componente sin revisar? Medir cobertura del universo, no solo filas detectadas.

Ejercicio M: introduce observación duplicada y fuente contradictoria en el fixture. Justifica por qué una tercera observación del build B2 forma expediente separado aunque use el mismo aviso. Referencias R229, R240–R246.
