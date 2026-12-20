# Soluciones orientativas, rúbrica y retroalimentación

[Evaluación](evaluacion.md) · [Inicio](README.md)

## Preguntas de conceptos

1. Confidencialidad. Autenticar establece quién es el sujeto según el mecanismo; autorizar decide la operación sobre el recurso concreto. Otorga 2 puntos por identificar CIA y 3 por distinguir ambos.
2. Integridad. Registro protegido de cambios o comparación de una copia con referencia confiable, según contexto. El hash no prueba quién cambió el dato. Otorga 2 por propiedad, 3 por evidencia y límite.
3. Se conoce que la copia existe, no que sea completa, restaurable ni compatible con RTO/RPO. Otorga 2 por distinción, 3 por proponer restauración de prueba.
4. Amenaza: uso indebido; vulnerabilidad: autorización sin control por documento; riesgo: posible divulgación con consecuencia material. Otorga hasta 5 por la cadena causal.
5. El mínimo privilegio reduce el conjunto de acciones posibles; cuentas individuales favorecen trazabilidad. Compartir credenciales dificulta atribución. Otorga hasta 5 por explicar ambos.
6. Un hash deriva de bytes; no autentica la referencia ni al firmante. Puede ser reemplazado junto al archivo si no hay protección independiente. Otorga hasta 5 por límites.

## Aplicación

7. Límite persona–portal: verificar identidad y permiso; límite portal–datos: conceder a la cuenta de servicio permisos específicos y comprobar acceso y rechazo. Puntos: 4 diagrama, 4 controles contextualizados, 2 evidencia.
8. Autorización: preventivo, con pruebas positivas y negativas. Alerta: detectivo, con evento sintético y tiempo/registro. Restauración: correctivo, con copia recuperada, comparación y tiempo. Puntos: 3 clasificaciones, 6 pruebas, 1 límite.
9. Responsable y política: Gobernar. Inventario y evaluación: Identificar. Controles: Proteger. Monitoreo: Detectar. Responder y Recuperar abordan gestión de incidente y recuperación. No son una cascada obligatoria. Puntos: 6 funciones, 4 por explicar interacción.

## Laboratorio A — Ejemplo

| ID | Escenario | P | I | Puntaje | Control y evidencia |
|---|---|---:|---:|---:|---|
| R01 | Divulgación de documentos por falta de autorización por recurso | 4 | 5 | 20 | Política por documento; caso positivo y negativo |
| R02 | Pérdida de datos tras falla; respaldo no restaurado | 3 | 5 | 15 | Restauración a un entorno de prueba; tiempo y revisión de datos |
| R03 | Acciones no reconstruibles por registro incompleto | 3 | 3 | 9 | Eventos sintéticos con campos de correlación y revisión |

Cada valor es supuesto didáctico; acepta alternativas razonadas. Puntúa 5 por inventario/diagrama, 5 por formulación causal, 5 por puntuación y 5 por control/evidencia/propietario.

## Laboratorio B

- Coincidencia inicial con referencia original (4 puntos).
- Diferencia después de alterar únicamente la copia (4).
- Coincidencia después de restaurar (4).
- Pruebas automatizadas ejecutadas y registro de salida (4).
- Explicación de límites sobre referencia, autenticidad y causa (4).

Un resultado distinto al esperado no supone por sí mismo un error de aprendizaje si se diagnostica y documenta correctamente; no marques una comprobación como exitosa sin evidencia. Las pruebas fallidas requieren investigación antes de considerar concluidas las prácticas.
