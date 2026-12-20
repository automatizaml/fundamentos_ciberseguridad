# Lección 1.5 — Marcos de ciberseguridad y gobierno

[Anterior](04-controles-y-evidencia.md) · [Inicio](README.md) · [Siguiente](06-etica-y-caso-empresarial.md)

## 1. Diferentes preguntas, diferentes documentos

Una ley define obligaciones según su ámbito de aplicación. Un estándar puede especificar requisitos, protocolos o criterios; un marco organiza resultados y prioridades; una guía recomienda prácticas; una política interna establece reglas en una organización. No debes confundir el cumplimiento de un documento con la ausencia de riesgo. Tampoco toda recomendación es una obligación jurídica.

NIST CSF 2.0 es un marco de resultados para la gestión de riesgos de ciberseguridad (publicado el 26 de febrero de 2024). No prescribe por sí solo una única implementación; permite describir la situación actual y la deseada y organizar mejoras. CIS Controls aporta salvaguardas prácticas prioritarias para defender activos y sistemas. Se complementan en lugar de sustituirse.

## 2. Seis funciones de NIST CSF 2.0

| Función | Pregunta | Ejemplo en Servicios Andinos |
|---|---|---|
| Gobernar | ¿Quién decide, responde y supervisa? | Definir responsable de datos y criterio de aceptación de riesgos |
| Identificar | ¿Qué tenemos y qué podría salir mal? | Inventariar documentos, aplicaciones y cuentas |
| Proteger | ¿Qué medidas reducen exposición e impacto? | Aplicar mínimo privilegio a datos |
| Detectar | ¿Cómo sabemos que algo anómalo ocurrió? | Observar rechazos de acceso y fallas de servicio |
| Responder | ¿Cómo evaluamos y controlamos un incidente? | Detener acceso indebido, preservar registros y comunicar según alcance |
| Recuperar | ¿Cómo restablecemos operación y aprendemos? | Restaurar desde una copia verificada y revisar controles |

Las funciones no deben interpretarse como pasos estrictamente consecutivos. Mientras un equipo recupera un servicio, puede seguir detectando eventos, evaluando riesgos y tomando decisiones. Gobernar atraviesa el conjunto.

```mermaid
flowchart TB
    G["Gobernar: responsabilidades, estrategia y supervisión"]
    I["Identificar"]
    P["Proteger"]
    D["Detectar"]
    R["Responder"]
    C["Recuperar"]
    G --- I
    G --- P
    G --- D
    G --- R
    G --- C
    I --> P --> D --> R --> C --> I
```

El diagrama representa la interacción de funciones de manera pedagógica; no es una reproducción del gráfico oficial del NIST.

### Perfiles y niveles

Un perfil organizacional describe resultados que la organización logra actualmente y los que pretende lograr. Comparar ambos permite identificar brechas y planificar cambios. Los niveles de implementación (Tiers) caracterizan el rigor de la gobernanza y gestión de riesgos. No son un certificado automático ni una calificación lineal que garantice seguridad.

Ejemplo: una pyme puede definir como resultado actual «hay copia semanal, nunca se probó restaurar» y como objetivo «copia con frecuencia consistente con RPO, restauración medida y registro de prueba». El plan asigna responsable, plazo, evidencia y métricas. La compra de una plataforma no verifica ese cambio por sí misma.

## 3. De marco a implementación

El control 1 de CIS se centra en inventario de activos empresariales. Aplica también la idea general a equipos virtuales y servicios relevantes. El control 2 aborda activos de software; el 3, protección de datos; el 4, configuración segura; el 5, cuentas. En el curso consultaremos las salvaguardas específicas al diseñar controles. No traduciremos ni reproduciremos exhaustivamente sus tablas.

Una relación ilustrativa entre resultados y tareas:

| Resultado que buscamos | Actividad y evidencia | Referencia orientativa |
|---|---|---|
| Conocer activos | Inventario revisado con responsable y fecha | CSF Identificar; CIS inventario |
| Restringir uso de documentos | Pruebas positivas y negativas de acceso | CSF Proteger; CIS datos y control de cuentas |
| Distinguir fallos y abusos | Eventos controlados y registros revisables | CSF Detectar |
| Restablecer datos | Restauración de prueba con tiempos | CSF Recuperar |

No se trata de un mapeo normativo exhaustivo. Es una forma de traducir objetivos en tareas verificables.

## 4. Indicadores y sus límites

Una métrica debe declarar su universo, fórmula, período y fuente. Un ejemplo: proporción de activos inventariados con responsable = cantidad con responsable / cantidad en el inventario × 100. Si se desconoce el universo de activos, un 100 % dentro de un inventario incompleto no demuestra cobertura real.

Otros indicadores: cobertura de cuentas revisadas, tiempo desde evento simulado hasta detección, porcentaje de restauraciones probadas con éxito. No deben utilizarse para crear una falsa garantía. La revisión de seguridad combina indicadores con evidencia y análisis de escenarios.

## 5. Ejercicio

Clasifica las siguientes tareas según la función principal de CSF y explica cómo se relacionan con otras funciones: asignar propietario a un proceso, probar restauración, configurar acceso por recurso y examinar un registro de rechazo.

**Fuentes:** [R02, R03 y R04](../../docs/referencias.md). Para leer el CSF en español se recomienda la guía de recursos y la guía para pequeñas empresas.
