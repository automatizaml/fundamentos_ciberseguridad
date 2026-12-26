# 01 · De la ciberseguridad técnica a la gestión empresarial

**Competencia:** distinguir una observación técnica de una decisión de negocio y construir una cadena de responsabilidad que una ambas. Requiere haber entendido confidencialidad, integridad y disponibilidad (módulo 01); no requiere conocer ISO.

## El problema que resuelve la gestión de riesgos

Un administrador informa: «el sistema tiene una vulnerabilidad crítica». La gerencia pregunta: «¿qué puede perder la empresa, qué alternativas tenemos, cuánto cuesta y cuándo debemos decidir?». Ninguna de esas preguntas se responde únicamente con la severidad técnica de la vulnerabilidad. Tampoco basta una lista de herramientas instaladas. La gestión de riesgos es la disciplina que traduce incertidumbre respecto de los objetivos de la organización a decisiones explícitas y revisables. La seguridad técnica aporta mecanismos de reducción y evidencia; la administración decide recursos y responsabilidad.

Piensa en una empresa que firma documentos laborales. Al cliente le importa que una persona autorizada pueda firmar el documento correcto, que ningún tercero lo lea y que la evidencia se pueda recuperar ante una disputa. El servidor es un medio. Si el antivirus funciona pero el flujo asigna el documento a otro tenant, el objetivo fracasa. Si el firewall impide todo tráfico, quizá no haya exposición por esa ruta, pero tampoco hay negocio. Minimizar todo riesgo sin considerar objetivos puede destruir valor.

## Las cinco capas de razonamiento

| Capa | Pregunta | Producto concreto |
|---|---|---|
| Negocio | ¿Qué debe funcionar, para quién y cuándo? | Servicio y objetivo medible |
| Riesgo | ¿Qué evento incierto desvía el objetivo? | Escenario y evaluación |
| Control | ¿Qué cambia la probabilidad o consecuencia? | Diseño y responsable |
| Aseguramiento | ¿Funciona en las condiciones indicadas? | Pruebas, cobertura y limitaciones |
| Gobierno | ¿Quién decide sobre el riesgo que queda? | Resolución, plazo y revisión |

~~~mermaid
flowchart TD
    O[Objetivo: firma correcta y disponible] --> A[Activo y dependencias]
    A --> R[Escenarios: pérdida de integridad, datos o servicio]
    R --> C[Tratamiento: controles y recursos]
    C --> E[Evidencia de efectividad]
    E --> D{Decisión sobre riesgo residual}
    D -->|No tolerable| C
    D -->|Aceptado con condiciones| M[Monitoreo y revisión]
    M --> R
~~~

El ciclo no termina con adquirir un producto. Un cambio de arquitectura, un nuevo cliente, una restauración fallida o una variación en el costo de interrupción son motivos para volver a analizar.

## Caso guiado: dos iniciativas que compiten

En una empresa ficticia hay dos acciones: corregir un control de exportación documental que podría permitir exposición cruzada y cambiar el servidor para aumentar velocidad. Ambas cuestan CLP 900.000. No se deben comparar por costo solamente. El primer proyecto protege una condición de funcionamiento que puede ser no negociable; el segundo puede reducir pérdidas por demora y mejorar ventas. Si el requisito de separación es obligatorio, no se permite compensarlo con mayor disponibilidad. Recién después de satisfacer restricciones se puede optimizar por beneficios.

El caso ilustra que una decisión puede requerir argumentos monetarios (costos, márgenes, horas) y no monetarios (privacidad, derechos, compromisos y seguridad). Asignar un valor en pesos no otorga permiso para vulnerarlos.

## Ejercicio y criterio de dominio

Elige un servicio hipotético y redacta un objetivo desde la perspectiva de su usuario, un escenario que podría frustrarlo, una prueba que distinguiría control eficaz de control meramente declarado y una autoridad que podría aceptar la incertidumbre restante. Si el objetivo dice solo «ser seguro», reformúlalo con un resultado comprobable. Si el dueño del riesgo es «TI», identifica qué cargo responde por el objetivo y qué facultades tiene.

**Lectura guiada:** [ISO 31000](referencia/fuentes.md#r909) y [NIST CSF 2.0](referencia/fuentes.md#r916). Son marcos complementarios; este libro no es la norma ni certifica una empresa.
