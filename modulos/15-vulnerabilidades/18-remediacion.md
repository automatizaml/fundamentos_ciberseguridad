# 15.18 — Ingeniería del parche: cambio, continuidad y retest

[Volver al módulo](README.md) · [Laboratorio O](laboratorios/O-remediacion.md)

**Objetivos.** Diseñar una corrección con evidencias, distinguir artefacto actualizado de runtime y confirmar propiedades sin ejecución ofensiva.

La gestión de actualizaciones es mantenimiento preventivo tecnológico. Un parche descargado, incluso firmado por proveedor, puede no estar instalado; una instalación exitosa puede no estar activa; una instancia actualizada puede coexistir con réplicas antiguas. Cada transición debe dejar evidencia. No confundir "ticket cerrado" con control restaurado.

```mermaid
flowchart LR
 A[Aviso aplicable] --> B[Cambio propuesto]
 B --> C[Aprobación y plan de reversión]
 C --> D[Build e integración de prueba]
 D --> E[Despliegue autorizado]
 E --> F[Verificar runtime y regresión]
 F --> G{Criterios satisfechos?}
 G -->|Sí| H[Propuesta de cierre y revisión]
 G -->|No| I[Revisar o activar plan de reversión]
```

Cada paso es de gestión documental en el aula, no un comando ejecutado en producción. La propuesta debe definir versión/build a corregir, objetivo sustentado por aviso, últimos respaldos y prueba de restauración, impacto de dependencias, plan de continuidad, ventana, responsables y criterios de abortar/revertir. En una BD PostgreSQL, actualizaciones menores de una rama y upgrades mayores tienen procedimientos distintos; confirmar documentación de la versión, extensiones, replicación, compatibilidad de driver, tiempos de backup/restore y cambio de esquema. No usar comandos genéricos de actualización de BD ni reemplazar una instancia sin revisión.

En Docker reconstruir con dependencia corregida, producir nueva identidad de imagen y evidencia de composición, realizar pruebas en entorno aislado, luego desplegar de acuerdo con proceso aprobado. Verificación: inventario de runtime y digest, salud de API/worker autorizada, migraciones, integraciones, regresión de permisos, consistencia de datos y métricas. En Linux, relacionar estado de paquetes, proceso/kernel activo y revisión. No listar secretos ni archivos completos de configuración; conservar evidencia mínima. Si hay un parque de instancias, verificar universo y casos no observados antes de afirmar que todo está corregido.

## Retest con oráculos

La prueba de control debe establecer una propiedad sin provocar daño. Para autorización multitenant, ejecutar matriz de decisiones sobre datos ficticios comparando C/B1 y C/B2 en alcance equivalente. Para parser, comprobar límites positivos/negativos y no introducir errores de memoria. Para vulnerabilidad de paquete, verificar versión exacta del aviso de proveedor y runtime más prueba de regresión aplicable. No reaplicar una prueba contra un activo cuya autorización no cubra nuevo build/horario; si alcance distinto, no afirmar comparación equivalente. Si el cambio corrige una vulnerabilidad pero introduce indisponibilidad, la decisión de negocio no es automática.

El [programa remediacion.py](codigo/remediacion.py) compara casos, build anterior/nuevo, autorización, identificadores de evidencia y plan de rollback. Requiere que retest del build nuevo tenga versión corregida, runtime verificado, alcance igual y regresión positiva. Retorna `cierre_propuesto`, no cierre administrativo ni permiso. Las fechas representan corte de retest, no verificador de autenticidad o procedimiento de despliegue. Para otras formas de corrección (configuración, mitigación o eliminación sin nuevo build) se necesita un contrato de cambio alternativo; este modelo solo enseña sustitución de artefacto.

## Excepciones y continuidad

Si no existe corrección o es incompatible, documentar alternativa temporal según proveedor, propietario de riesgo, capacidad de recuperar operación y evidencia compensatoria. La excepción expira, no se renueva silenciosamente. Si se revierte a edición anterior, reabrir el caso y revisar exposición autorizada. Los modelos del curso no ejecutan instalación, reinicio, despliegue ni rollback.

Ejercicio O: quita verificación runtime sin modificar versión corregida y explica por qué cierre queda pendiente. Cambia build de retest o alcance y observa no comparable; quita autorización de cambio. Completa plantilla de retest y conserva evidencia. Referencias R251–R252.
