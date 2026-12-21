# 16.01 — Del indicio de una vulnerabilidad a una conclusión verificable

[Índice](README.md)

**Objetivo:** distinguir una observación de una falla comprobada, formular una hipótesis falsable y preservar su límite de validez. Prerrequisitos: módulos 13–15.

## Qué estamos validando

Una vulnerabilidad no se demuestra porque un escáner emite una alerta, un componente tenga un identificador CVE asociado o exista un caso parecido publicado. La afirmación completa contiene, al menos, el objeto evaluado, su identidad y revisión efectiva, una propiedad requerida, condiciones de aplicación, un método autorizado, una observación y una comparación con el resultado esperado. La afirmación es refutable: otro evaluador puede mostrar que el artefacto era distinto, que la propiedad no aplicaba o que el oráculo era incorrecto.

Ejemplo del portal documental ficticio. La propiedad R-01 es que un lector de A no pueda leer un documento de B. No equivale a que los identificadores de B sean desconocidos. En este laboratorio hay dos documentos llamados D-1, uno en cada tenant. La clave lógica es (tenant, id), y un D-2 existe solo en B. La comprobación necesita tanto una denegación para el caso fuera de ámbito como un acceso legítimo que confirme que la funcionalidad no quedó inhabilitada. No se prueban sistemas externos, ni se ejecuta una aplicación deliberadamente vulnerable.

Separar cinco preguntas:

| Etapa | Qué se sabe | Qué no se infiere |
|---|---|---|
| Indicio | aviso, señal o diseño sospechoso | explotación o afectación efectiva |
| Aplicabilidad | artefacto, versión y condición sustentados | impacto observado |
| Contrato | comportamiento esperado por requisito | que el control funcione |
| Observación | salida y efectos en el fixture | alcance fuera de la muestra |
| Retest | comportamiento posterior en condiciones comparables | ausencia de todas las vulnerabilidades |

Un caso positivo de seguridad es, paradójicamente, una acción legítima que debe permitirse, mientras que un caso negativo debe denegarse. En ambos puede pasar la prueba. Si un test exige 404 y obtiene 404, eso no es una falla del test. Si devuelve 404 pero alteró una fila, falla el contrato de integridad aunque el estado superficial coincida.

## Qué evidencia cambia realmente la conclusión

Representemos el ensayo como una función del contexto (C), entrada (x) y estado inicial (s_0):

```text
(C, x, s0) -> (respuesta, s1, eventos)
```

El contrato no compara solo la respuesta. Especifica la relación entre s0 y s1, y exige eventos mínimos cuando corresponda. Una denegación para un lector sin permiso tiene tres invariantes: no revela título ni estado del documento, no modifica filas y deja un evento mínimo según el diseño. Si cualquiera falta, el resultado es una falla parcial de control.

Los requisitos deben ser explícitos antes de observar. Si después de la ejecución se redefine el oráculo para que acepte cualquier salida, la conclusión pierde independencia. Una prueba sobre el resultado de otra prueba, no sobre los datos reales, puede ser útil para validar mecanismos de evaluación pero nunca sustituye una prueba del control.

## Línea de base y limitaciones

El curso usa registros históricos **sintéticos** de fallas como material de análisis y una aplicación corregida ejecutable en memoria. No se afirma haber reproducido un defecto inseguro anterior ni haber remediado infraestructura real. Sí se provocan fallas operativas inocuas, como una excepción antes de confirmar una transacción, para observar recuperación y conservación del estado. El mecanismo se documenta, no se expone como servicio.

Una conclusión de aula se expresa así: «en lab-v2, con F-01, R-01 fue satisfecha por las observaciones registradas en casos C-01 y C-03; se ejecutaron en memoria; no se evaluaron protocolos HTTP, despliegue ni identidad real». Es más útil que un rotundo «la aplicación es segura».

**Consolidación:** define un requisito de confidencialidad y otro de integridad para un SaaS de nómina ficticio, identifica el estado verificable y crea dos casos legítimos y dos denegaciones. No incluyas datos de trabajadores reales.

Referencias: R255 (SSDF), R256 (ASVS), R192 (SP 800-115), módulo 15.
