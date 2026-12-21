# 16. EXPOSE, publish, binding, NAT, IPv4 e IPv6

[Índice](README.md) · [Anterior](15-red-bridge.md) · [Siguiente](17-firewall.md)

**Objetivo observable:** explicar el mecanismo y sus límites; compara dirección loopback vs unspecified v4/v6 con publicación y target.

EXPOSE es metadato de imagen/servicio que describe un puerto; no equivale a publicar en el host ni a una ACL. ports en Compose y -p en CLI crean publicación según motor/configuración, generalmente con procesamiento de red/NAT/proxy; target es puerto del contenedor, published el puerto del host, host_ip dirección de bind y protocol TCP/UDP. Si omites dirección, la exposición por defecto puede abarcar interfaces del host, según plataforma/config y familia. Para un backend usado sólo por reverse proxy en la misma red, suele no necesitar publicación de host.

~~~text
cliente -> host:443 -> proxy
                       |
                       +-> api:8080 (red privada, sin host port)
                                   +-> db:5432 (privada)
~~~

Ejemplo didáctico de binding long: host_ip 127.0.0.1, published 8443, target 8080, protocol tcp. El modelo clasifica LOOPBACK. Cambiar host_ip a 0.0.0.0 o :: clasifica TODAS_INTERFACES de esa familia; no demuestra reachability desde Internet. Un bind a IP de loopback reduce exposición prevista, pero versiones antiguas y modos de gateway tienen advertencias específicas; no usar como única defensa. Revisa Docker y firewall, incluidas notas de versiones para publicación en localhost. También puede haber publicación v6 o enrutamiento directo aunque no se vea lo esperado en v4.

Para diagnosticar, distingue: listener dentro, publicación por daemon, listener/NAT host, ACL provider, firewall y ruta, TLS y servicio. El caso positivo es HTTPS público del proxy autorizado; el negativo esperado es falta de acceso a DB/admin desde origen de staging no autorizado. No realices exploración amplia. Identifica matriz v4/v6 y verifica ambos. El código sólo analiza el binding sintético.

## Consolidación práctica

Realiza el [laboratorio 12](laboratorios/12-puertos.md) con [código original](codigo/puertos.py). Puerto cero o llave faltante exige REVISAR; no abras ningún puerto. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R545, R548, R549, en [referencias](../../docs/referencias.md).
