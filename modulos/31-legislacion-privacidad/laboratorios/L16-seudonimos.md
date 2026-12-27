# L16-seudonimos · HMAC estándar con llave pública de aula, separación por tenant; no anonimización.

**Objetivo medible:** reproducir todos los casos del fixture, identificar qué condición cambia y justificar por qué el resultado no es una decisión jurídica.

## Preparación y ejecución

Desde la carpeta del módulo, Python 3.10+ (zoneinfo con base de zonas disponible). No instalar servicios ni usar datos personales.

```bash
python3 codigo/demo.py L16-seudonimos
python3 -m unittest discover -s tests -p 'test_laboratorios.py' -k L16_seudonimos -v
```

**Código:** [`seudonimo`](../codigo/privacidad.py), [CLI](../codigo/demo.py), [fixture cerrado](../fixtures/casos.json).

## Mecanismo

HMAC estándar con prefijo de longitud evita ambigüedad de concatenación. Llave pública solo fixture.

## Oráculo de casos

| Caso | Resultado esperado (JSON) |
|---|---|
| 1 | `"78f45fdabd58fb8738da9b1f871866ee9d20ca65b451aea589b10941e2342acd"` |
| 2 | `"d179286a741abc4fc00420da05cb2cfe1fad506f7a1e4121ef04dfb37742de15"` |
| 3 | `"52b15f2c1708e53d55ca377690dbd059180f5a94c588e36ff1a4c6ee2062aa17"` |
| 4 | `"HOLD"` |

Cada salida de demo contiene resultado y esperado. La regresión compara ambos mediante igualdad de estructuras; para casos negativos se exige la denegación/pendiente previsto.

## Modificación guiada

Cambia tenant y llave; comprueba diferencia, explica por qué sigue siendo seudónimo.

Crea una copia local del fixture de enseñanza si quieres experimentar; agrega caso con oráculo escrito antes de ejecutar. No uses identificadores o documentos reales. Registra qué cambió, resultado y limitación.

**Criterio de término:** todos los casos pasan y sabes explicar un caso negativo. No significa cumplimiento normativo ni habilitación de producción.
