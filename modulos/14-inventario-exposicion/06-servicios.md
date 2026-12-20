# 06. Inventario de servicios, procesos y mecanismos de inicio

## Objetivos

Diferenciar paquete, unidad, habilitación, actividad, proceso y endpoint; identificar desconocido; diseñar comprobación sin revelar argumentos ni variables de proceso.

| Capa | Pregunta | Ejemplo ficticio |
|---|---|---|
| Paquete/imagen | ¿existe artefacto instalado? | api-ficticia 1.0 |
| Unidad/config | ¿cómo se inicia? | api-lab.service |
| Habilitación | ¿se programa arranque? | habilitada |
| Runtime | ¿manager considera activa? | B1 |
| Proceso | ¿instancia efectiva? | PID efímero |
| Listener | ¿socket propio observado? | TCP loopback, namespace N1 |

Un servicio habilitado no implica activo ahora; una unidad puede iniciarse sin enable; proceso activo puede no escuchar en red, por ejemplo tarea fondo. Unidad .socket puede ser activa y su .service inactiva mientras espera una solicitud. Otros managers y jobs tienen semántica particular. PID se reutiliza, no identifica permanentemente. Relacionar despliegue y tiempo de observación.

## 1. systemd conceptualmente

Distinguir estado de carga, activo/subestado y habilitación. Servicio oneshot puede ejecutar trabajo y quedar activo según configuración, incluso sin proceso vivo. MainPID puede ser 0 o describir solo un proceso, no todos los workers/sockets heredados. ExecStart y Environment pueden incluir información sensible; no volcar esos campos ni entorno del proceso. systemctl show puede seleccionar propiedades no sensibles del objeto autorizado. No leer procesos ajenos ni extraer argumentos o credenciales. El anexo de referencia describe consultas de unidad propia de laboratorio, sin instalar ni cambiar.

Unidad .socket define puntos de recepción y delega descriptor al servicio. Explica por qué proceso de servicio no aparece inicialmente. Inventario vincula socket, unidad y servicio esperado; en futuras pruebas autorizadas se contrastaría conducta. No activamos unidades ni editamos systemd.

## 2. Contenedores y procesos

Runtime mantiene identidades efímeras; imagen/digest y nombre Compose son etiquetas de despliegue, no PID estable. Host puede ver procesos de contenedores y sus sockets desde namespace adecuado, no en tabla del host necesariamente. Docker rootless/Desktop pueden involucrar otros procesos/VM. Una observación del host puede representar proxy o VM, no proceso backend. No inferir ausencia de servicio desde ss aislado. Restringir herramienta a objeto y campos no sensibles.

## 3. Modelo

[servicios.py](codigo/servicios.py) contiene instalado, habilitado, activo, activador y listener observado (bool/None). Privilegia observación directa del socket; activo sin listener observado es distinto; activador exige revisión; datos ausentes pueden indeterminar. Instalado/habilitado se conservan como contexto, no deciden exposición. «sin escucha observada en snapshot» no significa nunca escucha. Servicio puede activarse después del corte.

A: instalado/habilitado True, activo False, activador True, listener False. Resultado activación posible, revisar .socket y tiempo; no lanzar conexión sin autorización. B: habilitado False, activo True, listener True: escucha observada. C: todos false salvo instalado: ausencia puntual, no prueba retiro. Un proceso puede no escuchar IP y aun exponer funcionalidad por socket Unix, job, cola o agente de servicio.

## 4. Inventario y cambios

Dueño aprueba necesidad de servicio. Si innecesario, se propone retiro con impacto, rollback y pruebas autorizadas. No ejecutar stop/disable al detectar señal, puede ser crítico para backup, jobs o dependencias. Si se requiere administración remota, registrar origen esperado, identidad, ventana y controles; no inferir seguridad por cambiar puerto. Módulo 21 abordará hardening; aquí no cambiamos host. Separar detección de deriva y tratamiento, con revisión del dueño.

**Práctica:** [Laboratorio E](laboratorios/E-servicios.md). Construye estados y justifica qué prueba faltaría. Escribe ficha sin PID real ni entorno. **Fuentes:** R214, R210, R213. [Siguiente](07-dns.md).
