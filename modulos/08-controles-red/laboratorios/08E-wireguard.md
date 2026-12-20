# 08-E — AllowedIPs, rutas de túnel y presupuesto MTU

[Índice](../README.md) · [Teoría](../06-vpn.md) · [Código](../codigo/wg_prefijos.py)

**Tiempo:** 60–90 min. No establecer túnel ni crear claves.
```bash
python3 -B codigo/wg_prefijos.py
```
Predice sede, gestión, gestión (IPv6), None y False. Declara que la identidad de peer llega autenticada al modelo, no la autentica el programa. Agrega peer ficticio de backup con 10.8.5.0/24 a una copia de lista. ¿Quién se selecciona para 10.8.5.9? ¿Se acepta ese origen atribuido a sede? Añade prefijo duplicado exacto; se rechaza didácticamente. Dibuja underlay con direcciones exteriores de documentación e interior privado, no uses endpoint real.

Calcula MTU interior para exterior 1500 y sobrecarga total estimada 80: 1420; MSS IPv4 1380, IPv6 1360 sin opciones/extensiones. Si una ruta de hogar solapa gestión, plantea conflicto, no corregir con default para todos. Diferencia split/full y DNS. Entrega tabla destino→peer→retorno, MTU y tres hipótesis de handshake correcto pero app inaccesible. No claves, no wg set, no cambio de rutas.
