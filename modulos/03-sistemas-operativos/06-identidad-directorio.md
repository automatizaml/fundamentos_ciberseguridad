# 3.6 — Identidad local y directorios empresariales

[Índice](README.md) · [Anterior](05-seguridad-windows.md) · [Siguiente](07-servicios-y-log.md)

**Objetivo:** explicar qué centraliza un directorio, su dependencia de DNS y confianza, y diseñar grupos de mínimo privilegio.

## Del usuario local al dominio

Una cuenta local pertenece a una máquina. Una organización con muchos equipos necesita ciclo de vida de identidades, grupos, autenticación y configuración coherentes. Active Directory Domain Services (AD DS) integra un directorio distribuido, dominios, controladores de dominio, replicación y servicios asociados. No es sinónimo de Microsoft Entra ID: son servicios de identidad con modelos y operaciones diferentes, aunque pueden integrarse.

Un bosque de AD DS contiene uno o más dominios con relaciones de confianza y esquema compartidos según su arquitectura. Las unidades organizativas (OU) permiten organizar objetos, delegar administración y vincular políticas; no son fronteras de seguridad equivalentes a bosques. Un grupo permite asignar derechos a conjuntos de entidades; una OU organiza/delega y facilita políticas. El nombre amigable del grupo no asegura qué derechos tiene.

DNS permite a los equipos localizar servicios de dominio mediante sus registros. El tiempo también importa: protocolos de autenticación como Kerberos manejan tickets con vigencia y tolerancias temporales según configuración. Una falla de resolución o sincronización puede parecer fallo de credenciales; revisa evidencias antes de modificar cuentas.

## Kerberos: visión conceptual

Un usuario autenticado obtiene un ticket para solicitar acceso a servicios; para usar un servicio concreto obtiene un ticket de servicio según el protocolo y configuración. El servicio usa los mecanismos correspondientes para verificar esa identidad; todavía debe aplicar autorización sobre los recursos. No es necesario distribuir la contraseña a cada aplicación. Los controladores y sus claves son infraestructura altamente sensible y deben protegerse.

```mermaid
flowchart LR
    U[Cliente autorizado] --> A[Servicio de autenticación del dominio]
    A --> U
    U --> T[Servicio de tickets]
    T --> U
    U --> S[Servicio de negocio]
    S --> R[Control de autorización del recurso]
```

Es un esquema de funciones y no una traza de protocolo. Kerberos, otros mecanismos de autenticación y compatibilidad se estudiarán con mayor profundidad en las unidades de redes y aplicaciones. No usamos tickets reales ni credenciales en este módulo.

## Políticas y ciclo de vida

Group Policy permite definir configuraciones de equipos y usuarios según su ámbito, filtros y precedencia. La política configurada en el directorio no es automáticamente evidencia de política aplicada: hay que observar el resultado, versiones, inclusión, tiempo y conectividad. Una GPO mal concebida puede afectar gran cantidad de puestos; ensayar en una OU de laboratorio, revisar cambios y obtener aprobación es esencial.

Diseña el acceso por roles de negocio con identidades separadas para administración. Ejemplo ficticio: grupo GG_RRHH_Consulta reúne usuarios de RRHH; un grupo de recurso permite lectura sobre carpeta autorizada. La asignación se revisa cuando alguien cambia de rol o termina su relación laboral. Separar cuentas de servicio y cuentas humanas facilita revocación y auditoría.

## Ejercicio de diseño sin directorio

SAD tiene responsables de nómina, analistas BI y soporte TI. Define:

1. Recursos (archivos de nómina, vistas anonimizadas, servicios).
2. Grupos y responsables de aprobación.
3. Quién lee, escribe y administra cada recurso; quién no debe.
4. Controles al incorporar, cambiar y retirar una persona.
5. Evidencia de acceso permitido y denegado, sin almacenar nombres reales.

| Identidad de prueba | Nómina original | BI agregado | Administración técnica |
|---|---|---|---|
| nómina_demo | lectura/escritura autorizada | lectura | no |
| analista_demo | no | lectura | no |
| soporte_demo | no habitual | no habitual | tarea aprobada |

La tabla pide pruebas de negocio, no una orden para otorgar permisos. La administración técnica puede requerir acceso excepcional controlado a datos; el diseño debe incluir trazabilidad, justificación y aprobación de esos casos.

**Fuentes:** R23, R26 y R25.
