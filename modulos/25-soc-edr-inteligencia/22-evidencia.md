# Lección 22 — Evidencia de endpoint, integridad, minimización y cadena de custodia

[Índice](README.md) · [Anterior](21-investigacion.md) · [Siguiente](23-cti.md)

## Desarrollo técnico

Recolectar evidencia supone autorización, necesidad, proporcionalidad, custodia y protección. Definir qué campos y archivos requieren investigación; no recolectar contraseñas, credenciales, mensajes, memoria completa ni datos privados indiscriminadamente. La herramienta forense puede alterar estado; documentar método/versión/autoridad y hora, preservando original cuando proceda. Hash de bytes detecta cambios respecto referencia, no certifica autor ni legitimidad. Evidencia.py crea archivo temporal propio event.txt y manifiesto nombre/length/SHA256, verifica byte agregado como fallo. Checkpoint independiente y custodia son necesarios; cualquiera que cambie ambos podría mantener consistencia. No equivale a cadena de custodia jurídica. M27 profundiza.

Flujo: alcance aprobado→mínima colección autorizada→registro tiempo/actor/fuente→hash y almacenamiento con permisos→copia de trabajo→consulta→hallazgo con referencia→retención/disposición autorizada. No adjuntar payload ni PII a caso compartido; preservar original en vault segregado. No subir hash de documentos privados a reputación pública. Logging de consultas del analista y control de exportaciones. Si riesgo de pérdida evidencia, escalar a responsable en vez de ejecutar aislamiento o apagado por impulso. Probar manifiesto y modificación sintética, no adquirir discos/hosts. Una evidencia de origen no autenticado es lead, incluso si hash correcto. Describir confianza de fuente, reloj y cobertura.

## Práctica y evidencia

- [Laboratorio 16: evidencia](laboratorios/16-evidencia.md) · [Código](codigo/evidencia.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R792, R794, R785 en el [catálogo de fuentes](../../docs/referencias.md).
