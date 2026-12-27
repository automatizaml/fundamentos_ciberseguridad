# 06 · Responsable, mandatario o encargado: el mapa de roles por actividad

**Objetivo:** identificar quién decide, quién ejecuta y cuándo una misma organización cambia de rol.

En la futura Ley 19.628 reformada, el responsable determina finalidades y medios del tratamiento; el mandatario o encargado trata por cuenta del responsable según encargo e instrucciones. La versión actual utiliza conceptos de responsable del registro o banco y transmisión, y debe leerse en sus propios términos. Para arquitectura se adopta desde ahora una tabla de roles de diseño que no prejuzga calificación jurídica.

Supongamos una plataforma de firma «Docs Aula». Cliente empleador carga contrato y define destinatario, tipo de documento, propósito y política de retención; la plataforma presta servicio por encargo. Por separado, la plataforma define facturación, cuentas de sus propios clientes, relaciones laborales internas y seguridad de su servicio. Estos tratamientos pueden convertirla en responsable de esas finalidades propias. No se resuelve diciendo «somos encargados para todo». Dos partes podrían determinar aspectos conjuntamente; requiere análisis de hechos y norma aplicable.

~~~mermaid
flowchart LR
 T[Titular: trabajador] --> R[Empleador: determina finalidad laboral]
 R -->|instrucción y contrato| E[Plataforma: tratamiento encargado]
 E -->|subencargo autorizado| S[Proveedor almacenamiento / correo]
 E --> F[Finalidad propia: facturación y administración]
~~~

En el art. 15 bis futuro, el tercero debe actuar según instrucción, sin reutilizar datos para objeto distinto ni ceder/entregar fuera de autorización específica. Si se aparta de ello, la norma contempla consecuencias de responsabilidad. No es suficiente que términos del SaaS se autodenominen «encargado». 

## Matriz de roles

| Actividad | Decide | Opera | Evidencia |
|---|---|---|---|
| firma contrato | empleador | plataforma | encargo y eventos |
| pago suscripción | plataforma | proveedor pago | finalidad propia/contrato |
| soporte | depende de alcance | operador autorizado | ticket, acceso temporal |
| marketing | quien decide campaña | proveedor de envío | licitud y preferencias |
| telemetría | depende de finalidad | proveedor monitoreo | datos minimizados y contrato |

Separa quién atiende derechos, quién notifica y a quién, quién decide retención, quién controla subproveedores y quién coordina incidentes. Si un trabajador solicita supresión al SaaS, este no debe borrar unilateralmente expediente bajo instrucciones y obligaciones de cliente; derivar/canalizar y colaborar, sin obstaculizar derechos propios. Si el SaaS mantiene perfil de facturación propio, atiende esa parte.

**Práctica:** [L04](laboratorios/L04-roles.md) valida usos dentro y fuera del alcance documentado; [L05](laboratorios/L05-licitud.md) evalúa documentación por finalidad. Fuentes [R927](referencia/fuentes.md#r927), art. 15 bis futuro [R929](referencia/fuentes.md#r929).
