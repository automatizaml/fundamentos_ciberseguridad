# 15. Priorizar hallazgos: severidad técnica, amenaza y contexto

## Objetivos

Distinguir CVE, CWE, severidad CVSS, amenaza EPSS/KEV, evidencia y prioridad organizacional. Implementar una regla transparente de aula, sin calcular un CVSS con fórmula inventada ni realizar consultas en línea. El módulo 15 profundizará en estándares y datos.

## 1. Conceptos que no se deben sustituir

- CVE: identificador de una vulnerabilidad divulgada; no toda debilidad organizacional o de lógica tiene CVE.
- CWE: clasificación de tipos de debilidades, útil para causas recurrentes y prevención.
- CVSS: método estandarizado de caracterización de severidad técnica, no probabilidad de que tu organización sufra incidente.
- EPSS: estimación diaria de probabilidad de observar actividad de explotación de una CVE en la población de referencia en los próximos 30 días; no predice impacto particular.
- KEV: catálogo de CISA de vulnerabilidades con evidencia de explotación conocida; es una señal relevante de amenaza, no inventario de tus activos ni está limitado únicamente a tu entorno. Que un CVE no aparezca no prueba ausencia de explotación.
- Prioridad: orden operativo de validar, contener, corregir y verificar en una organización, según su contexto y política. No equivale a CVSS.

Una debilidad de lógica de negocio puede tener alto impacto local y no poseer CVE ni EPSS. No inventar identificadores, puntajes, probabilidades o presencia en KEV. Usar datos verificados con fecha y fuente, y distinguir ausencia, no aplicable y desconocido.

## 2. CVSS v4.0

FIRST define cuatro grupos. Base describe características técnicas intrínsecas y separa efectos en sistema vulnerable y sistemas subsecuentes; Threat ajusta por madurez de explotación; Environmental incorpora características y requisitos del contexto de despliegue; Supplemental comunica atributos adicionales y no modifica el puntaje. Los puntajes se reportan con nomenclatura correspondiente (CVSS-B, CVSS-BT, CVSS-BE, CVSS-BTE) y vector/version cuando disponibles. No mezclar un vector v3.1 con métricas v4.0 ni comparar números sin contexto.

El resultado se obtiene con el algoritmo definido por FIRST, no mediante suma de pesos intuitiva. La escala 0–10 utiliza categorías cualitativas None 0, Low 0,1–3,9, Medium 4,0–6,9, High 7,0–8,9, Critical 9,0–10,0. Un CVSS-B alto indica severidad potencial bajo supuestos del vector, no impacto observado y confirmado de una instancia concreta. Debe registrarse el vector, alcance de razonamiento, fuente, fecha, versión y supuestos. No fabricamos un vector para la cabecera de caché del fixture ni implementamos un calculador casero.

## 3. EPSS y señal KEV

EPSS es modelado, se actualiza con el tiempo. Un valor 0,20 no significa 20% de probabilidad de que tu servidor sea afectado en 30 días; se refiere a la probabilidad estimada de actividad observable de explotación de esa CVE en la población de referencia. Percentil describe posición relativa, no probabilidad. Si CVE no aplica al objeto o no se dispone de fecha, no se usa valor. Nuestro modelo considera dato con antigüedad mayor a 7 días como no vigente bajo política de aula (no exigencia de FIRST). KEV positivo obliga a comprobar relevancia para el entorno; no sustituye comprobación de versión/componente. Ausencia puede ser desconocimiento, no baja amenaza.

Para 100 CVE con probabilidades p_i válidas, la esperanza de cuántas tendrán actividad observable en la ventana es suma de p_i bajo interpretación de cada evento; no equivale a incidentes esperados en tus activos. La probabilidad de por lo menos una actividad no es suma; requeriría conocer dependencias o supuestos. No calcular riesgo monetario multiplicando EPSS por CVSS: las unidades no son compatibles y CVSS no es pérdida.

## 4. Regla operativa de aula

[prioridad.py](codigo/prioridad.py) recibe un contexto sintético con confirmación, criticidad, exposición, impacto ordinal 1–4, control compensatorio verificado y, opcionalmente, indicadores fechados. El resultado tiene prioridad y razones. No consulta Internet ni ejemplifica CVE reales. Se define antes de aplicar:

| Condición | Decisión |
|---|---|
| Candidato no confirmado pero contexto esencial/impacto4/exposición externa o desconocida, o señal de amenaza | VALIDAR_URGENTE |
| Otro candidato | VALIDAR |
| Confirmado con contexto esencial alto/exposición externa o desconocida, o KEV positivo no aislado | P0 |
| Confirmado con impacto≥3, amenaza, control no verificado, exposición externa/desconocida | P1 |
| Otros confirmados | P2 |

Esta tabla es una política ilustrativa, no estándar ni recomendación universal. En el código los niveles representan orden relativo (no horas de SLA). No baja P0 por control compensatorio automáticamente; verificar alcance de la mitigación. Un puntaje CVSS es metadato validado, no determina por sí solo el orden. El caso de CVSS 9,8, impacto bajo, aislado o interno con control verificado y sin señales puede quedar P2 por esta regla simplificada; en una evaluación real esa tensión requiere revisión por responsable y comprobar por qué el entorno limita el riesgo, no tomar decisión automática. La regla local no decide aceptación.

## 5. Riesgo y confianza

Se separan impacto, exposición, dependencia, confianza de evidencia, amenaza vigente y control compensatorio. Un hallazgo confirmado de baja severidad puede tener riesgo de cumplimiento crítico según obligaciones. Un candidato indeterminado de gran impacto potencial requiere investigación urgente, no afirmación exagerada. Riesgo residual es el que permanece después de controles; no debe marcarse resuelto solo porque exista plan.

Para una evaluación empresarial, matriz de probabilidad/impacto y pérdida esperada requieren escalas, horizonte, fuentes y estimaciones. Las categorías ordinales no son cantidades con propiedades de multiplicación; la matriz de colores es una heurística. Evitar falsa precisión: una cifra 7,62 sin evidencia no es superior a un rango justificado. Con recursos limitados, priorizar acciones de alto impacto, costo y urgencia de forma transparente; asignar dueño y plazo.

**Ejercicio:** [Laboratorio M](laboratorios/M-prioridad.md). Compara candidatos y confirmados, cambia fecha EPSS y presencia KEV sintéticas, explica cada razón y el límite. **Referencias:** R199, R201–R204. [Siguiente](16-hallazgos.md).
