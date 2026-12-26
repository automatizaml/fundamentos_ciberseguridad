# 08. Diseño, implementación y eficacia operacional

[Índice](README.md)

**Objetivo: separar tres niveles de comprobación.**

## Desarrollo

Diseño: ¿el control, si se sigue, alcanza objetivo? Implementación: ¿existe y está configurado en scope? Eficacia operacional: ¿funcionó en el periodo y condiciones pertinentes? MFA policy puede ser diseño; configuración de IdP por grupo, implementación; prueba login con factores, revocación y población de cuentas en periodo, operación. Captura de pantalla de una cuenta no demuestra todas. 

Para un control automatizado examinar versión de código/config, ejecutar casos y obtener evidencia de operación periódica y cambios. Para control manual (aprobación de acceso) revisar segregación, registros y muestras. Automatización no elimina errores de configuración ni gaps. 

Ejemplo: backup writer tiene rol mínimo en diseño y archivo declarativo. Si restore independiente no se prueba, la eficacia permanece parcial. Si prueba de tenencia cruzada devuelve dato, FAIL aunque diseño sea correcto. Falla observada en evidencia válida no se diluye con pruebas positivas. 

El curso distingue exactamente modelado local de prueba nativa. SQLite local demuestra consulta parametrizada/tenant y rollback, no RLS PostgreSQL ni calidad de sistemas reales. NO_EJECUTADO para plataformas. 

## Práctica y referencias

Ejercicio: construir matriz tres niveles para Firmatraza, indicar criterio y evidencia en cada celda. Referencia NIST 53A.

[Fuentes oficiales](referencia/fuentes.md).
