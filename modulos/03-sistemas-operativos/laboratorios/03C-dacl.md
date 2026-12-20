# 03-C — Evaluación de ACE en una DACL simulada

[Índice](../README.md) · [Teoría](../05-seguridad-windows.md) · [Código](../codigo/dacl_modelo.py)

**Tiempo:** 60–90 min. **Alcance:** listas Python e identidades ficticias. No se crean cuentas ni se modifican ACL Windows. Es un subconjunto conceptual, no una reimplementación de AccessCheck.

```bash
python3 codigo/dacl_modelo.py
```

Salida verificada:
```text
Lectura: True
Escritura: False
Ambas: False
DACL vacía: False
```

El token se representa con un conjunto de sujetos. Cada ACE contiene efecto y derechos. La DACL es una lista ordenada; el programa mantiene derechos pendientes. Un efecto denegar sobre un derecho pendiente solicitado devuelve falso; uno permitir resta los derechos concedidos; cuando no queda ninguno, devuelve verdadero. Si no se encuentran suficientes ACE, devuelve falso.

## Razonar antes de ejecutar

```python
import sys
sys.path.insert(0, "codigo")
from dacl_modelo import ACE, autoriza
token = {"Ana", "Lectores"}
a = ACE("Ana", "denegar", frozenset({"escribir"}))
b = ACE("Lectores", "permitir", frozenset({"leer", "escribir"}))
assert autoriza(token, {"leer"}, [a, b])
assert not autoriza(token, {"leer", "escribir"}, [a, b])
assert autoriza(token, {"escribir"}, [b, a])
assert not autoriza(token, {"leer"}, [])
assert autoriza(token, {"leer"}, None)
```

Al invertir el orden solamente en Python, la segunda lista concede toda la solicitud antes de alcanzar la denegación. Una DACL canónica sigue reglas de orden; en producción no propongas invertirse para obtener permisos. None modela DACL nula, [] lista vacía. No configurar una DACL nula real. En ambos casos otros controles del sistema quedarían fuera de esta simulación.

## Desafío

Agrega un sujeto Auditores que solo lee. Construye seis pruebas: Ana lee, no escribe, auditor lee, no borra, sujeto sin derechos no lee, ACE con derecho GESTION rechazada. Demuestra qué ocurre si un usuario tiene dos grupos con permisos distintos para una solicitud conjunta. Explica qué elementos Windows reales quedan omitidos: token con atributos de grupo, privilegios, herencia, integridad, tipos de ACE y derechos por objeto.

Ejecuta suite. **Evidencia:** tabla token–solicitud–DACL–resultado; código de pruebas; limitaciones. Si hay fallo de aserción, comprueba el orden y conjunto de derechos, no cambies controles de Windows.
