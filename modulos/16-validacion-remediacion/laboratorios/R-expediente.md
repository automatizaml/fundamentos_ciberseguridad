# Laboratorio R — Expediente comparativo y decisión prudente

[Teoría](../18-integrador.md) · [Código](../codigo/expediente.py) · [Baseline sintético](../fixtures/baseline_simulado.json)

**Objetivo:** combinar registros históricos ficticios con resultados reales de una prueba de aula, emitir veredicto y distinguir cierre de demostración. Python 3.12 estándar, sin red; solo memoria y lectura de fixture propio.

```bash
python3 -B codigo/expediente.py
```

Cada uno de C-01, C-03 y C-06 muestra DEMOSTRACION: el estado actual cumple el contrato en el integrador, pero la línea de base no procede de un ensayo real. El control de regresión es PASA; retest queda PENDIENTE por procedencia, restore y monitoreo NO_EJECUTADO, revisión BLOQUEADO. La puerta devuelve PENDIENTE. No se usa el resultado del laboratorio M para declarar probado el retorno de un despliegue que no existe.

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from expediente import construir
e=construir()
assert [x["estado"] for x in e["comparaciones"]]==["DEMOSTRACION"]*3
assert e["controles"]["regresion"]=="PASA"
assert e["decision"]=="PENDIENTE"
print("3 demostraciones, regresiones actuales pasan, liberación pendiente")
PY
python3 -B -m unittest discover -s tests -k Expediente -q
```

El filtro Expediente ejecutó cuatro métodos y verificó además que una baseline cuyo fixture es distinto resulta NO_COMPARABLE. La revisión, ámbito e identificador del fixture actual se declaran en el integrador, no se copian del registro histórico.

**Entrega:** redacta un informe que explique por qué el candidato no puede liberarse pese a contar con 12/12 contratos actuales. Identifica las pruebas independientes que faltan y no alteres el fixture para fingir observaciones. El programa solo lee el JSON sintético y ejecuta funciones locales; cierra las conexiones de memoria.
