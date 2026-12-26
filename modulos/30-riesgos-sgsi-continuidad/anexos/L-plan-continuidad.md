# Plan integrado de continuidad — SaaS documental, RAG y ERP de aula

No se evalúa ninguna empresa real. Este plan es un ejemplo documental; los comandos o restores nativos del curso se limitan a sandbox aislado autorizado. No copiar configuraciones a producción ni utilizar contraseñas reales. Todos los objetivos se deben confirmar con BIA y dueño de proceso.

## Estrategia de servicio mínimo

| Actividad | RTO hipotético | RPO hipotético | Mínimo seguro | No permitir |
|---|---|---|---|---|
| documental | 4 h | 15 min | consulta/documentos verificados y flujo de firma si pruebas pasan | firma sin asociación e integridad |
| RAG interno | 8 h | 1 h fuentes y ACL consistentes | consulta autorizada priorizada | respuesta sin permiso/reconciliación |
| ERP cierre | antes de ventana de cálculo | 15 min hipótesis | cálculo y validación autorizados | pago duplicado ni unificación empresa incorrecta |

## Secuencia de recuperación

1. Declarar disrupción desde reloj acordado, registrar contexto, activar coordinador y suplencias.
2. Proteger datos y evidencia. Si incidente, coordinar con IR y asesoría cuando corresponda.
3. Asegurar destino y alcance aislados; validar disponibilidad de copias y acceso autorizado; preferir lectura/verificación antes que cambio.
4. Recuperar capacidades por dependencias. Red/DNS, identidad de emergencia autorizada, datos y objetos, API, evidencia, notificación y usuarios de aula.
5. Validar coherencia temporal, esquema/versiones, referencias y hashes. Probar contratos de acceso y negocio; si crítico falla, mantener HOLD.
6. Medir punto y capacidad real, backlog y necesidades de reconciliación. Si alternativa no cumple objetivo, escalar.
7. Autorizar operación mínima y comunicación con datos confirmados. No prometer tiempos no demostrados.
8. Retorno: plan de corte, evitar duplicaciones, reconciliar cambios y permisos, prueba negativa y autorización; conservar evidencia, retirar accesos de emergencia.
9. AAR, actualizar riesgo/SoA/BIA, retest, dirección.

## Ejercicio estructurado de cuatro horas (solo reloj de simulación)

| Fase | Entrega de información ficticia | Resultado esperado |
|---|---|---|
| T+0 | proveedor inalcanzable | identificar alcance y autoridad |
| T+30 | operador ausente | activar suplente |
| T+60 | DB restaurada; objeto faltante | bloquear retorno, investigar copia coherente |
| T+120 | nuevo punto consistente | calcular RPO y prueba tenant |
| T+180 | prueba negativa falla | HOLD aunque RTO plausible |
| T+240 | plazo se aproxima | alternativa segura y decisión |

Criterios: funciones y roles, evidencia de acceso, consistencia, capacidad, plazos, recuperación de acceso privilegiado, comunicación, salida del escenario. Un guion no prueba operación real; en staging propio se requeriría autorización y mecanismos representativos (DB nativa, objetos, identidad, correo local de prueba, vector store, etc.). Las actividades restantes figuran en [staging](E-staging.md).

## Dependencias compartidas y concentración

Dos productos en una misma cuenta cloud comparten riesgo de acceso, proveedor y red. Copias en mismo dominio de privilegio pueden no ser recuperables si dicho dominio falla. Diseñar independencia proporcional al riesgo, sin afirmar que multicloud sea necesario o suficiente. Evaluar exportabilidad y restauración fuera de contexto original. Documentos de recuperación y contactos protegidos deben estar accesibles aun si portal cae. Una guía pública jamás debe contener topología real, credenciales ni datos de usuarios.
