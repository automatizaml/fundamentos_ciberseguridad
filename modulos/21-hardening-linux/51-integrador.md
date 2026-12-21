# 51. Proyecto integrador: expediente de hardening reproducible

[Índice](README.md) · [Anterior](50-baseline-final.md)

El examen final une decisiones, evidencia y límites. En una máquina de laboratorio sin datos reales diseña un VPS con servicio web y almacenamiento ficticio. Define inventario, amenaza, plano de administración, sujetos/objetos, política de permisos, sandbox, presupuesto de recursos, actualización y recuperación. Para cada control formula oráculo positivo (la operación legítima funciona) y negativo (rechazo de operación no prevista). La evidencia debe identificar herramienta, versión, fecha, fixture, retorno, alcance y limitación.

```text
fase 1: diseño -> fase 2: prueba propia/local -> fase 3: staging autorizado
              -> fase 4: revisión de propietario -> cambio controlado y retest
```

El programa integrador ejecuta 23 comprobaciones locales, algunas con mecanismos reales Linux y otras con reglas declarativas de aula; marca otras 15 como NO_EJECUTADO. No infiere que una prueba de `ssh -G` equivalga a configuración de servidor ni que `systemd-analyze verify` implique sandbox operativo. Los 23 son condiciones diferentes, no 23 controles de un host endurecido. El gate queda PENDIENTE aun cuando los 23 pasen; ninguna excepción se acepta de manera automática. Los anexos indican qué tendría que verificarse en una VM expresamente autorizada, con consola y una restauración ensayada.

**Entregable:** diagrama, matriz de exposición, permisos, controles de unidad, pruebas positivas/negativas, métricas, registro de cambio, informe de restauración, riesgos remanentes, expediente con versiones, resultados y responsables. Revisa que no haya secretos ni datos de clientes en documentación. El proyecto concluye con un plan de mejora, no una declaración de que tu VPS está protegido. El módulo 22 ampliará Docker, namespaces, cgroups y supply chain.

## Práctica y comprobación

Realiza el [laboratorio 38](laboratorios/38-integrador.md) con [código original](codigo/integrador.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R436, R437, R513, R514 en [referencias](../../docs/referencias.md).
