# 20.40 — Límites de agentes, disponibilidad y Denial of Wallet

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L31-limites_agente.md) · [Código](codigo/limites_agente.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Los agentes tienen costo por acción

Un run puede encadenar recuperación, reranking, llamada LLM, herramientas, reintentos y paso adicional. Si cada paso admite nueva exploración, costo no lineal. Definir presupuestos de pasos, bytes de entrada/salida, tokens, tiempo total, concurrencia, créditos/costo, límite de tool calls y acceso por tenant. Una API con rate limit por request no limita costo interno: una solicitud podría generar muchas llamadas. Un timeout individual no controla tiempo total. No ejecutar carga masiva para comprobar límites; modelar y probar con fixtures, luego carga de staging controlada propia.

Presupuesto de aula = 3 pasos, 1024 bytes, 10 créditos abstractos; solicitud 100 bytes/3 créditos reduce a 2/924/7. Exceso 1000 bytes falla sin consumir; negativo falla (no incrementa recursos mediante valor inválido). El contador se reserva antes de ejecución, no después del costo incurrido. En producción reserva estimado y concilia consumo real; si queda sin presupuesto detén secuencia, responde degradado/truncado con indicador de límite, no eleves cuota desde salida LLM. Límite se define por actor/tenant/servicio y jerarquía operacional; evita ataques de agotamiento por concentración en un cliente. Identifica trabajo de alto costo (OCR, embeddings, PDF, contexto largo) y prioridades por cola.

### Cálculo pedagógico

Supón 3 pasos permitidos, cada uno máximo 2 recuperaciones y 1 llamada a modelo. Cota simple: 6 recuperaciones y 3 llamadas si no hay reintentos. Si cada llamada admite un retry, máximo 6 llamadas; si retry se cuenta aparte el límite se evade. Incluye TODAS llamadas en presupuesto. Si dos runs comparten recursos, reserva global/tenant con atomicidad, no contador local de proceso; timeout total cancela trabajos o evita nuevas reservas. Métrica costo p95 y máximo por run, colas, rechazos y error ratio; no registrar texto de clientes para medir volumen.

Limites_agente.py es modelo de contabilidad, sin tokens reales, dinero, LLM, red, scheduler ni concurrencia. En staging simula tareas que no consumen fuera del sandbox y verifica decremento, fallo sin efecto, timeout y cancelación; contabiliza fallos y reintentos definidos. No asume costos de proveedores; revisar pricing si se usa real.

**Pregunta:** si el LLM solicita cinco herramientas y presupuesto admite tres, ejecutor corta antes de la cuarta aunque el modelo insista.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L31-limites_agente.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R381, R424, R428 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
