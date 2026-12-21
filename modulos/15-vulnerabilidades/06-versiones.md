# 15.06 — Versiones, comparadores y conjuntos afectados

[Volver al módulo](README.md) · [Laboratorio D](laboratorios/D-versiones.md)

**Objetivos.** Interpretar intervalos, fronteras y prereleases; comparar versiones por ecosistema y evitar falsas inferencias.

Una cadena de versión es una representación de identidad de edición. No todas las cadenas pertenecen a un orden total universal. Ordenar alfabéticamente 1.10.0 y 1.9.0 da un resultado distinto de comparar los componentes numéricos. La identidad de ecosistema es obligatoria: SemVer, PEP 440, dpkg, RPM, revisiones de firmware, hashes de git y etiquetas de imagen no comparten reglas. Incluso un mismo nombre puede pertenecer a diferentes paquetes o distribución.

## SemVer 2.0

Una versión SemVer se expresa como mayor.menor.parche con campos opcionales de prerelease y metadatos de build. Los tres componentes son numéricos; el prerelease tiene precedencia menor que una edición final del mismo núcleo. En el prerelease se comparan identificadores sucesivos separados por punto, los numéricos como números, los no numéricos textualmente, y un identificador numérico precede a uno no numérico. Si los primeros son iguales la lista más corta tiene menor precedencia. El metadata build queda fuera del orden, aunque sigue siendo relevante para identificar artefacto.

Ejemplos del [comparador](codigo/versiones.py):

| Comparación | Resultado |
|---|---|
| 1.9.0 vs 1.10.0 | menor |
| 1.10.0-rc.1 vs 1.10.0 | menor |
| 1.10.0-rc.9 vs 1.10.0-rc.10 | menor |
| 1.10.0+a vs 1.10.0+b | igual precedencia, no mismo binario |

Las versiones con ceros iniciales numéricos no son SemVer válido. El modelo implementa un límite de longitud de 128 para el aula; no es requisito universal.

## Intervalos

Si un aviso de aula dice introducida en 1.0.0 y reparada en 1.3.0, bajo la semántica explícita de intervalo semiabierto `[1.0.0, 1.3.0)`, 1.0.0 y 1.2.0 están dentro, 1.3.0 fuera. Verifica por separado prereleases y ramas. No se aplica el intervalo si la fuente habla de una distribución con backport ni si pertenece a otra plataforma. Tampoco si el rango oficial se declara inclusivo en el extremo final: una notación `last_affected` no equivale a `fixed`.

Los esquemas CVE y OSV modelan afectación por versión, estados por defecto y rangos; pueden haber varias ramas y eventos. Para OSV, los eventos de introducción, corrección, última versión afectada y límite tienen semánticas específicas; los tipos de intervalo y comparadores dependen del ecosistema. No convertir un commit o una forma de versión desconocida a SemVer ni ordenar hashes lexicográficamente como si expresaran causalidad. Cuando no se puede resolver el orden, el resultado es indeterminado.

## Ejercicio

Ejecuta D. Registra evidencia para versión anterior, inicio, interior, final y posterior. Añade un campo de build separado; que dos builds tengan misma precedencia no los hace intercambiables para un aviso de proveedor. El laboratorio prueba ciclos de comparación, prerelease numérico, build, formato inválido y límites. No requiere consultas de red ni paquetes externos.

En una plataforma Python, una versión local o postrelease de PEP 440 no se evalúa usando este código. Usar bibliotecas del ecosistema y documentación oficial, por ejemplo `packaging.version.Version` para contratos PEP 440. En una imagen, la etiqueta latest no expresa orden estable ni digest. En la siguiente lección se estudia dpkg.

Referencias R233–R235.
