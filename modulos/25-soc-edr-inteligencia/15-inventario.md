# Lección 15 — Inventario y baseline de endpoints, aplicaciones y versiones

[Índice](README.md) · [Anterior](14-archivo.md) · [Siguiente](16-herramientas.md)

## Desarrollo técnico

Sin inventario no hay denominador de coverage ni priorización. Registra identificador estable, owner, criticidad, OS/kernel, función, entorno, fecha última observación, zona de confianza, sensor y versión/policy, dependencias, fuente. Evita seriales, usuario y datos innecesarios en material público. Estado esperado se obtiene de despliegue aprobado, no de primer snapshot de máquina posiblemente comprometida. Drift puede autorizado, accidental o no aprobado. baseline.py compara expected={api:v1,agent:v2}, observed={api:v2,helper:v1}; missing agent, extra helper, changed api; no infiere causa. Baseline incluye tiempo y procedencia firmada cuando aplica. Si activo desaparece, distinguir retirado, fuente perdida, falta permiso o fuera scope. No declarar absent=seguro.

Syscollector/Wazuh y osquery ofrecen inventario según config/capacidad; no equivalen a CMDB completa. Export mínimo y reconciliación con compra/owner/deployment. Para VPS, slot de host, contenedor, aplicación y DB son capas; una imagen nueva puede reemplazar contenedor con ID diferente legítimamente. Un EDR en host no observa semántica de auth interna. Reconciliar IDs de tenant y separar datos privados. Reporta cobertura: activos previstos, activos observados, agentes saludables, eventos canarios, casos probados. Crea plantilla y verifica fecha; no recolectar inventario de sistemas reales aquí.

## Práctica y evidencia

- [Laboratorio 11: baseline](laboratorios/11-baseline.md) · [Código](codigo/baseline.py)
- [Laboratorio 07: sensor](laboratorios/07-sensor.md) · [Código](codigo/sensor.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R772, R771, R757 en el [catálogo de fuentes](../../docs/referencias.md).
