# 08-H — Token bucket, cuotas y capacidad

[Índice](../README.md) · [Teoría](../08-waf-limites.md) · [Código](../codigo/limite.py)

**Tiempo:** 60–90 min. Offline, no generar tráfico.
```bash
python3 -B codigo/limite.py
```
Capacidad 3, tasa 1/s, cuatro pedidos en t=0: 3 admitidos, 1 denegado. A t=2 admisión de costo2. Completa tabla de tokens y costo. Modifica una instancia: capacidad5 tasa2, costo4 en t=0 → tokens1; siguiente costo2 → denegado, tokens1; a t=1 tokens3, costo2 admitido, tokens1. Prueba reloj que retrocede y costo mayor a capacidad: error. Fija max_claves=1, retencion=10, verifica que otra clave no se admite hasta expire inactividad; no lanzar cientos de solicitudes a proxies.

Compara cuota por tenant autenticado vs IP compartida, política de límite del usuario vs saturación general, costo de OCR/IA/firmas. Diseña límite conjunto de bytes, concurrencia y presupuesto; no simular gasto real. Extensión: demostrar por cálculo que dos instancias independientes no comparten saldo. Evidencia tabla y dos tests. Destruir objetos simulados al finalizar.
