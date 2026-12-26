# Lección 10 — Endpoint, antivirus, EPP, EDR y telemetría: fronteras de capacidad

[Índice](README.md) · [Anterior](09-cobertura.md) · [Siguiente](11-sensor.md)

## Desarrollo técnico

Antivirus tradicional puede detectar firmas/heurísticas de contenido; EPP integra prevención; EDR recoge información de endpoint (proceso, archivo, red, identidad según plataforma y config) para investigación y acciones de respuesta; XDR agrega dominios. Los nombres comerciales se superponen y características dependen de licencia, versión, OS y conectividad. No asumir que un EDR previene todas acciones ni detecta lo que no puede observar. En contenedor, sensor host y agente en contenedor ven dominios distintos; un agente no reemplaza hardening M21/22. En servidores, carga y compatibilidad requieren piloto y exclusiones mínimas aprobadas.

Flujo endpoint→sensor→buffer→manager→normalización→analytics→alerta→caso. Telemetría rica puede incluir nombres, comandos, rutas, procesos y contenidos sensibles; minimiza y protege acceso. Sensor privilegiado aumenta superficie de supply chain: firma/provenance, actualización y hardening, canal autenticado y control de cambios. Mismo host que observa puede estar comprometido; salud sensor independiente, versión esperada y middleware de entrega. sensor.py distingue OFFLINE, POLICY_DRIFT, BLIND y OK. Heartbeat positivo sin evento canario demuestra conectividad, no cobertura. No desactivar protección como diagnóstico; verificar config en portal autorizado, consultar documentación y soporte.

## Práctica y evidencia

- [Laboratorio 07: sensor](laboratorios/07-sensor.md) · [Código](codigo/sensor.py)
- [Laboratorio 08: procesos](laboratorios/08-procesos.md) · [Código](codigo/procesos.py)
- [Laboratorio 11: baseline](laboratorios/11-baseline.md) · [Código](codigo/baseline.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R785, R768, R769, R791 en el [catálogo de fuentes](../../docs/referencias.md).
