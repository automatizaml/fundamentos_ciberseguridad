# Lección 1.2 — Propiedades de seguridad y sus mecanismos

[Anterior](01-que-es-ciberseguridad.md) · [Inicio](README.md) · [Siguiente](03-activos-amenazas-riesgo.md)

## 1. Confidencialidad, integridad y disponibilidad

Las tres propiedades conforman la tríada CIA (Confidentiality, Integrity, Availability). Son objetivos distintos; el logro de uno no implica que los otros estén satisfechos.

### Confidencialidad

La información solo debería quedar al alcance de entidades autorizadas para una finalidad definida. Pensemos en el archivo de sueldo de una persona: que un supervisor tenga cuenta corporativa no significa que deba leer dicho archivo.

Un control de acceso debe conocer la identidad, el recurso, la operación y una política. Formalmente, podemos representar una decisión como:

```text
autorizar(sujeto, acción, recurso, contexto) -> permitir o denegar
```

La autenticación responde quién está actuando; la autorización decide si puede hacer esa operación. Una política correcta no se limita a verificar si la sesión existe. Debe considerar el documento solicitado y el permiso de ese sujeto. El cifrado protege el contenido frente a ciertos observadores, pero no evita que un usuario autorizado copie información que puede leer. Por tanto, debe complementarse con otras medidas según el riesgo.

### Integridad

Describe la conservación de exactitud y completitud de información, según operaciones autorizadas. Un sueldo puede cambiar legítimamente por un reajuste; el problema es un cambio no autorizado, incorrecto o que no pueda justificarse.

Un hash transforma una secuencia de bytes en el resumen de longitud fija producido por un algoritmo. SHA-256 entrega 256 bits, que normalmente se representan mediante 64 caracteres hexadecimales (cada carácter representa cuatro bits). En una verificación simple calculamos el resumen del documento y lo contrastamos con un valor de referencia confiable.

```mermaid
flowchart LR
    A["Archivo original"] --> H1["SHA-256"]
    H1 --> R["Referencia conservada"]
    B["Archivo recibido"] --> H2["SHA-256"]
    H2 --> C{"¿Coinciden?"}
    R --> C
    C -->|Sí| V["Coincidencia según el hash"]
    C -->|No| F["Diferencia: investigar"]
```

Una función hash no cifra el contenido, no promete anonimato y no identifica por sí sola a su autor. Si alguien puede reemplazar tanto el archivo como el valor de referencia, la simple comparación pierde valor de seguridad. Una firma digital o un mecanismo de autenticación de mensaje resuelve otros aspectos de confianza y se estudiará en la parte III.

### Disponibilidad

Los usuarios autorizados necesitan acceso a la información o al servicio cuando corresponde. No significa que todos los servicios deban funcionar permanentemente con la misma exigencia: los tiempos aceptables dependen del proceso.

Una aplicación puede fallar por errores, recursos insuficientes, indisponibilidad de red, pérdida de claves o interrupción de un proveedor. Cuando se diseña continuidad distinguimos:

- **RTO** (objetivo de tiempo de recuperación): cuánto tiempo de interrupción es aceptable como objetivo.
- **RPO** (objetivo de punto de recuperación): cuánto retroceso de datos se tolera como objetivo, expresado habitualmente en tiempo.

Ejemplo: si se establece un RTO de cuatro horas y un RPO de una hora, no basta con tener copias diarias. Debe existir una estrategia que permita restaurar la operación en el plazo previsto y recuperar datos con una pérdida compatible con el objetivo. La efectividad se confirma mediante restauraciones de prueba, no por la mera existencia de un archivo de respaldo.

## 2. Otras propiedades de confianza

La **autenticidad** significa que podemos establecer que una entidad o dato corresponde a lo que dice ser, de acuerdo con un método de comprobación. La **trazabilidad** permite reconstruir operaciones: quién, qué, cuándo y sobre qué recurso, con registros suficientemente protegidos. La **responsabilidad** implica asignar obligaciones y rendición de cuentas. No repudio, en sentido técnico y jurídico, requiere un análisis de evidencias, procedimientos, identidad y contexto.

Un registro que menciona a «usuario A» no prueba por sí solo que esa persona ejecutó la acción: podría existir una cuenta compartida, una sesión comprometida o un reloj incorrecto. La calidad de la atribución depende del mecanismo de autenticación, la protección del registro y las evidencias disponibles.

## 3. Conflictos y decisiones de diseño

| Situación | Propiedad principal afectada | Control candidato | Límite |
|---|---|---|---|
| Descarga de un documento por otro trabajador | Confidencialidad | Autorización por objeto | Se debe probar que no depende de confiar en el navegador |
| Cambio inesperado de monto | Integridad | Validación, aprobación, auditoría y comparación | Un hash aislado no prueba que el documento sea correcto |
| Servicio no responde antes del cierre | Disponibilidad | Recuperación, monitoreo y prueba de restauración | La redundancia puede replicar errores |
| Registros sin identificador de operación | Trazabilidad | Registro estructurado y correlación | No almacenar secretos en logs |

Aumentar el número de mecanismos no siempre aumenta la seguridad. El cifrado sin una estrategia de custodia y recuperación podría impedir acceder a información después de una pérdida de claves. Separar redes puede reducir exposición, pero una regla equivocada también puede impedir el funcionamiento legítimo. Buscar un equilibrio significa documentar el riesgo, identificar requisitos y verificar el resultado.

## 4. Micropráctica

Sin instalar herramientas: escribe tres condiciones verificables del portal de documentos, una por cada letra CIA. Para cada condición especifica el estado inicial, una acción permitida, una no permitida y la observación que demostraría el resultado. Compararás tus hipótesis con un laboratorio real en [01-B](laboratorios/01B-integridad.md).

**Fuentes:** [R01, R03 y R05](../../docs/referencias.md).
