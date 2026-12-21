# 15.10 — VEX: estados afectados, corregidos, desconocidos y justificación

[Volver al módulo](README.md) · [Laboratorio H](laboratorios/H-vex.md)

**Objetivos.** Interpretar afirmaciones VEX contextualizadas, exigir procedencia y alcance, distinguir declaración del proveedor y retest propio.

Vulnerability Exploitability eXchange es un modo de comunicar el estado de una vulnerabilidad respecto de productos específicos. El propósito es reducir falsas alarmas de coincidencias de componente y transmitir razonamiento sobre afectación. No es un nuevo método de calcular CVSS, no es una excepción de riesgo y no demuestra por sí solo que el usuario del producto haya desplegado la revisión correcta. Existen formatos como CSAF con perfil VEX, CycloneDX y OpenVEX; sus esquemas, propiedades y estados no deben mezclarse sin transformación documentada. Verificar versión/especificación, emisor e integridad de la declaración.

La guía CISA de requisitos mínimos plantea estados como affected, not affected, fixed y under investigation. La semántica de un documento real se rige por su formato y condiciones. Una frase de "no afectado" requiere justificación o detalle de impacto conforme al formato, y si está afectado puede haber acciones recomendadas. No inferir que está corregido si el proveedor está investigando. Un VEX tiene ámbito de producto, revisión y fecha, y puede cambiar conforme aparece evidencia.

| Estado conceptual | Interpretación prudente | Acción |
|---|---|---|
| Afectado | Condición aplicable al producto/revisión | Evaluar riesgo propio y remediar |
| No afectado | Emisor aporta razón acotada | Verificar identidad, vigencia y justificación |
| Corregido | Revisión especificada contiene corrección | Determinar si es la revisión en runtime |
| En investigación | No hay decisión concluyente | Mantener como pendiente de validación |
| Sin evidencia adecuada | Ni estado ni autoridad demostrados | Escalar consulta y mantener incertidumbre |

La justificación podría depender de no inclusión del componente vulnerable en el artefacto, ausencia de la funcionalidad afectada o precondiciones no satisfechas; no debería ser el mero hecho de que "nadie se ha quejado". Un firewall compensatorio de nuestra infraestructura no cambia automáticamente un VEX de proveedor, ni una decisión de excepción temporal cambia el estado de afectación.

Modelo de aula: Vex(id LAB-0001, build B1, estado no_afectado, justificación componente no presente, evidencia E1, emisor proveedor-lab, corte UTC). [vex.py](codigo/vex.py) exige igualdad de aviso y build, pertenencia del emisor a allowlist simbólica, evidencia presente y antigüedad máxima. En no afectado/corregido requiere justificación. No valida firma, documento estructurado, cadena de confianza ni rol legal del emisor: una allowlist del programa no acredita identidad criptográfica. El mismo VEX no aplica a B2. Un estado válido al corte no es perpetuo, por ejemplo ante un rebuild.

## Evidencia y decisión

Para un producto ficticio construido a partir de dependencias Python, no basta una SBOM que incluye una biblioteca para afirmar que una funcionalidad concreta se ofrece. Tampoco basta un VEX que dice que la biblioteca no está presente si el digest de build no corresponde. Conciliar discrepancia entre declaración y manifest de artefacto. Una revisión por propietario debe conservar declaración original, identificador, autoridad, fecha, rango de producto y notas; activar revisión cuando cambian componentes o evidencia. No publicar SBOM privada ni detalles internos en repositorio abierto.

Ejercicio H: usa el mismo documento con B1 y B2, luego avanza el corte ocho días y elimina justificación. Explica por qué la asistencia de un proveedor no autoriza cierre automático. Referencias R240–R242.
