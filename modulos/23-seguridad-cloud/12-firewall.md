# Lección 12 — Security groups, NACL, NSG, seguridad de proveedor y host

[Índice](README.md) · [Anterior](11-routing.md) · [Siguiente](13-segmentacion.md)

AWS security groups filtran tráfico de recursos y son stateful (respuestas a tráfico relacionado permitido según tracking); usan reglas allow, sin prioridad de deny como NACL. Network ACL de subred son stateless, reglas numeradas evaluadas en orden, allow/deny, tráfico de respuesta exige regla correspondiente. Azure NSG es stateful, reglas allow/deny por prioridad; OCI security lists/NSGs admiten reglas stateful/stateless según configuración; GCP firewall aplicable bajo su jerarquía tiene semántica propia. No copies el modelo de una plataforma como si fuera configuración de otra.

En el fixture NACL regla 10 deny 192.0.2.64/26 a 443, regla 20 allow 192.0.2.0/24 a 443. Dirección .70 cae en ambas, gana deny; .5 sólo allow. En SG didáctico proxy->api:8080 y api->db:5432; retorno de conexión establecida se permite por booleano de fixture, una nueva iniciación db->api:49152 no. No simula conntrack, estado TCP ni NAT. No utilizar direcciones de documentación para probar redes reales.

~~~text
proveedor -> firewall/ruta/red virtual -> host nftables/ufw
          -> Docker bridge/forwarding -> servicio -> auth de app
~~~

Si VM pública lleva API/DB, el firewall cloud protege antes del host; UFW/nftables y reglas Docker deben considerar tráfico forwarded según módulo 22. Restricciones cloud pueden no cubrir tráfico interno, misma VM, metadata o rutas privadas. Revisa v4/v6 y dirección de origen real tras NAT/proxy. Para administración define rangos/dispositivos aprobados o overlay, sin abrir 22 universalmente. Prueba positivo y negativo inocuos en staging propio con permiso, no escaneo público. No aplicar política si no existe consola/rollback.

## Práctica y evidencia

- [Laboratorio 10: firewall](laboratorios/10-firewall.md) · [Código](codigo/firewall.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R624, R625, R626 en el [catálogo de fuentes](../../docs/referencias.md).
