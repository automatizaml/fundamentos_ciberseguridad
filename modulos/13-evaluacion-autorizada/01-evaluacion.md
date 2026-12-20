# 01. Evaluar seguridad: demostrar propiedades, no acumular alertas

## Objetivos observables

Al finalizar podrás distinguir una auditoría, una evaluación de controles, una revisión de vulnerabilidades y una prueba de penetración autorizada; escribir una afirmación contrastable; separar un resultado de prueba de una conclusión sobre el sistema. Prerrequisitos: CIA (módulo 01), arquitectura de red (05–08), criptografía y evidencia (09–12).

## 1. La unidad de trabajo

Un sistema seguro no es simplemente un sistema en el que no aparecen mensajes de error de una herramienta. Para evaluar, primero definimos una propiedad deseada, un objeto de evaluación, una condición de ejecución y un criterio. Una propiedad puede ser «el usuario de una empresa no puede modificar los expedientes de otra». El objeto no es «la plataforma» en abstracto: es la versión desplegada, su API, la base de datos concreta, la política de autorización efectiva, la identidad de prueba y los datos de un tenant sintético. La evidencia debe responder al alcance de la afirmación.

Una prueba tiene la siguiente estructura lógica:

- **Requisito:** una regla que la organización necesita satisfacer.
- **Hipótesis:** si el entorno reúne ciertas condiciones, la operación debe producir un comportamiento definido.
- **Estímulo:** una acción permitida del plan, con un fixture conocido.
- **Observación:** una medición reproducible, por ejemplo estado HTTP, filas efectivamente cambiadas y evento de auditoría.
- **Oráculo:** regla de evaluación independiente del mecanismo bajo prueba.
- **Conclusión limitada:** pasa, falla, indeterminado, bloqueado o pendiente.

Un oráculo no es una herramienta omnisciente; es un criterio explícito. Una respuesta 403 sin efectos observados puede soportar una conclusión limitada. Un 403 que oculta una escritura parcial no. Si no podemos observar cambios en la base, la ausencia de un efecto no está demostrada.

## 2. Diferencias entre disciplinas

| Tipo | Pregunta principal | Evidencia | Límite |
|---|---|---|---|
| Auditoría | ¿Qué requisitos aplican y se cumplen? | Políticas, entrevistas, muestreo, registros | Dictamen bajo criterio y población especificados |
| Evaluación de controles | ¿Existe y funciona el mecanismo en este contexto? | Examen, entrevista y prueba | Diseño, implementación y operación no son equivalentes |
| Revisión de vulnerabilidades | ¿Hay debilidades relevantes identificadas? | Inventario, configuración y referencias, validación | Señal de versión no prueba explotación |
| Pentest autorizado | ¿Qué consecuencias controladas se pueden demostrar conforme al acuerdo? | Evidencia mínima de escenarios acordados | No certifica ausencia de otros problemas |
| Evaluación de arquitectura | ¿El diseño prevé fronteras, dependencias y controles? | Modelos, contratos y decisiones | Un buen diseño no verifica despliegue |
| Ejercicio de respuesta | ¿Se detecta, escala y recupera un evento controlado? | Secuencia y registros de respuesta | No equivale a auditoría integral |

En el curso, la parte IV prepara la evaluación autorizada. Este módulo no enseña técnicas de intrusión, reconocimiento de terceros ni explotación, ni exige desplegar una plataforma vulnerable. Los módulos posteriores podrán profundizar en comprobación de activos propios, vulnerabilidades y corrección dentro de sus propios límites.

NIST SP 800-115 orienta la planificación, realización de exámenes y análisis de resultados. SP 800-53A Rev. 5 ofrece procedimientos adaptables para evaluar controles. OWASP ASVS establece requisitos verificables para aplicaciones; WSTG organiza prácticas de evaluación web. Se pueden combinar, pero no convertir una lista de comprobación en certificación automática. Los documentos se citan por edición en el registro de referencias.

## 3. Tres planos distintos: existencia, eficacia, resultado

Imagina un SaaS documental ficticio llamado PortalLab:

1. Existe una política que exige aislamiento por empresa.
2. Hay una función de autorización que recibe identidad, pertenencia y recurso.
3. El cliente gana acceso a su recurso y no al del tenant vecino en dos casos.
4. El equipo demuestra esa conducta en cada versión y durante un período.

La primera evidencia es de diseño; la segunda, de implementación; la tercera, de comportamiento puntual; la cuarta, de eficacia operacional dentro de lo examinado. Una omisión de la política no se resuelve solo con un test exitoso. Un test aislado no demuestra operación permanente. Una captura de pantalla de la interfaz no prueba la autorización del backend: podría mostrar u ocultar un botón sin afectar la decisión real.

Definimos la afirmación como una tupla (control, objeto, build, muestra, condiciones, fecha). Si cambia uno de esos atributos, el alcance de inferencia cambia. Un hallazgo de B1 no se invalida porque B2 esté aprobado; B1 existió, y su evidencia se conserva. Una prueba de B2 no confirma que todos los nodos de producción ejecuten esa versión.

## 4. Falsación, no verificación absoluta

Si el requisito afirma que ninguna identidad sin permiso obtiene acceso, basta un contraejemplo válido para refutarlo en un caso. Verificar diez casos negativos no demuestra la regla para cada combinación posible de roles, recursos y estados. El problema es combinatorio. Supón 5 roles, 40 operaciones, 200 recursos representativos, 4 estados de documento y 2 versiones: son 320.000 combinaciones antes de considerar concurrencia. El plan reduce ese espacio con clases, límites, riesgos y muestreo. Debe declarar qué reduce y por qué.

Ejemplo: de 40 endpoints se evalúan 12 con roles y datos sintéticos. Reportar «12 endpoints representativos examinados; siete casos pasan, dos fallan, tres indeterminados» es una afirmación honesta. Reportar «100% de la plataforma segura» sería una extrapolación no sustentada. La falta de hallazgos no es evidencia de falta de debilidades si la cobertura es baja.

## 5. Secuencia profesional

```mermaid
flowchart TD
 A[Requisito y autorización] --> B[Plan y caso de prueba]
 B --> C{Precondiciones válidas}
 C -- No --> D[Indeterminado o bloqueado]
 C -- Sí --> E[Prueba acotada]
 E --> F[Observación y evidencia]
 F --> G[Conclusión limitada]
 G --> H[Tratamiento y retest autorizado]
```

La salida no es la cantidad de comandos ejecutados, sino decisiones respaldadas: mantener un control, mejorar evidencia, corregir, aceptar riesgo con responsable o programar retest. Si algo no se puede reproducir con seguridad, se registra la limitación en lugar de forzar una prueba.

**Consolidación.** Redacta tres afirmaciones de distinta fuerza sobre el mismo control de autorización: existencia documentada, implementación observada y funcionamiento medido. Describe qué evidencia faltaría para extender cada una a producción. Distingue alcance de cobertura.

**Referencias:** R192–R195 en [referencias](../../docs/referencias.md). [Siguiente](02-autorizacion.md).
