# Anexo 04-B — Catálogo regex y validación

[Índice](../README.md) · [Teoría](../03-expresiones-regulares.md)

Motor Python re 3.12 como referencia. Los dialectos de grep, Bash, PowerShell/.NET y otros motores no son idénticos. Usa raw strings Python. En este catálogo los fragmentos son expresiones sobre cadenas ficticias; E = evaluación de texto, sin efectos externos. Importa `import re`.

| Tipo | Expresión | Resultado / interpretación |
|---|---|---|
| E | `re.fullmatch(r"AS-[0-9]{3}","AS-123")` | objeto Match, cadena completa |
| E | `re.fullmatch(r"AS-[0-9]{3}","AS-123x")` | None |
| E | `re.search(r"AS-[0-9]{3}","id AS-123 fin")` | Match parcial |
| E | `re.match(r"AS-","AS-123x")` | inicio coincide; no equivale a fullmatch |
| E | `re.findall(r"[0-9]+","a12 b34")` | ["12","34"] |
| E | `[m.span() for m in re.finditer(r"OK","OK OK")]` | [(0,2),(3,5)] |
| E | `re.sub(r"[0-9]","x","AS-123")` | AS-xxx |
| E | `re.split(r"[ ,]+","a, b c")` | ["a","b","c"] en texto simple |
| E | `re.escape("a.b")` | a\.b, literal con metacarácter escapado |
| E | `re.fullmatch(r"a.b","a_b")` | Match, punto acepta carácter salvo LF por defecto |
| E | `re.fullmatch(r"a\.b","a_b")` | None, punto literal |
| E | `re.fullmatch(r"[A-Z]{2}","OK")` | Match |
| E | `re.fullmatch(r"[^0-9]+","ABC")` | Match, clase negada |
| E | `re.fullmatch(r"a?b","b")` | Match, cero o una a |
| E | `re.fullmatch(r"a*b","b")` | Match, cero o más (evita patrones ambiguos) |
| E | `re.fullmatch(r"a+b","b")` | None, al menos una a |
| E | `re.fullmatch(r"[0-9]{1,3}","1234")` | None, máximo tres dígitos |
| E | `re.fullmatch(r"OK\|ERROR","ERROR")` | Match, alternativa (pipe de regex) |
| E | `re.fullmatch(r"(?:OK\|ERROR)","OK")` | grupo no capturante |
| E | `re.fullmatch(r"estado=(?P<e>OK\|ERROR)","estado=OK").group("e")` | OK, grupo nombrado |
| E | `re.fullmatch(r"([A-Z]+)-([0-9]+)","AS-12").groups()` | ("AS","12") |
| E | `re.fullmatch(r"\d","٣") is not None` | True en modo Unicode |
| E | `re.fullmatch(r"[0-9]","٣") is None` | True, ASCII explícito |
| E | `re.fullmatch(r"\d","٣",re.ASCII) is None` | True |
| E | `re.fullmatch(r"OK","ok",re.IGNORECASE)` | Match, solo aplicar si contrato permite |
| E | `re.findall(r"^OK","OK\nOK",re.MULTILINE)` | dos coincidencias |
| E | `re.fullmatch(r".+","a\nb")` | None sin DOTALL |
| E | `re.fullmatch(r".+","a\nb",re.DOTALL)` | Match, punto incluye LF |
| E | `re.search(r"OK$","OK\n")` | Match antes de LF final |
| E | `re.fullmatch(r"OK","OK\n")` | None |
| E | `re.findall(r"\bOK\b","OK OKAY")` | ["OK"], frontera de palabra dependiente de modo |
| E | `re.search(r"(?<=id=)[0-9]+","id=12").group()` | "12", vistazo atrás de longitud fija |
| E | `re.search(r"AS(?=-)","AS-001").group()` | "AS", vistazo adelante |
| E | `re.findall(r"<.*?>","<a><b>")` | dos fragmentos, cuantificador no codicioso; no parser HTML |
| E | `re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}","2026-02-30")` | Match de forma, fecha real inválida |
| E | `re.fullmatch(r"[0-9]{1,5}","60001")` | Match de forma, excede límite del laboratorio |

## Patrones completos del caso

```python
import re
p = re.compile(r"AS-[0-9]{3}", re.ASCII)
def id_valido(s):
    return type(s) is str and len(s) == 6 and p.fullmatch(s) is not None
```

Para validar eventos usa [lector_logs.py](../codigo/lector_logs.py), que limita volumen y combina fecha/rango. No aceptes expresiones regulares arbitrarias de fuentes no confiables; patrones ambiguos y repeticiones anidadas pueden tener excesivo retroceso. No utilices regex simples como validadores universales de correos, JSON, SQL, HTML o URLs. Para formatos estructurados usa parsers establecidos y contratos. R34.
