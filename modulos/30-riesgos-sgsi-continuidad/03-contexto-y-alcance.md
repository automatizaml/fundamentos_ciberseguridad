# 03 · Contexto, objetivos, partes interesadas y alcance

**Competencia:** delimitar un sistema de gestión y evitar fronteras que oculten dependencias.

Antes de listar riesgos, construye un mapa de objetivos: generar ingresos, cumplir fechas, preservar confianza, asegurar integridad de transacciones y mantener capacidades. Pregunta qué nivel de desempeño requiere el negocio. El volumen y el calendario cambian la criticidad. La nómina de una planta puede tener demanda modesta durante semanas y sufrir un límite rígido a fin de mes. El sistema documental puede admitir una espera moderada para búsquedas generales, pero no para un vencimiento contractual.

## Cómo delimitar

El alcance debe expresar servicios, ubicaciones, unidades, procesos, información y relaciones con terceros. Describe control organizacional versus dependencia externa. En un SaaS de aula, el alcance es «operación del portal documental, desde recepción de documento hasta firma, entrega de evidencia y retención, incluyendo soporte, administración y servicios contratados que sostienen el proceso». No es «todo lo que hay en el VPS». Un proveedor no pertenece necesariamente al SGSI interno, pero el riesgo de su servicio y las responsabilidades de la interfaz sí deben ser gestionados.

| Interfaz | Qué necesita el negocio | Evidencia a buscar |
|---|---|---|
| Cliente ↔ portal | identidad, autorización y disponibilidad | prueba de flujo con datos sintéticos |
| Portal ↔ proveedor correo | entrega y seguimiento sin fuga | controles de envío, contrato y prueba |
| Portal ↔ DB/objetos | consistencia y separación | restauración conjunta y pruebas multitenant |
| Equipo ↔ proveedor infraestructura | recuperación y soporte | acuerdo, acceso de emergencia, ensayo |
| Operación ↔ RRHH | alta/cambio/baja de personas | trazas y revisión de permisos |

## Contexto no técnico

Un proyecto que incorpora IA puede tratar información de un cliente bajo condiciones diferentes a otro. Un contrato puede definir requisitos de ubicación o uso; hay que confirmar los términos y la legislación aplicable, no asumirlos. Una pyme puede carecer de suplentes para una función crítica: el riesgo no se resuelve comprando un segundo VPS. Los cambios climáticos son una consideración explícita de contexto en las enmiendas 2024 a normas de gestión; analiza relevancia (p. ej. interrupciones de energía/conectividad, acceso físico, proveedor en zona expuesta) y expectativas de partes interesadas. No significa declarar automáticamente que todos los riesgos climáticos aplican.

## Documento de alcance mínimo

1. Propósito, servicios y límites.
2. Dependencias, interfaces, exclusiones justificadas y condiciones de validez.
3. Dueños de procesos, activos, controles y riesgos.
4. Partes interesadas y requisitos verificables (fuente/versiones).
5. Frecuencia de revisión y disparadores: nuevo proveedor, cliente, región, arquitectura o proceso crítico.

Una exclusión es distinta a una decisión de no implementar un control. Una exclusión de alcance debe ser defendible y no hacer engañosa la declaración del sistema de gestión.

**Ejercicio:** dibuja el flujo de una factura o contrato ficticio, marca los límites, incluye una dependencia humana y un proveedor. Prueba si la caída de algo excluido podría impedir el objetivo. Si sí, documenta interfaz y tratamiento. Usa [plantilla de alcance](plantillas/01-alcance.csv). Fuentes: [ISO/IEC 27001 y enmienda](referencia/fuentes.md#r910); [ISO 22301](referencia/fuentes.md#r914).
