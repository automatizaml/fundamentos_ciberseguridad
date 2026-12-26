# 07 · Inventario, clasificación y ciclo de vida de los activos

**Competencia:** mapear activos primarios y de soporte y asignar requisitos diferenciados.

No todo activo tiene la misma naturaleza. Un contrato es información primaria, una tabla y un almacén de objetos son implementaciones, una identidad privilegiada habilita acciones, una persona custodia conocimiento, un proveedor presta una capacidad. Si el inventario solo enumera servidores no permitirá explicar qué proceso queda afectado. El módulo 14 enseña reconciliación técnica; aquí incorporamos valoración de negocio.

## Registro útil

| ID | Activo | Tipo | Responsable | Confidencialidad | Integridad | Disponibilidad |
|---|---|---|---|---|---|---|
| A01 | contrato firmado ficticio | información | dueño documental | restringida | crítica | alta |
| A02 | evidencia y auditoría | información | cumplimiento | restringida | crítica | alta |
| A03 | servicio DB | tecnología | TI | alta | crítica | alta |
| A04 | cuenta administración | identidad | TI | crítica | crítica | alta |
| A05 | procedimiento de nómina | proceso | RRHH | restringida | crítica | crítica en cierre |

Las escalas necesitan definiciones. «Restringida» puede significar acceso solo para roles y tenant autorizados, registro de exportación y minimización. La clasificación de integridad crítica exige cambios autorizados, trazabilidad y recuperación de versiones. La clasificación puede heredarse en derivados: embeddings, índices vectoriales, cachés, logs, copias, exportaciones y ambientes de pruebas. No es correcto tratar un vector o un hash de una identidad como público por defecto.

## Vida del activo

Creación → clasificación → uso → transferencia → respaldo → retención → disposición. En cada etapa hay requisitos que pueden cambiar. Una fila borrada de la aplicación puede continuar en backups o índices; la estrategia de eliminación y restauración debe contemplar el ciclo completo bajo requisitos acordados. No confundir clasificación de sensibilidad con pérdida financiera ni con clasificación legal.

## Criticidad y dependencia

No sumes «valor» del contrato al «valor» del servidor y a cada copia si todos representan la misma pérdida. Un activo de soporte puede tener poca reposición material y enorme impacto por dependencia. Para definir valor, pregunta cuánto afecta su falta al proceso y qué alternativas existen. El grafo de dependencias se desarrolla en capítulos 27–29.

**Práctica:** usa [inventario](plantillas/03-activos.csv) y laboratorio [trazabilidad](laboratorios/L01-trazabilidad.md). Añade una caché y un proveedor, detecta activos huérfanos y decide clasificación de una copia temporal. No recolectes datos reales. Fuentes: [NIST CSF](referencia/fuentes.md#r916) y [IR 8286A](referencia/fuentes.md#r919).
