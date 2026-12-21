# 15.09 — Aplicabilidad: de coincidencia de versión a condición sustentada

[Volver al módulo](README.md) · [Laboratorio G](laboratorios/G-aplicabilidad.md)

**Objetivos.** Definir una evaluación de afectación reproducible, separar identidad y precondiciones, y mantener incertidumbre explícita.

Un aviso puede aplicar solo a cierto producto, rama, distribución, arquitectura, build, módulo opcional o modo de configuración. El inventario del módulo 14 facilita la primera parte: identidad estable, build, fuente y tiempo. Una detección de versión por coincidencia textual no es condición suficiente. La pregunta lógica es: dado el artefacto A, el aviso V y el contexto K, ¿la evidencia E soporta aplicabilidad? Deben distinguirse hechos medidos e hipótesis.

| Dimensión | Ejemplo sintético | Resultado si no se conoce |
|---|---|---|
| Identidad de paquete | lib-lab, semver-lab | No se puede resolver coincidencia |
| Revisión/build | B1, 1.2.0 | Indeterminado |
| Rango aplicable de aviso | [1.0.0,1.3.0) | Indeterminado |
| Completitud fuente | Rango completo para esta rama | Fuera de rango no concluyente |
| Configuración necesaria | función opcional habilitada | Indeterminado |
| Control compensatorio | denegación verificada desde perfil X | No cambia automáticamente versión afectada |
| Estado de corrección | aviso de proveedor y runtime | Pendiente |

No se reduce el estado a booleano. Para un componente que no coincide, se descarta esa combinación sin concluir que todo el activo está libre de vulnerabilidades. Para una versión fuera de un intervalo completo específico, se registra fuera del rango declarado, no "seguro". En ausencia de condición requerida, se registra condición ausente observada al corte; una futura configuración puede modificar la aplicabilidad. Una compensación de perímetro puede limitar exposición sin eliminar la condición. El retiro de un componente debe corroborarse con el artefacto, no solo con la ausencia de una fila en observación parcial.

## Flujo de decisión

```mermaid
flowchart TD
 A[Identidad y fuente] --> B{Coinciden?}
 B -->|No| C[Descartar combinación específica]
 B -->|Sí| D{Versión y build conocidos?}
 D -->|No| E[Indeterminado]
 D -->|Sí| F{Rango y condición sustentados?}
 F -->|Falta dato| E
 F -->|No en rango completo| G[Fuera del rango declarado]
 F -->|Condición ausente| H[Ausente en corte]
 F -->|Sí| I[Aplicabilidad según modelo]
 I --> J[Evaluar alcance e impacto aparte]
```

El modelo [aplicabilidad.py](codigo/aplicabilidad.py) usa identidad exacta de producto/ecosistema, build, versión y fuente. Interpreta una sola banda SemVer semiabierta y una condición booleana o desconocida. No implementa criterios CPE, múltiples ramas, plataformas, semántica CVE completa ni verificación de autenticidad. La salida `aplicable_segun_modelo` requiere todos los atributos del fixture; no confirma explotabilidad ni impacto local. En el laboratorio se ejecutan los casos config desconocida, falta, presente, rango final, inventario incompleto y versión incompatible.

## Casos de SaaS

Una API pública puede declararse afectada por un aviso de biblioteca si carga la versión/condición aplicable; su perímetro no es criterio suficiente para derivar impacto. Una aplicación de gestión interna puede usar versión corregida en build pero tener una réplica antigua; el hallazgo de esa réplica se conserva. Una BD administrada con componente de versión desconocida requiere confirmación de proveedor. En todos, un conjunto de aplicaciones ficticias con el mismo nombre del paquete no permite fusionar estados.

Pregunta crítica: si se observa ausencia de la función opcional, ¿cómo se sostiene la afirmación? Con evidencia del build y configuración efectiva, responsable, fecha, alcance y revisión cuando cambie el despliegue. No basta el valor esperado en un README. La lección siguiente estudia cómo expresar estas afirmaciones en VEX y cómo evitar su uso como excepción informal.

Referencias R227, R228, R233–R239.
