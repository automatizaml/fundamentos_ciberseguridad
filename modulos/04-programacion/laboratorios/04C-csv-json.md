# 04-C — Importar CSV y emitir JSON

[Índice](../README.md) · [Teoría](../04-csv-json.md) · [Código](../codigo/csv_json.py) · [Muestra](../datos/activos.csv)

**Tiempo:** 60–90 min. **Alcance:** seis filas sintéticas. No lee documentos de nómina ni exporta planillas reales.

```bash
python3 codigo/csv_json.py
```

```json
{
  "aceptados": 4,
  "por_tipo": {"estacion": 1, "servidor": 2, "servicio": 1},
  "rechazados": [4, 5]
}
```

La cuarta fila de datos (no cuarta línea física total, pues hay cabecera) repite ID AS-001. La quinta tiene criticidad 9. El parser usa csv.DictReader con cabecera exacta y strict=True; una estructura de CSV inválida interrumpe la importación, mientras una fila con valor incorrecto se contabiliza como rechazo. Reutiliza validar de inventario.py. Los tipos se definen explícitamente; CSV por sí solo no reconoce booleanos.

## Experimento

```python
import sys
sys.path.insert(0, "codigo")
from csv_json import convertir
cabecera = "identificador,tipo,criticidad,respaldo_verificado\n"
texto = cabecera + "AS-001,servidor,4,false\nAS-002,servidor,2,True\n"
assert convertir(texto)["rechazados"] == [2]
print(convertir(texto))
```

Ahora ensaya campos extra, campo faltante, comilla sin cerrar y cabecera distinta. Predice cuáles son rechazos de fila y cuáles son errores del archivo. No confundas un archivo completamente rechazado con un reporte de cero activos.

## Desafío

Añade una propiedad "sin_respaldo_verificado" entre activos aceptados. Para detectar regresión en el tratamiento de la cadena "false", usa dos filas válidas con booleanos opuestos y verifica conteo 1. Propón política de cabeceras evolutivas e importaciones parciales: ¿cuándo bloquearías toda carga aunque existan filas válidas?

**Evidencia:** resumen reproducible, cinco casos y decisión de tratamiento. No abras textos no confiables como fórmulas en una hoja de cálculo. Para código de producción, límites por campo y validación de exportaciones según consumidor. Limpieza: solo copias propias; el programa base escribe stdout, no archivos.
