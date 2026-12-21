# 33. APT/dpkg, cadenas de confianza, versiones y backports

[Índice](README.md) · [Anterior](32-apparmor.md) · [Siguiente](34-parches.md)

### De repositorio a paquete instalado

En Debian/Ubuntu, APT usa metadata de repositorios y firmas de Release/InRelease bajo claves confiables; hashes de índices y paquetes vinculan contenido. No equivale a revisar cada línea de software, y agregar repositorio/clave otorga confianza a una fuente; gestionar origen, suites compatibles, Signed-By/keyring específico y prioridad. No usar instalaciones desde scripts sin revisar firma/versiones; evitar repositorios obsoletos o desconocidos, no desactivar verificación de firma para solucionar error. apt update actualiza metadata y requiere red/cambia cache, no es consulta estática; no se ejecuta. apt upgrade o full-upgrade cambian paquetes (este último puede modificar dependencias/remover paquetes según caso), no ejecutar sin revisión y ventana. dpkg consulta estado/compare-versions distinta función. Kernel/distribución soportada y canal de seguridad importan.

Versiones Debian tienen epoch:upstream-debian_revision. Comparar lexical string es error: epoch domina, tilde ordena antes de versión final, revisión distro importa. Backport puede corregir CVE manteniendo versión upstream aparente; consultar aviso del proveedor y release/flavour, no inferir vulnerabilidad sólo por número. Programa versiones.py llama dpkg --compare-versions sobre seis strings ficticios permitidos: 1:2.0-1 >= 2.0-3 true, 1.0~rc1 >= 1.0 false, 1.0-2+deb13u1 >= 1.0-2 true, igualdad true. Códigos 0 verdadero, 1 falso, otros error. No consulta inventario de host ni instala paquetes.

### Operación

Inventario de OS/repo soportado, paquetes críticos, avisos USN/Debian, CVE/ámbito/backport, estado instalado, impacto, ventana, backup, rollback, reinicio y retest. Un CVE del kernel puede requerir nuevo kernel arrancado; instalar paquete no cambia kernel en ejecución. Servicios pueden seguir usando bibliotecas mapeadas anteriores hasta reinicio según runtime. En contenedor hay imágenes/paquetes propios y kernel host; actualiza/recrea imagen en canal controlado y verifica. No asumir que apt update de host corrige containers. Revisa dependencias y cambios de API. Seguridad de supply chain y CI módulos 15/17/22.

**Pregunta:** número upstream igual antes/después pero distro revision aumenta. ¿Se corrigió? Posible backport; confirmar aviso oficial y paquete aplicable, no sólo comparar texto.

## Práctica y comprobación

Realiza el [laboratorio 29](laboratorios/29-versiones.md) con [código original](codigo/versiones.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R493, R494, R495 en [referencias](../../docs/referencias.md).
