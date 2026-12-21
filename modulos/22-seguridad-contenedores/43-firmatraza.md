# 43. Caso Firmatraza: arquitectura por servicios, firma y evidencia

[Índice](README.md) · [Anterior](42-orquestacion.md) · [Siguiente](44-deepquery.md)

**Objetivo observable:** explicar el mecanismo y sus límites; cruza service, kind, source y mode con cuatro reglas de uso previstas.

Arquitectura propuesta (no se inspeccionó el proyecto):
~~~text
Internet HTTPS -> proxy (front)
                    |
                   API (front/datos/jobs)
                     -> pg-firma (datos)
                     -> cola interna (jobs)
                          -> worker-firma -> docs
                           -> correo (egreso autorizado)
custodia/backup -> DB + docs + eventos, dominio separado
CI publica D -> verificador -> VM autorizada
~~~
Proxy necesita TLS propio y ruta upstream, no todos los documentos ni credenciales DB. API y worker ejecutan usuarios dedicados, config sólo lectura, estado explícito; parser de PDF no confiable aislado y con límites, evalúa VM separada por riesgo. Firma electrónica simple de negocio y firma criptográfica de imagen cumplen funciones diferentes; no almacenar llave de firma de documento o tokens de correo en imagen. La API autoriza por tenant/documento antes de operación; worker procesa job identificado e idempotente y registra versión, hash, evento y resultado. Un contenedor aislado no garantiza validez de firma o cumplimiento legal.

Si se prevén 1000 firmas diarias, promedio ~0,012/s distribuido 24h, no dimensionar por ese promedio: picos, tamaños de PDF, colas, firma/correo y tiempo de retención determinan memoria/IO. Ejemplo ficticio pico 20 solicitudes concurrentes × 5 MiB de carga = 100 MiB solo buffers, multiplicado por copias de aplicación; medir peak y reservar. Define cuota por documento y tenant, límite job, rate, timeout, capacidad y métricas de errores (sin contenido). Backup vincula DB+archivos/evidencia por punto consistente; restore aislado sin enviar notificaciones reales. Negativos de staging: documento ajeno rechazado, contenedor API no escribe código, DB no publicada, worker recibe sólo secreto necesario, restore inválido no se acepta. El código de volumen y backup enseña contratos; no valida Firmatraza actual.

## Consolidación práctica

Realiza el [laboratorio 14](laboratorios/14-volumen.md) con [código original](codigo/volumen.py). API con docs rw o bind de host se rechaza; worker sí escribe docs; no monta. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R517, R546, R570, en [referencias](../../docs/referencias.md).
