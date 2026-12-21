# Laboratorio S — Contraste masivo contra FIRST

[Teoría](../22-cvss40-verificacion.md) · [Código](../codigo/cvss40_contraste.py)

**Objetivo:** diferenciar validación unitaria, comparación de regresiones, enumeración exhaustiva acotada y muestreo reproducible. Es una práctica opcional avanzada.

Después de R, obtén adicionalmente la versión Raw de [cvss_score.js](https://github.com/FIRSTdotorg/cvss-v4-calculator/blob/c5b0d409ae9f57c44264c6ce5f27d89298e1d32a/cvss_score.js), blob Git esperado `80ba4bade603324eec196f1fac1c736e22dd63a5`. Lee su licencia y código; si no puedes revisar esas condiciones, limítate a las 23 regresiones del laboratorio R. No uses un archivo distinto ni código descargado arbitrariamente. Node.js debe estar instalado previamente. Usa una máquina de aula sin red ni credenciales, y sin privilegios elevados.

```bash
node --version
python3 --version
git hash-object "$DATOS/cvss_score.js"
python3 -B codigo/cvss40_contraste.py --datos "$DATOS"
```

Oráculo: total 116998; coinciden 116998; dif_macro 0; dif_score 0; dif_decimal 561; 104976 base, 12000 aleat, 22 ejemplo. El programa devuelve código 1 si no coincide la referencia. Una excepción técnica también implica ejecución fallida, no resultado válido.

## Actividad

1. Calcula a mano el tamaño del producto cartesiano base.
2. Explica por qué una semilla permite repetir la secuencia de generación bajo el mismo entorno, pero no hace representativa a la muestra contextual.
3. Examina el caso de frontera del anexo G. Conserva ambos resultados junto al vector y a la revisión de referencia.
4. Redacta una conclusión que no confunda compatibilidad observada con certificación, ni con exhaustividad ambiental.

El cálculo en Python y los casos de regresión no necesitan Node; el contraste introduce ejecución de código de terceros revisado y fijado exclusivamente para el oráculo. El contexto vm no sustituye aislamiento del sistema.
