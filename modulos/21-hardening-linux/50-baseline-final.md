# 50. Baseline operativo, excepciones y evaluación de madurez

[Índice](README.md) · [Anterior](49-metodo-cambio.md) · [Siguiente](51-integrador.md)

Una baseline no es una lista universal de opciones. Debe responder al propósito del host y nivel de exposición, incluyendo diferencias de distribución, versión, función y entorno. Un servidor de backup no tiene los mismos puertos que un proxy ni el mismo presupuesto de recursos que un indexador. Registra reglas obligatorias, recomendadas y no aplicables con razón. Las referencias CIS son puntos de comparación; no se afirma que este módulo sea auditoría CIS ni reproduce su contenido. Clasifica cada control por estado esperado, evidencia requerida, frecuencia, responsable y procedimiento.

```text
REQUERIDO -> prueba adecuada -> COINCIDE / REVISAR / NO_OBSERVADO
                                              |
                                       excepción temporal aprobada
                                              |
                                      retest y cierre explícito
```

La baseline de aula evalúa cinco controles declarativos: SSH root, contraseña SSH, usuario de aplicación, restore y auditoría. Una observación faltante no pasa: NO_OBSERVADO. Una discrepancia no se interpreta automáticamente como vulnerabilidad explotada; exige revisar contexto. El programa no lee el host. Una baseline verdadera incluye evidencia efectiva además de configuración, comparación temporal, pruebas de rechazo y rastreabilidad. Para una VM de staging documenta, por ejemplo, una política de administración, cuenta de emergencia, dos interfaces, expected binding y roles. Comprueba política IPv4/IPv6, pruebas del servicio y logs.

Si tienes 20 controles requeridos, 14 coinciden, 3 fallan y 3 no se observan, cobertura es 17/20=85%; proporción verificada satisfactoria sobre total 14/20=70%, y éxito condicionado a observados 14/17≈82,4%. No presentes la última como cumplimiento global. La ausencia de evidencia no mejora la métrica. El control que previene pérdida de acceso o datos puede bloquear sin importar un alto porcentaje.

## Práctica y comprobación

Realiza el [laboratorio 01](laboratorios/01-baseline.md) con [código original](codigo/baseline.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R436, R437, R495 en [referencias](../../docs/referencias.md).
