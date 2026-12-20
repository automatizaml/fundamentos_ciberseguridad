# 16. Diseño integrado para SaaS: confianza por enlace, identidad y operación

Caso ficticio inspirado en un SaaS multitenant de documentos, firma y RAG. Hay un edge sobre VPS Linux, aplicaciones Python, almacenamiento Postgres y trabajos asíncronos. La pregunta no es únicamente qué certificado colocar en el proxy, sino qué afirmaciones de identidad necesita cada componente, quién puede emitirlas, cómo se limitan permisos y cómo se mantiene continuidad cuando falla una CA o renovación. No se modifica ninguna infraestructura real.

```mermaid
flowchart LR
 U["Usuario"] -->|"TLS: CA pública, SAN del edge"| E["Nginx / edge"]
 E -->|"TLS: CA interna + identidad de API"| A["API"]
 A -->|"mTLS opcional por servicio"| W["Worker documental"]
 A -->|"TLS verificado + credencial DB"| D["Postgres (RLS)"]
 W -->|"Canal verificado, identidad propia"| R["Motor RAG"]
 C["CA interna protegida"] -. "emisión acotada" .-> A
 C -. "emisión acotada" .-> W
 M["Inventario y métricas"] -. "estado, no secretos" .-> E
 M -. "estado, no secretos" .-> A
```

## Matriz de enlaces y confianza

| Enlace | Verificación requerida | No queda acreditado por TLS |
|---|---|---|
| Usuario→edge | CA pública aceptada, SAN exacto, versión/política | Identidad de usuario, consentimiento ni firma |
| Edge→API | CA interna explícita, nombre de API, opcional identidad del edge | Permiso para leer documento |
| API→worker | Identidades separadas y autorización de tarea | Tenant ni integridad de negocio |
| API→DB | TLS con verificación de destino y credenciales DB mínimas | Aislamiento por fila automáticamente |
| Worker→RAG | Servicio identificado, permisos por tenant/documento | Que cada fragmento sea autorizado |

El traspaso TLS no ofrece cifrado extremo a extremo si se descifra en edge y se vuelve a cifrar al backend. Si objetivo fuese ocultar contenido al edge, necesitarías arquitectura de cifrado de aplicación extremo a extremo y modelo operativo distinto. Para firmas electrónicas, la autenticación TLS del sitio no demuestra que una persona específica firmó determinado documento con consentimiento ni equivale a firma electrónica avanzada. El módulo 12 trata firmas y evidencia, no se deduce cumplimiento por candado.

## Diseño de PKI interna

Mantener ancla raíz fuera de procesos web y proteger clave mediante custodia adecuada a impacto; separar CA intermedia de emisión de runtime. Definir perfiles: servidor SAN/EKU serverAuth, cliente SAN URI/EKU clientAuth, validez y reglas de emisión, restricciones de nombres, auditoría y aprobación. Acotar credenciales de automatización, no permitir solicitud arbitraria de CA=true ni SAN de otro servicio; probar CSR ajena. Identificar cómo se provisiona confianza por proceso/imagen, evitando instalar raíz de laboratorio globalmente. Si se renueva ancla, distribuir confianza nueva por canal autenticado antes de emitir nuevas cadenas, gestionar ventana de coexistencia y quitar vieja cuando todos los consumidores migraron. No borrar ancla vieja abruptamente en toda flota sin ensayar.

Una CA privada da control sobre emisión, no confianza pública automática. Para clientes externos, CA pública y política de navegador; para workloads, CA interna con política y distribución controlada. Certificados de uso operativo pueden ser cortos para reducir ventana de exposición si el renovador y monitoreo son confiables. Claves privadas no se sincronizan a repositorios, imágenes, logs, documentos ni RAG. No tratar un almacenamiento cifrado en servidor comprometido como garantía contra proceso con acceso a clave. En RAG, no cargar secretos ni artefactos de administración de PKI al índice.

## Runbook: certificados y riesgo de tenant

1. Registrar incidente: servicio, nombre, huella, serial, hora UTC, observador y alcance, sin secretos.
2. Identificar capa: DNS/TCP, negociación, ruta/nombre, revocación, aplicación.
3. Si certificado vencido, renovar con nueva clave según política, validar cadena/nombre, desplegar y comprobar conexión fresca. Evitar deshabilitar verificación.
4. Si se sospecha pérdida de clave, aislar endpoint, conservar evidencia, retirar permiso del principal según impacto, rotar clave, emitir reemplazo, revocar anterior y revisar accesos. Definir comunicación y continuidad.
5. Prueba positiva y negativas: cadena esperada; otra raíz, nombre distinto, cliente ausente, cliente B en tenant A, operación disallowed. Registrar de forma diferenciada error TLS vs 403.
6. Simular rollback con material no comprometido, observar estado en cada réplica y cerrar con causa raíz y acción preventiva.

## Proyecto integrador de unidad

Diseña arquitectura para portal documental llamado portal.test: hoja y CA de laboratorio, validación real de hostname, HTTPS local, mTLS entre componentes simulado en memoria, política de tenant y decisión de revocación. Entrega diagrama de confianza, inventario, matriz de roles, casos positivos y negativos, pruebas J/K/O y runbook. Explica específicamente qué no se ha desplegado: red de VPS, proxy, gestión de CA productiva, ACME, CT/OCSP online, servicio OAuth, RLS real, emisión pública. Propón pruebas futuras en un staging autorizado y criterios para no aprobar puesta en marcha si faltan controles.

Completa [evaluación](evaluacion.md) antes de consultar [soluciones](soluciones.md). [Glosario](glosario.md) y [recetas](anexos/E-recetas.md) permiten repasar. El siguiente módulo, 12, profundizará en firmas digitales/electrónicas y criptografía postcuántica.
