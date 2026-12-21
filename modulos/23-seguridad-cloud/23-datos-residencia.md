# Lección 23 — Clasificación, residencia, transferencias, backups y proveedores

[Índice](README.md) · [Anterior](22-retencion.md) · [Siguiente](24-auditoria.md)

Ubicación de VM no determina por sí sola dónde viajan los datos: DNS/CDN, telemetría, snapshots, objeto/replica, backups, soporte, correo transaccional, LLM y sistemas de pago pueden procesar/custodiar información en otras regiones o países. Evalúa el flujo completo por tipo de dato, propósito y actor, incluyendo datos derivados (embeddings, prompts, logs e índices pueden contener información sensible) y metadatos. No asumir que una región chilena tiene todos los servicios locales ni que latencia implica residencia. Cloud region/zone no es garantía de soberanía jurídica.

| Fuente | Preguntas |
|---|---|
| PDF/contrato | dónde se almacena y quién descifra |
| DB y filestore | región primaria, réplica, backup |
| logs/auditoría | campos personales, destino y retención |
| IA/LLM | destino, retención, subprocesadores, propósito |
| correo | recorrido, contenido enviado, contrato |
| soporte/DR | acceso transfronterizo, procedimiento y llaves |

El ejercicio usa políticas ficticias: público puede ir a cl-aula o region-b-aula, reservado/sensible sólo cl-aula, desconocido o ruta vacía falla. Es requisito organizacional inventado, NO regla legal chilena. Consultar texto consolidado de Ley 19.628 y reforma 21.719 con vigencia/modificaciones aplicables, Ley 21.663 y normativa sectorial/contratos según entidad (módulo 31), no asumir que todos los datos deben residir localmente o que todo SaaS es operador de importancia vital. Las versiones de Ley Chile pueden mostrar textos diferidos; verificar vigencia exacta con asesoría antes de decisión real.

Para tus clientes de RRHH/firma, documenta mapa de datos, clasificación, responsable y subprocesadores, minimización, retención, obligaciones y respuesta a incidentes. Configura backups/DR en destinos autorizados, no exportar documentos a cuenta personal ni usar datos reales para pruebas. Este apartado enseña diligencia técnica, no dictamen legal ni auditoría de proyectos actuales.

## Práctica y evidencia

- [Laboratorio 20: datos](laboratorios/20-datos.md) · [Código](codigo/datos.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R654, R655, R656 en el [catálogo de fuentes](../../docs/referencias.md).
