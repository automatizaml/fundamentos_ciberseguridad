# Anexo E — Recetas de diseño y diagnóstico

Secuencias no destructivas. Aplicarlas en entorno propio; usar los resultados para formular hipótesis, no para inferir presencia de atacante. No basta una observación aislada. Para cada receta anota hora, sistema, alcance, comando, salida relevante, interpretación, limitación y siguiente paso. Evita guardar secretos y topologías de clientes en el repositorio.

## 1. Registrar línea base de una VM
1. Identifica OS, versión de iproute2 y adaptadores del inventario autorizado.
2. Consulta estado y MTU de loopback y luego interfaz propia: `ip -brief address show`, `ip -s link show dev IFACE`.
3. Consulta rutas local y principal; IPv4 e IPv6 por separado.
4. Registra rol esperado de cada interfaz. Distingue estado UP administrativo de enlace operativo.
5. Compara con el inventario. Una IP adicional puede corresponder a una interfaz virtual prevista.

## 2. ¿Direcciones en el mismo prefijo?
1. Calcula el prefijo de cada extremo (05-C), no compares solo primeros tres octetos.
2. Ejemplo: 192.0.2.77/26 y .100 pertenecen al mismo bloque; .128 no.
3. Contrasta prefijo, VLAN, políticas de ruta y configuración real del equipo autorizado.
4. Resultado matemático no prueba conectividad. No cambies máscaras para “hacerlo funcionar” antes de validar diseño.

## 3. Vecino faltante
1. Consulta `ip neigh show dev IFACE`, sin generar tráfico nuevo. En Windows usa Get-NetNeighbor.
2. Si la tabla no contiene una IP, puede simplemente no haberse usado recientemente.
3. Si está FAILED, revisa documentación de la topología y estados de enlace.
4. Correlaciona con inventario y contexto temporal; no borres ni escribas cachés.

## 4. Diferencia MAC observada
1. Usa el análisis sintético 05-D para entender la clave (VLAN, IP).
2. Evalúa posibilidad de reemplazo de equipo, failover, movilidad o dato anterior.
3. Solicita validación al responsable de red. No etiquetes automáticamente como ataque ni intentes interceptar tráfico.
4. Si hay impacto o incidente confirmado, deriva por el proceso autorizado y preserva evidencia.

## 5. Segmentación de una aplicación
1. Modela zonas de ingreso, aplicación, datos y administración. Documenta ambos sentidos del flujo.
2. Calcula prefijos no solapados.
3. Define pertenencia de puerto y VLAN permitidas; compara modelo 05-E con configuración de referencia.
4. Documenta qué política de capa 3/4 debería separar redes; VLAN por sí sola no define permisos de aplicación ni identidad.
5. Primera prueba: modelo offline y revisión de documentación. La validación real de políticas queda para 08, con autorización y aislamiento.

## 6. Archivo de paquetes artificial
1. Ejecuta generador 05-F en carpeta propia vacía.
2. Verifica cuatro registros, lengths y checksums con lector local.
3. Solo si tienes Wireshark/TShark, abre el archivo sintético y aplica filtros de anexo C.
4. Explica diferencias entre tamaño de trama, longitud IP, longitud UDP y padding.
5. Conserva tabla de evidencia; no uses PCAPs de producción para este lector.

## 7. Servicio UDP propio
1. Ejecuta el programa loopback 05-G, que inicia sus propios sockets y los cierra.
2. Confirma origen/destino 127.0.0.1, puertos dinámicos y payload de 17 bytes.
3. Si usas pausa, consulta el socket propio y correlaciona el puerto impreso.
4. Interpreta recepción como prueba del flujo local previsto, no de una ruta, firewall externo o VLAN.
5. La captura en vivo es opcional y requiere entorno y permisos de laboratorio definidos en 05-G.

## 8. Investigar contadores
1. Registra dos lecturas locales separadas por un intervalo conocido, sin forzar carga.
2. Calcula diferencia RX/TX y errores; distingue bytes de paquetes.
3. Ten en cuenta reinicios y reinicio de contadores; una diferencia negativa no implica tráfico negativo.
4. Una tasa elevada no prueba exfiltración. Correlaciona con carga legítima y alertas existentes.
5. Concluye con hipótesis comprobables y responsables, no con cambios sin aprobación.
