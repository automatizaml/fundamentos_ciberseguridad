# Lección 1.3 — Modelar activos, amenazas y riesgos

[Anterior](02-propiedades-seguridad.md) · [Inicio](README.md) · [Siguiente](04-controles-y-evidencia.md)

## 1. El inventario es una decisión de alcance

Un activo es algo que tiene valor para la organización. Puede ser hardware, software, datos, una identidad o un servicio; también debemos entender dependencias y responsables. Una aplicación web sin DNS, sin conectividad o sin una base de datos accesible no presta su servicio aunque sus procesos estén activos.

Para cada activo conviene registrar identificador estable, nombre, función, propietario del riesgo, clasificación, ubicación lógica, dependencias, estado y controles. Una copia de seguridad constituye un activo distinto de la base de datos. Puede tener distinta información, permisos, propósito y riesgo.

No confundas inventario con detección de equipos de red. Un registro puede comenzar a partir de contratos, diagramas, configuraciones autorizadas, catálogos de servicio y entrevistas. La detección técnica será abordada más adelante y siempre con alcance autorizado.

## 2. Flujo de datos y límites de confianza

Un diagrama de flujo de datos describe entidades, procesos, almacenes y transferencias. Un límite de confianza representa un cambio en los supuestos sobre identidad, autorización, administración o exposición. No tiene por qué coincidir con una subred.

```mermaid
flowchart LR
    T["Trabajador"] -->|Solicita documento| A["Portal"]
    subgraph S["Zona de aplicación"]
      A
    end
    subgraph D["Zona de datos"]
      P["Base de datos"]
      F["Documentos"]
    end
    A -->|Consulta con identidad de servicio| P
    A -->|Obtiene documento| F
    A -->|Registro sin datos sensibles| L["Monitoreo"]
```

Pregunta qué cruza cada límite, cuál es el origen esperado, cómo se autentica y qué regla de autorización se aplica. El dibujo es una propuesta lógica, no una topología implementada.

## 3. Distinciones fundamentales

- **Amenaza:** una circunstancia o actor capaz de producir consecuencias indeseadas; puede ser intencional o accidental.
- **Vulnerabilidad:** debilidad de diseño, configuración, software, proceso o control.
- **Exposición:** condiciones por las que una amenaza puede alcanzar o afectar un activo, como permisos excesivos o interfaces innecesarias.
- **Impacto:** consecuencia si el escenario ocurre.
- **Probabilidad:** grado estimado de ocurrencia del escenario en el contexto definido.
- **Riesgo:** posibilidad de consecuencias adversas en condiciones de incertidumbre. Para esta unidad se ordenará por probabilidad e impacto, con una escala didáctica.

Ejemplo: atención a la secuencia causal. El activo es un documento salarial. La amenaza es el uso indebido por una cuenta autenticada. La debilidad es una regla que no vincula el documento con su dueño. La exposición existe porque la aplicación sirve documentos a cuentas de otros trabajadores. Si la condición se materializa, se produce divulgación. Un escenario de riesgo describe esa cadena, en lugar de escribir solamente «riesgo: aplicación web».

Una vulnerabilidad no es un incidente. Un incidente es un evento que afecta o amenaza de manera significativa los objetivos de seguridad, según el contexto y procedimiento adoptado. Una alerta no es prueba definitiva de incidente; es evidencia que requiere interpretación.

## 4. Matriz de riesgo didáctica

Trabajaremos con categorías ordinales de 1 a 5:
 
| Valor | Probabilidad (evaluación cualitativa) | Impacto (evaluación cualitativa) |
|---:|---|---|
| 1 | Escenario excepcional en condiciones actuales | Afectación menor, fácilmente reversible |
| 2 | Poco plausible, requiere condiciones específicas | Afectación acotada |
| 3 | Plausible, evidencia o antecedentes limitados | Interrupción o daño material en un proceso |
| 4 | Muy plausible bajo condiciones existentes | Pérdida grave, afectación de datos o servicio |
| 5 | Condiciones recurrentes o evidencia directa relevante | Daño crítico a un proceso, personas u organización |

Usamos un puntaje de ordenación S = P × I, con bandas propuestas para ejercicios: 1–4 bajo, 5–9 moderado, 10–15 alto, 16–25 crítico. Son decisiones del modelo didáctico, no definiciones universales ni una medición monetaria de riesgo. Multiplicar categorías ordinales sirve para ordenar en este ejemplo, pero no convierte el resultado en una probabilidad cuantitativa.

| Escenario | P | I | Puntaje | Orden |
|---|---:|---:|---:|---|
| Permisos excesivos sobre documentos | 4 | 5 | 20 | Crítico |
| Restauración del respaldo no ensayada | 3 | 5 | 15 | Alto |
| Fallo de informe no esencial | 2 | 2 | 4 | Bajo |

Los números son supuestos. Si carecemos de información, se registra incertidumbre y se programa una prueba. No es válido elegir un número alto solo porque una amenaza aparece en noticias.

## 5. Riesgo inherente, actual y residual

El riesgo inherente se considera antes de determinados controles en el escenario definido. El actual considera los controles existentes y su efectividad conocida. El residual corresponde al riesgo que queda después del tratamiento aplicado. Las escalas y fronteras deben explicitarse: organizaciones distintas pueden utilizar terminología operativa diferente.

Ejemplo: para un portal sin autorización por recurso asumimos P=4 e I=5. Aplicamos una política de autorización por documento y pruebas de regresión. Si la prueba demuestra una reducción de exposición, podemos reevaluar la probabilidad a 1 en el escenario acotado; el impacto de una divulgación podría mantenerse en 5. El resultado deja de ser crítico en nuestra escala, pero no desaparece. Este cálculo es ilustrativo, no una eficacia medida.

## 6. Tratamiento

- Evitar: retirar una actividad o exposición innecesaria.
- Reducir: aplicar y verificar controles.
- Transferir o compartir: acordar responsabilidades o cobertura; no elimina necesariamente la obligación de proteger.
- Aceptar: decisión de un responsable autorizado, con justificación, plazo y revisión.

Ninguna opción debe aplicarse por reflejo. Antes identifica quién puede aceptar el riesgo y qué evidencia lo sustenta. El [laboratorio A](laboratorios/01A-inventario-riesgos.md) convierte estas ideas en un inventario y registro.

**Fuentes:** [R02, R03 y R04](../../docs/referencias.md).
