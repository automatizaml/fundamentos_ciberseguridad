# Lección 1.6 — Ética, alcance y caso integrador

[Anterior](05-marcos-y-gobernanza.md) · [Inicio](README.md) · [Laboratorio A](laboratorios/01A-inventario-riesgos.md)

## 1. Autorización y responsabilidad

Una prueba legítima requiere autorización y límites claros. La organización puede permitir revisar una aplicación y prohibir revisar servicios de terceros, datos reales o entornos compartidos. Una autorización de lectura no implica permiso para hacer cambios, realizar pruebas de carga o acceder a otras cuentas. Los límites deben ser explícitos.

En Chile, la Ley 21.459 regula delitos informáticos, entre ellos situaciones de acceso ilícito. La Ley 21.663 establece un marco de ciberseguridad con instituciones, principios y obligaciones cuyo alcance depende, entre otros elementos, de los sujetos regulados. Estas normas no se sustituyen por una autorización verbal informal ni por declarar que una actividad se hace con fines educativos. Estudiaremos el texto vigente, las condiciones específicas y su aplicación en el módulo 31. Esta lección no pretende emitir una interpretación jurídica para casos concretos.

En el curso, un permiso de práctica nunca autoriza experimentar fuera del laboratorio. Datos sintéticos, máquinas aisladas y procedimientos de recuperación forman parte de la ingeniería de seguridad.

### Reglas de compromiso de un ejercicio

Documenta propietario, activo, objetivo, acciones permitidas y prohibidas, período, criterio de detenerse, manejo de evidencias, canal de contacto y condiciones de restauración. Si hay dudas sobre el alcance, no amplíes las pruebas unilateralmente.

## 2. Seguridad humana y canales de comunicación

Las personas pueden cometer errores, estar sometidas a presión o recibir solicitudes engañosas. La prevención no se limita a advertencias. Diseña procesos con verificación por canales independientes para cambios bancarios o solicitudes sensibles, autenticación adecuada, permisos acotados y facilidades para reportar sin represalias.

Un mensaje sospechoso no se debe reenviar indiscriminadamente ni abrir adjuntos como demostración. Un ejercicio de capacitación utiliza mensajes simulados y acordados, sin capturar contraseñas reales, y evalúa la capacidad de identificar y reportar, no la humillación de empleados.

## 3. Caso práctico: Servicios Andinos Digitales

Empresa ficticia de 40 personas. Implementará un portal para consultar documentos administrativos.

Supuestos del ejercicio:

- Personas usuarias acceden a documentos propios.
- Recursos Humanos prepara y aprueba documentos mediante funciones definidas.
- Un servidor de aplicación consulta datos.
- La base de datos y el almacén de documentos son recursos separados.
- La organización mantiene respaldos y registros de eventos.
- La dirección exige continuidad durante cierres administrativos.

Los documentos contienen únicamente valores inventados, sin nombres, identificadores ni datos reales.

### Algunos escenarios

**A. Divulgación cruzada.** Si la aplicación no verifica la propiedad de un documento, un usuario legítimo podría recibir información de otro. Proponemos autorización por recurso y pruebas de rechazo y acceso positivo.

**B. Alteración no explicada.** Un monto cambia sin autorización registrada. Proponemos controles de permiso, validación, aprobación y registro. El hash puede comprobar si una copia cambia respecto de una referencia confiable; no verifica si ese monto es correcto conforme al negocio.

**C. Interrupción en un cierre.** El portal se encuentra inaccesible debido a una falla. Proponemos respaldos, monitoreo y restauraciones probadas. Un archivo de respaldo por sí solo no repara el servicio.

### Arquitectura objetivo futura

```mermaid
flowchart LR
    U["Estación del laboratorio"] --> GW["Control de red virtual"]
    subgraph APP["Red de aplicación"]
      GW --> WEB["Portal/API ficticio"]
    end
    subgraph DATA["Red de datos"]
      DB["Base de datos sintética"]
      DOC["Documentos ficticios"]
    end
    WEB --> DB
    WEB --> DOC
    WEB --> LOG["Registros de prueba"]
    DB --> BK["Copia de laboratorio"]
```

Será una arquitectura de laboratorio, aislada de sistemas reales. Aún no existe un despliegue multicomponente validado; los dos primeros ejercicios no necesitan máquinas virtuales ni acceso externo.

## 4. De la teoría a la acción

Inicia el laboratorio A, que convierte el caso en inventario, flujos, registro de riesgos y evidencia prevista. Luego el laboratorio B demuestra un mecanismo concreto de integridad.

**Fuentes:** [R02, R06 y R07](../../docs/referencias.md).
