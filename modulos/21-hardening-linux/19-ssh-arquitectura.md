# 19. SSH protocolo, host key, autenticación y canales

[Índice](README.md) · [Anterior](18-pam.md) · [Siguiente](20-ssh-llaves.md)

### Flujo de confianza

SSH establece canal cifrado e íntegro tras negociar algoritmo y realizar intercambio de claves autenticado por host key del servidor, luego autentica usuario según métodos autorizados y abre canales (shell/exec/SFTP/forwarding según política). Host key prueba identidad del servidor al cliente si la clave/fingerprint se confía; llave de usuario prueba posesión al servidor. No confundir ambas ni aceptar host key desconocida por comodidad. El cliente mantiene known_hosts y puede usar host certificates según arquitectura; verificar fingerprint vía canal independiente confiable (consola proveedor, administrador o configuración/CA confiable), no copiar clave que muestra conexión sin verificar. Cambio por reinstalación/rotación requiere procedimiento; cambio inesperado se trata como incidente/identidad dudosa, no borrar known_hosts indiscriminadamente.

```mermaid
sequenceDiagram
 participant C as Cliente
 participant S as SSH server
 C->>S: Inicio de transporte y negociación
 S-->>C: Autenticación del host en intercambio
 C->>C: Confirmar confianza host key
 C->>S: Autenticación de usuario según política
 S->>S: Verificar llave y cuenta, permisos
 C<<->>S: Canal cifrado con operaciones autorizadas
```

SSH no cifra información almacenada en los extremos; el proceso remoto puede acceder a todo lo que su cuenta permite. Public key auth usa firma ligada al intercambio/protocolo; privada no se transmite. Si clave se compromete, revocar pública/autorización y sesiones relevantes, investigar. SSH agent mantiene llaves o acceso a firma local para comodidad; agent forwarding permite que entorno remoto solicite operaciones de firma dentro de restricciones, por eso deshabilitar cuando no necesario. Port forwarding, X11, tunneling pueden ampliar acceso de red; restringir según función, no desactivar sin revisar necesidades.

### Práctica criptográfica

SSH_claves.py genera Ed25519 efímera en directorio propio con ssh-keygen nativo, consulta fingerprint SHA256 de pública y verifica forma de privada 0600. No imprime fingerprint/bytes de clave, elimina ambas. Passphrase vacía es exclusiva de fixture efímero no usado en autenticación; para claves humanas reales protege privada con passphrase/gestor/autenticador y política de recuperación. No abre socket ni configura authorized_keys. El algoritmo y tamaño dependen de política/compatibilidad FIPS y versión. Usar defaults modernos y perfil de proveedor; no configurar algoritmos manualmente a partir de ejemplos antiguos.

**Pregunta:** usuario tiene private key correcta pero host key cambió. No continuar hasta verificar identidad del host mediante canal confiable; la key de usuario no autentica servidor.

## Práctica y comprobación

Realiza el [laboratorio 18](laboratorios/18-ssh_claves.md) con [código original](codigo/ssh_claves.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R472, R473, R474 en [referencias](../../docs/referencias.md).
