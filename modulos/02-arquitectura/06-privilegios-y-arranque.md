# Lección 2.6 — Privilegios, firmware y cadena de arranque

[Anterior](05-almacenamiento.md) · [Inicio](README.md) · [Laboratorios](laboratorios/02A-bytes.md)

## 1. Privilegio del procesador frente a privilegio de aplicación

Un proceso de usuario no debería poder cambiar arbitrariamente la configuración del hardware o las tablas de traducción del kernel. El procesador dispone de modos o niveles de privilegio, según la ISA. En x86-64 se describen mecanismos de protección con niveles, habitualmente los sistemas operativos utilizan kernel en ring 0 y aplicaciones en ring 3. En AArch64 se usan niveles de excepción: EL0 suele asociarse a aplicaciones, EL1 al sistema operativo y EL2/EL3 a funciones como virtualización o monitor seguro cuando están implementadas.

No hay correspondencia uno a uno entre un usuario administrador de aplicación y un contexto privilegiado de CPU. Una persona puede tener privilegios administrativos en el portal, mientras el portal ejecuta buena parte de su código en modo usuario. Por otro lado, controladores y kernel se ejecutan con permisos especiales incluso si no tienen relación con la administración de documentos.

Las aplicaciones solicitan servicios privilegiados mediante mecanismos definidos, como llamadas al sistema, y el kernel decide si acepta la operación de acuerdo con identidades, permisos y recursos. Un proceso puede pedir abrir un archivo sin operar directamente el controlador de disco.

```mermaid
flowchart TB
    U["Programa en modo usuario"]
    SY["Solicitud al sistema"]
    K["Kernel: valida y realiza operación"]
    H["Hardware / controladores"]
    U --> SY --> K --> H
    K -->|Resultado o error| U
```

El dibujo simplifica el cambio controlado de contexto. No representa todos los caminos de ejecución ni afirma que cada solicitud resulte en acceso a hardware.

## 2. Arranque: ¿de dónde sale la primera instrucción?

Al energizarse o reiniciarse, la plataforma inicia procedimientos definidos por hardware y firmware. El firmware configura partes de la máquina y prepara el entorno para transferir control a componentes siguientes, por ejemplo un cargador del sistema operativo. El orden, responsabilidades y verificación dependen de la plataforma.

El firmware merece atención porque opera antes de que estén disponibles muchas herramientas de seguridad del sistema operativo y puede intervenir en la cadena de confianza.

```mermaid
flowchart LR
    H["Estado inicial de plataforma"] --> F["Firmware"]
    F --> B["Cargador"]
    B --> K["Kernel"]
    K --> S["Servicios y aplicaciones"]
```

Cada flecha representa transferencia de control, no implica verificación criptográfica automática. En una cadena de arranque verificado, componentes concretos comprueban condiciones de autenticidad/integridad de los siguientes, mediante políticas y raíces de confianza. La seguridad depende de cómo se protegen claves, mecanismos de actualización, revocación y recuperación.

La función denominada Secure Boot en plataformas UEFI no cifra el disco, no verifica cada documento del usuario ni asegura que todos los programas posteriormente ejecutados sean correctos. Tampoco es idéntica al arranque medido: este último registra mediciones para uso en evaluación o atestación según la arquitectura y el diseño. Una raíz de confianza es un punto del que dependen garantías posteriores; su seguridad no debe darse por supuesta si hay una vulnerabilidad.

## 3. Resiliencia del firmware

NIST SP 800-193 propone evaluar mecanismos de protección contra cambios no autorizados, detección de cambios y recuperación segura. Esta perspectiva evita reducir el problema a «tener arranque seguro activado». Una plataforma debe poder actualizarse de forma controlada y recuperarse ante fallos o daños, con procedimientos del fabricante y política de la organización.

Esta unidad no modifica firmware, particiones de arranque ni configuraciones de seguridad de equipos. Antes de cualquier intervención real, revisa documentación del fabricante, respaldos, claves de recuperación, compatibilidad y autorización. Los temas de hardening se estudiarán con entornos aislados y guías específicas.

## 4. Qué podemos observar sin privilegios

Un programa puede consultar metadatos del entorno donde se ejecuta: arquitectura reportada, tamaño del puntero de su proceso, versión de Python, orden nativo de bytes y su propio PID. No es lo mismo que conocer todos los detalles físicos de una CPU, la configuración de firmware o el aislamiento real del host. Dentro de una máquina virtual o contenedor, las propiedades reportadas pueden corresponder al entorno presentado al proceso.

En [02-E](laboratorios/02E-perfil-local.md) observarás únicamente metadatos locales del intérprete y su propio proceso. No requiere consultar equipos vecinos ni inspeccionar memoria ajena.

## 5. Conexiones con la seguridad del portal

El capítulo 1 distinguió autorización por documento e integridad de archivos. Este capítulo explica capas inferiores que ayudan a aplicar aislamiento. La gestión de memoria permite delimitar el espacio de un proceso; los niveles de privilegio restrigen operaciones sensibles; el almacenamiento debe entregar datos consistentes; la cadena de arranque establece condiciones iniciales. Ninguna reemplaza la regla comercial de quién puede leer un documento.

**Fuentes:** [R09, R10 y R14](../../docs/referencias.md).
