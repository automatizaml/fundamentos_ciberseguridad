# 43. Persistencia, rotación, capacidad de disco y telemetría remota

[Índice](README.md) · [Anterior](42-observabilidad.md) · [Siguiente](44-administracion-vps.md)

La rotación de logs escritos a archivo y la administración del journal son mecanismos distintos. Un daemon que tiene un descriptor abierto puede seguir escribiendo sobre el inode anterior después de un rename; exige un procedimiento de reapertura soportado por el servicio. `copytruncate` tiene una ventana de posible pérdida y no debe instalarse indiscriminadamente. Un archivo eliminado pero abierto consume espacio hasta cerrar su última referencia; comparar df y du ayuda a formular hipótesis, no autoriza matar procesos.

Dimensiona discos con tasa, retención, compresión medida y reserva: 3 GB/día sin compresión por 14 días requieren 42 GB más sobrecarga y margen; si la misma partición aloja DB y WAL, asigna presupuestos separados y alerta antes de saturar. Los inodos pueden agotarse aun con bytes libres. Los temporales privados deben tener política de vida, tamaños y recuento. Un filesystem lleno puede causar pérdida de evidencias y fallas en autenticación, así como impedir backups. No borres registros para recuperar capacidad sin autorización y preservación requerida.

El envío remoto autenticado y supervisado reduce dependencia de un solo host, pero debe tratar pérdida de red, reintentos, colas, duplicados, expiración, cifrado y controles de acceso. No habilites recolección indiscriminada de contenidos, cabeceras o tokens. Clasifica las fuentes y limita la lectura; métricas agregadas y eventos proyectados pueden bastar para el objetivo. En un SaaS chileno con documentos laborales o firmas, minimiza datos personales y define retención y destino en función de obligaciones y contrato; no se afirma aquí una retención legal específica.

## Práctica y comprobación

Realiza el [laboratorio 31](laboratorios/31-journal.md) con [código original](codigo/journal.py). Antes de ejecutar, predice los campos de salida, qué afirmación se demuestra y qué observación se necesitaría en una VM. Registra también el negativo del test asociado. No uses archivos, configuraciones ni servidores ajenos.

**Lecturas primarias:** R498, R502, R504, R515 en [referencias](../../docs/referencias.md).
