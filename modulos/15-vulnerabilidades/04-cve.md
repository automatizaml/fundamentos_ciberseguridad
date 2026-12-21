# 15.04 — CVE, CNA, registros, evolución y procedencia

[Volver al módulo](README.md) · [Laboratorio C](laboratorios/C-registros.md)

**Objetivos.** Leer un registro de vulnerabilidades como evidencia revisionada; distinguir identificador, fuente, ciclo de vida y aplicabilidad.

CVE es un sistema de identificadores y registros compartidos. Un identificador real tiene la forma CVE-año-secuencia; dígitos de secuencia pueden ser más de cuatro y el año no demuestra fecha de aparición del defecto, fecha de explotación ni fecha del parche. El identificador tampoco codifica severidad. Es una clave de referencia para fuentes heterogéneas. Las organizaciones autorizadas como CNA asignan y publican registros en su ámbito. Al leer un registro se deben conservar autoridad emisora, fecha de actualización, estado y referencias originales.

El registro pasa por estados, entre ellos reservado (identificador asignado aún sin todos los detalles públicos), publicado y rechazado (la referencia no debe seguir tratándose como registro activo válido). La existencia de un identificador reservado no permite concluir gravedad, productos ni siquiera detalle público. Un registro rechazado no equivale a parche aplicado: puede tratarse de duplicidad, error de asignación u otras razones; se revisa qué evidencia sustituye al registro. La vida de la referencia y la vida del hallazgo local son independientes.

## Capas de información

| Fuente | Qué aporta | Qué no prueba |
|---|---|---|
| CNA / registro CVE | Identidad pública, descripciones, productos, estados de versiones y referencias | Instalación concreta |
| Aviso de proveedor | Versions y builds afectados/corregidos, configuraciones, mitigaciones | Qué runtime tiene nuestra empresa |
| NVD | Enriquecimiento y representación estructurada, cuando disponible | Autoridad universal sobre cada parche |
| Ecosistema de paquetes / OSV | Identidad de dependencia, intervalos y aliases según ecosistema | Coincidencia exacta con imágenes desplegadas |
| Inventario propio | Activo, artefacto, versión, configuración, dueño | Existencia de un aviso no incorporado a inventario |
| Retest | Evidencia sobre versión/caso y alcance medidos | Ausencia absoluta de vulnerabilidades |

No hay obligación de que todas las fuentes tengan puntuación, CWE o lista completa el mismo día. Un analista debe evitar rellenar campos faltantes por inferencia. Al recibir una revisión de producto, comparar diferencias de fuente y fecha; no reemplazar silenciosamente justificaciones anteriores. Algunas fuentes publican evaluaciones independientes que no coinciden. Mantener ambas, con fecha y criterio.

## Lectura estructural

El esquema CVE JSON oficial contiene metadatos del registro y contenedores de información; CNA/ADP pueden aportar distintos datos. En producción se debe validar la versión de esquema compatible, respetar semánticas de versiones y estados por producto y no tratar cualquier texto JSON como registro auténtico. La firma/identidad de la fuente y el mecanismo de ingestión son cuestiones diferentes del parseo. Los nombres de producto no deben fusionarse solo por similaridad. CPE (Common Platform Enumeration) ayuda a representar plataformas, pero una coincidencia lógica requiere criterios completos, no substring sobre un banner. Una expresión booleana con AND/OR puede depender de una plataforma y otro componente; no reducirla automáticamente a OR.

Para enseñar, el módulo utiliza IDs `LAB-0001` a `LAB-0004`, que no son CVE ni apuntan a productos reales. [registros.py](codigo/registros.py) conserva estado, fuente, momento y formato de CWE. Rechaza IDs CVE reales y fuentes futuras y representa conflictos de estado entre registros de igual fecha. En este modelo el corte y el último evento son suficientes para el ejercicio; un sistema real requiere reconciliación por autoridad y revisión, conservación del historial y política de actualización. Nunca confiar ciegamente en el evento más reciente si la autoridad difiere.

Ejercicio: ¿un aviso rechazado permite cerrar todos los casos? No: evaluar si era duplicado, registrar sustitución y comprobar que la condición local dejó de existir o que fue clasificada erróneamente. ¿Puede existir una vulnerabilidad interna sin CVE? Sí; el proceso de corrección local no depende de recibir ID público.

Referencias R226–R228.
