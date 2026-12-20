# 06-I — DNS, TCP y HTTP en un PCAP sintético

[Índice](../README.md) · [Teoría](../11-pcap-interpreta.md) · [Código](../codigo/pcap_protocolos.py) · [Filtros](../anexos/C-pcap-filtros.md)

**Tiempo:** 90–120 min. Sin red externa y sin captura/replay real. Wireshark/TShark/tcpdump opcionales para lectura offline solamente. 
```bash
python3 -B codigo/pcap_protocolos.py
python3 -B -m unittest discover -s tests -v
```
Resultado: resultados/protocolos.pcap de 1206 bytes, 13 registros. Generador abre xb para no sobrescribir. Si ya existe, utiliza copia nueva o elimina solamente el archivo generado por ti mediante administrador de archivos; nunca borres datos de producción. 
1. Verifica bytes y longitudes con script y tests; 24+13*16+974=1206; SYN/ACK/FIN puro 60 incl. padding; datos GET 123, respuesta 139. Checksums IP y transporte válidos según test. 
2. Completa tabla de 13 tramas previa a consultar teoría. Identifica UDP/53, TCP/80, puertos cliente dinámicos de ejemplo, RDATA .20, TTL, secuencia y ACK, payload.
3. Desde carpeta módulo, opcional `tshark -n -r resultados/protocolos.pcap`. No instalar herramientas si entorno restringido. Wireshark: File → Open archivo; desactivar resolución de nombres; filtros `dns`, `tcp.flags.syn == 1`, `http`. 
4. Usa `tcp.seq_raw` y `tcp.ack_raw` si disponibles; secuencias relativas por defecto difieren del valor absoluto. GET 69 bytes; respuesta 85 incluye 2 de cuerpo; `tcp.len > 0` coincide con 6/8. Wireshark podría mostrar bytes reensamblados; diferencia vista de disector y bytes capturados. 
5. Contrasta diferencias entre captura de 05-F y 06-I. Esta no incluye VLAN/ARP ni IPv6, y tiempos son ficticios (10 ms por registro), no medir rendimiento real.
6. Prueba negativa offline: cambia copia en memoria de la carga TCP y calcula pseudoheader checksum; debería cambiar de cero (validación de trama) a valor no cero. No transmitir tramas.
**Evidencia:** tabla con números, offsets, checksums, cálculos; versión de lector si opcional usado. No afirmar que se probó herramienta si no se ejecutó. Limpieza: archivo propio ignorado por Git, no subir a repositorio.
