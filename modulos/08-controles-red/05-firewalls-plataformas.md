# 8.5 — UFW, firewalld, Windows Firewall y políticas cloud

[Índice](README.md) · [Anterior](04-netfilter.md) · [Siguiente](06-vpn.md)

**Objetivos:** distinguir plano administrativo de política efectiva, identificar interfaces y perfiles, elaborar revisión multicapa.

UFW ofrece interfaz de alto nivel para gestionar reglas en Ubuntu. Status verbose muestra estado y políticas declaradas, no todo Netfilter. Reglas routed se distinguen de locales. IPv6 depende de configuración y soporte. Los perfiles de aplicaciones describen puertos/protocolos; no demuestran seguridad. No activar UFW en un host remoto sin recuperación.

firewalld utiliza zonas, servicios, reglas y políticas. Runtime es política actual; permanent se carga/aplica según operaciones y pueden divergir. Una interfaz o fuente se asocia a zona; no deducir zona activa por nombre. Un servicio representa reglas predefinidas, no identidad. Backend y capacidades cambian por versión. Comparar ambos estados y políticas sin recargar para «igualar» durante diagnóstico.

## Windows y macOS

Windows Firewall integra perfiles de red, reglas de entrada/salida, filtros de dirección, aplicación, servicio y otras condiciones. Perfil Domain, Private o Public se relaciona con contexto identificado, no solo ubicación. Get-NetConnectionProfile identifica categoría; Get-NetFirewallProfile muestra opciones por perfil; Get-NetFirewallRule -PolicyStore ActiveStore permite consulta de política resultante según soporte. Los filtros de puertos/direcciones/programas están asociados a reglas; mirar DisplayName o Action puede pasar por alto restricciones. Get-NetFirewallPortFilter, Get-NetFirewallAddressFilter y otros permiten examinar objetos.

No extrapolar first match: reglas allow/block, precedencia, perfiles, GPO y políticas centrales se combinan. Una regla local puede no tener efecto si política central impide su combinación. Diferenciar almacenes local persistente y resultante, identificar origen de política, consultar documentación versión exacta.

macOS ofrece firewall de aplicación y otros mecanismos (PF, según versión/gestión). Firewall aplicación controla entrada según software, no equivale a toda política IP. Consultas PF y de firewall pueden requerir privilegios; no tocar anchors del sistema. Herramientas administradas pueden imponer reglas adicionales.

## Cloud/VPS

Hay controles asociados a interfaces, redes virtuales, subredes o balanceadores. Algunos stateful y otros stateless; en algunos proveedores allow son aditivos, en otros hay prioridades y deny. No generalizar nombres de productos: revisar versión, dirección, familia, alcance, retorno y logging.

| Capa | Pregunta |
|---|---|
| Proveedor | ¿IP/servicio asociado a política prevista TCP/UDP y v4/v6? |
| Host | ¿Namespace/hook recibe? ¿Qué gestor administra la regla? |
| Contenedor/VM | ¿Publicación y listener, contexto? |
| Proxy | ¿Backend previsto, TLS/autenticación? |
| App/DB | ¿Tenant, acción, recurso, permisos mínimos? |

Caso clásico: UFW deniega 5432, pero una publicación Docker usa forwarding/NAT. No afirmar «UFW roto»; conocer recorrido y reglas integradas. Si cloud permite TCP443, UDP443 es otra política: solo admitir si HTTP/3 previsto. Una IP privada no prueba inaccesibilidad, y una regla allow no garantiza que exista ruta/listener.

## Inventario declarativo

[exposicion.py](codigo/exposicion.py) clasifica listeners y publicaciones ficticias: publicación fuera de contrato, wildcard, loopback, gestión declarada. No escanea ni determina accesibilidad. Wildcard IPv6 puede o no aceptar IPv4 mapeado según socket y SO; examinar familia y contexto. Loopback limita el enlace directo, no garantiza que un reverse proxy no exponga ese servicio. El resultado indica revisión, nunca acción automática.

El último paso de cambio requiere responsable, diferencia versionada, ventana, consola, prueba y rollback. No desactivar firewall completo como diagnóstico. Consultas del catálogo son opcionales en sistemas propios autorizados y no se validaron en todas las plataformas.

**Práctica:** [08-J](laboratorios/08J-exposicion.md). **Fuentes:** R98–R101, R90.
