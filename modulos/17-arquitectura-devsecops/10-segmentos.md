# 17.10 — Segmentación y política de comunicación entre servicios

[Índice](README.md) · [Laboratorio J](laboratorios/J-segmentos.md)

**Objetivo:** convertir el DFD en una matriz de comunicaciones directas, distinguir alcance de red y permisos de aplicación.

Modelar las iniciaciones de conexión como ternas (origen,destino,canal). De diez flujos declarados deriva una lista cerrada de reglas lógicas. Una regla web→api por https no concede api→web una nueva conexión iniciada, aunque las respuestas de una comunicación legítima puedan circular según el transporte y firewall de estado. No deducir conectividad por transitividad: browser→edge→web→api no implica que browser tenga acceso directo a db; las transformaciones y controles intermedios son precisamente límites de aplicación.

segmentos.py compara conjuntos de reglas: las que exige el DFD y las que se observarían en un inventario hipotético. Una regla faltante puede producir una falla de disponibilidad; una sobrante representa una diferencia de configuración que exige análisis, no demuestra un ataque. La política directa del propio modelo deniega por defecto. El conjunto base deriva del DFD, por tanto la auditoría de base solo verifica consistencia interna, no independencia entre diseño y realidad.

| Inicio | Destino | Canal | Modelo |
|---|---|---|---|
| web | api | https | permitido |
| api | db | sql-tls | permitido |
| browser | db | sql-tls | denegado |
| api | web | https | denegado como nueva conexión |
| web | api | http | denegado por canal distinto |

Separar red de datos, red de aplicación y plano de entrega permite establecer mínimos privilegios de conectividad. En un VPS con Compose, no todos los servicios necesitan publicar puertos en el anfitrión. Una publicación, un bind, un firewall de anfitrión, un security group y una red virtual cumplen funciones distintas. La ruta efectiva se verifica con inventario autorizado y pruebas restringidas, no se deduce de una sección YAML. Una regla denegada no confirma comportamiento de Docker, NAT o iptables. Ya se abordaron mecanismos de red en módulos 07–08.

La segmentación tampoco es autorización de negocios. Una conexión API→DB permitida no debe permitir leer cualquier tenant; se requieren roles y predicados de datos. Una tarea de worker con conexión a DB debe validar ámbito. En la cadena de entrega, un runner de build puede necesitar fuentes y registro de artefactos, pero no debería tener conectividad ni credenciales operativas de producción por defecto. Revisar flujos de salida, no solo entrada, y planear alertas y límites.

**Práctica:** añade una regla sobrante ficticia, identifica un requisito adicional al DFD y decide si se actualiza diseño o se elimina la desviación en una propuesta, sin tocar redes reales. Referencias R273, R284; módulos 07–08.
