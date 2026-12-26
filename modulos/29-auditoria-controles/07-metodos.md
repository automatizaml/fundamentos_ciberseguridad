# 07. Examinar, entrevistar y probar

[Índice](README.md)

**Objetivo: comprender alcance y profundidad de métodos de evaluación.**

## Desarrollo

53A distingue examinar (documentos, configuración, registros), entrevistar (preguntar y validar conocimiento/proceso) y probar (ejercitar mecanismo bajo condiciones definidas). Un método no es superior universalmente: política y diseño se examinan, responsables se entrevistan, funcionamiento se prueba. Triangular evidencia independiente. La entrevista aporta contexto, no prueba por sí sola cumplimiento técnico. 

Ejemplo: backups. Examinar catálogo y retención; entrevistar owner de recuperación sobre acceso desde dominio separado; probar restore de snapshot a destino de aula y consultar filas, ACL y función. Si sólo existe screenshot job exitoso, no afirmar recuperabilidad. Para roles, examinar grants/DFD, entrevistar administración de altas/bajas, probar tenant positivo y cruzado negativo. Si test real requiere sistema no incluido, marcar NOT_RUN, no sustituir por un modelo y declararlo nativo.

Definir profundidad (qué aspectos examinar y rigor), cobertura (población y muestra), evidencia mínima, periodo y método antes de ejecutar. Un criterio puede requerir varias determinaciones; conservar estado individual. No utilizar entrevista para justificar fallo de test directo, investigar contradicción.

## Práctica y referencias

Ejercicio: tabla método / evidencia / limitación / qué falta para control tenant o backup. Referencia NIST SP 800-53A Rev 5.

[Fuentes oficiales](referencia/fuentes.md).
