# 03. Reconciliar fuentes, frescura y confianza de inventario

## Objetivos

Definir evidencia por campo, distinguir conocido, vencido, conflicto y desconocido; resolver diferencias sin perder procedencia. Relacionar corte temporal y versionado.

## 1. Fuentes y semántica

Una instancia puede declararse privada en ticket, tener otro valor en configuración efectiva y aparecer de otra manera en registro de ejecución. Cada fuente describe capa y tiempo distintos. Escoger automáticamente la más reciente o la que aparece más veces es un error. Dos fuentes que dependen del mismo exportador no son confirmación independiente. Separamos campo semántico: build declarada, build efectiva, perfil declarado y perfil observado. No confundir diferencias entre campos con contradicción.

Cuando se afirma el mismo campo en mismo objeto y condiciones, conservar valores, fuente, tiempo e identificación del método. B1 y B2 pueden ser correctas a sus respectivos cortes; una herramienta sin permiso para leer un objeto puede no devolverlo aunque exista.

## 2. Modelo temporal

Hora de observación t_obs, validez de información, hora de ingesta t_ing, corte de informe t_c. Una captura puede llegar tarde; t_ing no reemplaza t_obs. Registrar offset y fuente. Sistemas complejos distinguen tiempo válido (cuándo se aplica afirmación) y tiempo de sistema (cuándo se registró): modelo bitemporal. Conservar correcciones retrospectivas como revisiones; no reescribir evidencia.

Para un campo con edad máxima delta, observación vigente cumple 0 <= t_c - t_obs <= delta en este perfil. La igualdad se admite por convención de aula. Observación futura respecto del corte rechazada. La frescura depende de volatilidad: containers y puertos cambian rápidamente; clasificación de datos a otra cadencia. No imponer delta universal.

## 3. Reconciliación conservadora

[observaciones.py](codigo/observaciones.py) recibe observaciones sintéticas y evidencia, considera filas del objeto/campo, valida hora con zona. Descarta vencidas y retiene última por fuente, conservando empates. Si hay un valor, conocido; valores distintos, conflicto; sin filas, desconocido; todas vencidas, vencido. La referencia de evidencia no autentica por sí misma el origen.

| Inventario | Runtime | Decisión del perfil |
|---|---|---|
| B1 vigente | B1 vigente | conocido B1 |
| B1 vigente | B2 vigente | conflicto |
| B1 vencida | B2 vigente | B2 según fuente vigente |
| B1 vencida | no observada | vencido |
| ninguna | ninguna | desconocido |
| misma fuente B1 y luego B2 | ambas vigentes | última por fuente |

Un conflicto no se resuelve ampliando permisos ni accediendo a un objeto no autorizado. Revisar identidad, revisión, instante y definiciones. Si fuente autoritativa para campo está clara, documentar precedencia antes de evaluar. No elegir después de ver la falla. Para producción se necesita validar procedencia, canal, integridad y acceso.

## 4. Cobertura por fuente

Declarar cuenta, región, red, namespace, tipo de objeto, versión y tiempo. Si exportador cubre una región, no extrapolar. Registrar vista completa para perfil (por ejemplo listeners del namespace propio) o parcial. Cobertura es atributo del método, no del número de filas. Una exportación de software de imagen no demuestra bibliotecas cargadas, socket de host no representa namespace de contenedor, resolución DNS de cliente no representa zona autoritativa.

Un dato vigente puede ser incorrecto (fuente mal configurada). Dos fuentes coincidentes no garantizan verdad. Distinguir frescura, integridad y calidad de evidencia. Para aplicación posterior de vulnerabilidades, versión incorrecta puede originar un falso positivo o falso negativo. Por eso la correspondencia objeto/build/campo/fecha debe figurar en el expediente. Si dato no está, desconocido, no un valor default conveniente.

**Práctica:** [Laboratorio B](laboratorios/B-observaciones.md). Crea conflicto de builds, cambia corte, demuestra expiración y por qué consenso no prueba autenticidad. **Fuentes:** R206–R208, R193. [Siguiente](04-direcciones.md).
