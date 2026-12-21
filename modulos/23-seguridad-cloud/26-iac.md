# Lección 26 — Infraestructura como código: declarativo, plan, apply y fronteras

[Índice](README.md) · [Anterior](25-postura.md) · [Siguiente](27-state.md)

Terraform/OpenTofu modelan infraestructura mediante configuración declarativa, providers, state y plan. Provider traduce operaciones a API; puede ejecutar lectura/escritura según fase/config. HCL define variables, locals, recursos, outputs y módulos; un plan compara deseo y observación/state, puede marcar creación, actualización, reemplazo, destrucción o valores desconocidos. "terraform plan" no es necesariamente offline: refresca state y consulta providers salvo opciones/estructura, y puede acceder a credenciales/datos. No ejecutar configuraciones no revisadas ni init que instale provider externo en producción. Bloquea destrucción inesperada y valores críticos desconocidos.

~~~text
código revisado -> init/validate -> plan
   -> revisión de efectos+policy -> apply autorizado (fuera del curso)
   -> observar estado y drift -> retest/rollback
~~~

El script plan.py analiza JSON sintético reducido con resource_changes y change.actions/after; exige public false y encrypted true, detecta acciones no previstas, delete, faltante y duplicados JSON. No es parser de plan completo, no maneja before/after_unknown, provider semantics o sensitive paths; en plan real revisar format_version, resource type y valores desconocidos. Un plan con varios recursos legítimos requiere política por tipo. No convertir fixture en detector universal de exposición ni ejecutar apply por pasar un linter.

El taller de referencia contiene HCL sin providers externos ni recursos cloud (terraform_data integrado, sólo datos ficticios, output no sensible). No se probó Terraform/OpenTofu porque no están instalados. El protocolo exige init sin backend externo, validate y plan en directorio aislado; no apply. Para tu VPS, IaC puede ayudar a reproducir reglas y estructura, pero sólo proveedor soportado y con provider/token de mínimos privilegios, revisión de plan y consola. No introducir credenciales reales en código.

## Práctica y evidencia

- [Laboratorio 23: plan](laboratorios/23-plan.md) · [Código](codigo/plan.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R662, R663, R664 en el [catálogo de fuentes](../../docs/referencias.md).
