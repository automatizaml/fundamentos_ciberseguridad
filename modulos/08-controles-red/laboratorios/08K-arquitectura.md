# 08-K — Proyecto integrador: VPS SaaS, gestión y OT

[Índice](../README.md) · [Teoría](../01-principios-control.md), [OT](../11-ot.md), [Operación](../12-operacion.md)

**Tiempo:** 120–180 min. Documental + regresión de modelos, sin configurar host, VPN, firewall o nube. Construye una arquitectura ficticia con borde cloud, proxy, workload Python, DB y backup. Identifica cada control: ingreso, egress, lateral, VPN post-descifrado, identidad y autorización recurso. Matriz por familia y sentido, retorno y dueño. Indica cómo comprobarías que DB y gestión no se publican, sin tocar servidor real; revisa política del proveedor y diferencias Docker backends explicadas en lección 9.

Escenario 1: HTTPS funciona, firma recibe 504. Explica hipótesis y estado/idempotencia, no retry ciego. Escenario 2: usuario autorizado del tenant a intenta documento tenant b; borde y túnel permiten pero PEP debe negar. Escenario 3: servicio industrial ficticio IT→DMZ→historiador; aparece flujo arbitrario oficina→control; documenta no justificado, responsables OT y evaluación riesgo físico. No considerar escaneo ni prueba activa industrial.

```bash
python3 -B -m unittest discover -s tests -v
```
Registra versión, hora, éxito/fallo, cantidad. Agrega dos pruebas distintas a existentes con justificación, una de frontera/negativa. Si sockets bloqueados por entorno, documenta ese grupo de pruebas sin inventar éxito. Preparar propuesta de cambio con alcance, snapshot/plan vuelta atrás, consola, requeridos/prohibidos, prueba no ejecutada, criterio de aceptación, dueño. El objetivo no es modificar producción, sino poder argumentar la política y su evidencia.
