# 05-G — Datagrama UDP de loopback y observación

[Índice](../README.md) · [Teoría](../08-encapsulacion-pcap.md) · [Código](../codigo/loopback_udp.py)

**Tiempo:** 45–75 min. **Alcance obligatorio:** solo 127.0.0.1, un emisor y receptor creados por el programa, puerto efímero asignado por sistema, un datagrama de texto fijo. No envía a interfaces externas, no acepta parámetros de destino. No usa privilegios añadidos.

```bash
python3 codigo/loopback_udp.py
```

Salida observada (puertos variables):
```text
{'origen': ('127.0.0.1', 59438), 'destino': ('127.0.0.1', 60186), 'bytes': 17, 'coincide': True}
```

Receptor y emisor enlazan 127.0.0.1 puerto 0: el SO les asigna puertos locales disponibles. El programa obtiene nombres de socket, sendto envía una carga única, recvfrom recibe y comprueba identidad del endpoint emisor y bytes. Se fijan timeouts de 2 segundos para operaciones de socket. No autentica interlocutores en general; es una prueba controlada que compara origen esperado. No mide pérdida de red externa, throughput o firewall de un VPS. El proceso cierra ambos sockets.

## Experimento de repetición

```python
import sys
sys.path.insert(0,"codigo")
from loopback_udp import observar,MENSAJE
for _ in range(3):
    r=observar()
    assert r["origen"][0]==r["destino"][0]=="127.0.0.1"
    assert r["bytes"]==len(MENSAJE)==17
    print(r)
```

Los puertos pueden cambiar/reutilizarse; no son identificadores permanentes. Los tres ensayos son uno por invocación, no son medición de carga.

## Ampliación de captura real (opcional, no ejecutada)

Solo si dispones de **VM propia aislada** de otros usuarios, red doméstica/corporativa y cualquier tráfico ajeno, con autorización para captura loopback ya concedida y herramienta instalada. Si no, conserva la evidencia de socket y PCAP artificial del 05-F; no eleves permisos, no cambies capacidades ni políticas y no instales herramientas por obligación.

1. Ejecuta `python3 codigo/loopback_udp.py --pausa`. Anota puerto destino mostrado (asignado por el SO) y origen. El programa está esperando Enter.
2. En Wireshark selecciona **solo interfaz loopback** de esa VM (lo en Linux, lo0 en macOS, interfaz loopback que el capturador de Windows reporte). En filtro **de captura** introduce `udp and host 127.0.0.1 and port PUERTO_DESTINO`, sustituyendo texto por el número mostrado. No uses 'any', interfaces físicas ni filtros amplios. Si no tienes la interfaz y permiso adecuados, salta la ampliación.
3. Inicia captura acotada, pulsa Enter una vez en programa y detén captura inmediatamente. Observa la línea UDP con origen/destino 127.0.0.1 y puertos propios; algunos capturadores pueden reportar distintos metadatos de loopback. No esperes Ethernet necesariamente.
4. Si usas tcpdump ya autorizado en Linux, puedes consultar su ayuda y aplicar únicamente a lo el mismo filtro de puerto; delimita conteo y tiempo manualmente, no guardes salida real en repo. En este curso se privilegia lectura visual o archivo sintético. Si no aparece el datagrama, registra la limitación, no amplíes alcance ni privilegios.
5. Si guardas captura propia para evidencia, conserva localmente según política y elimina cuando termine la práctica; no publiques red real. Cierra programa/captura.

La captura en vivo no fue probada por autor técnico; se verificó el intercambio de socket local. No usar ningún destino distinto de 127.0.0.1.

**Evidencia:** resultado real de socket, explicación sobre IP/puerto y límite de conclusión; captura si y solo si se realizó con autorización. Si ambiente prohíbe sockets loopback, documenta y usa PCAP sintético.
