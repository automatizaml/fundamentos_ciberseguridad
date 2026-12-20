# 05-H — Diagnóstico integrado y pruebas

[Índice](../README.md) · [Teoría](../09-diseno-y-diagnostico.md) · [Recetas](../anexos/E-recetas.md) · [Pruebas](../tests/test_laboratorios.py)

**Tiempo:** 75–90 min. **Alcance:** diseño SAD ficticio y observaciones locales propias. No modificar red, escanear, contactar servicios externos ni recopilar datos de otros.

## Suite de regresión

```bash
python3 -B -m unittest discover -s tests -v
```

Observado: 42 casos aprobados. Direccionamiento (9), Ethernet (6), Vecinos (5), VLAN (7), PCAP (14), Loopback (1). Identifica positivo y negativo por grupo. Si un test falla, conserva evidencia; no bajes restricciones del host ni conviertas un fallo en éxito.

## Informe ficticio: portal no alcanza DB

1. Modelo SAD: clientes VLAN10, apps VLAN20, datos VLAN30. Calcula bloques sin solapamiento. ¿Qué necesita pasar por firewall?
2. Supón que el operador observa una interfaz DOWN. Qué dato adicional pedirías para distinguir estado administrativo/operacional?
3. Supón que el vecino gateway aparece incompleto. Muestra dos posibles causas y evidencia pendiente; no lo atribuyas a ataque.
4. Si el listener DB está enlazado a loopback de su propio host, ¿por qué podría no aceptar conexión desde otro host? No cambies bind como respuesta automática; evalúa arquitectura de acceso.
5. El PCAP sintético IPv4 etiqueta VLAN10; explica por qué no prueba que un portal real resida en VLAN10. Revisa checksum observado y qué cubre.
6. Propón pruebas de conectividad y autorización **para una fase posterior autorizada**, con activo, alcance y resultado esperado; en esta fase solo verifica las propiedades de los modelos.

## Consultas opcionales de observación

En tu VM propia aislada, elige 3 comandos del anexo de tu SO: uno para interfaz, otro para ruta o prefijo, otro para vecinos o listeners. No consultes destinos externos. Registra qué información puedes verificar, redacta datos de infraestructura real y no subas salidas originales al repo. Si una herramienta falta o permiso insuficiente, documenta no observado.

**Evidencia:** matriz hipótesis–observación–límite–acción siguiente, salida suite y prueba nueva en copia (prefijo o VLAN). Recuperación: ningún cambio real de red; descarta copia y evidencia sensible de ensayo según política.
