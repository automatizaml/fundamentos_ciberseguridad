# 8.2 — ACL, reglas ordenadas, dirección y alcance

[Índice](README.md) · [Anterior](01-principios-control.md) · [Siguiente](03-firewall-estado.md)

**Objetivos:** evaluar reglas de primer match, analizar condiciones CIDR/puertos, identificar reglas ocultas y distinguir tráfico local y reenvío.

Un encabezado IP indica direcciones y familia; TCP/UDP tienen puertos si la cabecera está presente. Puerto 443 no prueba HTTPS. ICMP utiliza tipos/códigos, no puertos. Cabeceras de extensión IPv6 y fragmentación complican decisión por L4; la implementación real debe definir tratamiento apropiado de fragmentos. Los filtros ordinarios no inspeccionan automáticamente el significado de documentos.

## Contexto

- Input: paquete destinado a un servicio/dirección local al contexto.
- Output: generado en dicho contexto.
- Forward: en tránsito según ruta y topología.
 
No equivale necesariamente a entrar o salir de la máquina física. Una publicación Docker puede recorrer forward tras DNAT aun cuando cliente conecta a dirección del host. Ver 8.4, 8.9.

## Contrato de regla

Una regla expresa conjunto de paquetes coincidentes y una acción/transición. Nuestro modelo cruza origen, destino, cadena, protocolo y rango de puerto destino. Todas las acciones son terminales y se escoge la primera coincidencia; **no es semántica completa de nftables, Windows Firewall, security groups ni Kubernetes**. ICMP no tiene puerto; las familias no se mezclan.

| ID | Cadena | Origen | Destino | Proto, puerto | Acción |
|---|---|---|---|---|---|
| web4 | input | 0.0.0.0/0 | 192.0.2.10/32 | TCP443 | allow |
| web6 | input | ::/0 | 2001:db8:8::10/128 | TCP443 | allow |
| gestión | input | 10.8.4.0/24 | 10.8.1.10/32 | TCP22 | allow |
| app-db | forward | 10.8.2.0/24 | 10.8.3.20/32 | TCP5432 | allow |
| default | todas | cualquiera | cualquiera | — | deny |

198.51.100.4→192.0.2.10:443 TCP coincide web4; UDP al mismo número no. Gestión propia llega a 10.8.1.10:22 por política, pero Internet a 192.0.2.10:22 cae a default. 10.8.2.7→10.8.3.20:5432 en forward coincide app-db; en input no. Una regla IPv4 no cierra IPv6: especificar ambas familias.

## Orden vs especificidad

En módulo 07 se estudiaba LPM (prefijo más largo) para rutas. Aquí no aplica ese criterio en general. Bajo primer match:

| Orden | Origen | Destino | TCP puerto | Acción |
|---:|---|---|---:|---|
| 1 | 10.8.0.0/16 | 10.8.3.0/24 | 5432 | deny |
| 2 | 10.8.2.0/24 | 10.8.3.20/32 | 5432 | allow |

La segunda es subconjunto total de la primera; nunca se alcanza. Invertirlas altera el resultado del subconjunto. Si las reglas pertenecen a distintas cadenas, políticas o prioridades, esta tabla sola no basta. Para cobertura total, verificar pertenencia de redes, protocolo, mismo punto de evaluación y rango de puertos. Misma acción: potencial redundancia; acción distinta: conflicto. Una coincidencia parcial no garantiza ocultamiento.

## Código

[politica.py](codigo/politica.py): Paquete valida IP y canonicaliza, valida cadena, familia y puertos; Regla valida prefijos estrictos y acciones. coincide combina predicados sin enviar tráfico. decidir retorna identificador de regla y acción, no solo booleano. No implementa estados, ICMP tipos, NAT, fragmentación, interfaces, saltos o objetos dinámicos.

[auditar_reglas.py](codigo/auditar_reglas.py): cubre usa subnet_of y la contención de rangos sin enumerar direcciones. Compara cada posterior con anteriores: n(n−1)/2 comparaciones en peor caso. Detecta cobertura por una regla individual, no cobertura colectiva, intersecciones parciales ni equivalencia completa. Si una regla anterior cubre a B, al menos un match previo existe bajo lista terminal, aun si aquella también resulta oculta. No reportar hallazgos no significa política correcta.

## Objetos, contadores y evidencia

En un sistema real, regla puede contar, registrar, saltar a otra cadena, reescribir o decidir; log no equivale a allow. IP sets, etiquetas, grupos de seguridad y mapas hacen posible modificar miembros sin cambiar la regla textual. Registrar versión y procedencia de esos objetos. Los contadores acumulados no atribuyen un paquete particular; comparar incrementos de pruebas controladas, en contexto correcto. Si no incrementa, tal vez no llegó al hook, o coincide antes; no demuestra protección.

**Prácticas:** [08-A](laboratorios/08A-politica.md), [08-B](laboratorios/08B-auditoria.md). **Fuentes:** R95, R91, R97.
