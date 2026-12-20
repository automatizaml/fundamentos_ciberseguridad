# E — Catálogo de comandos de cálculo, consulta y pruebas

[Índice](../README.md) · [Referencias](../../../docs/referencias.md)

Ejecutar desde carpeta del módulo, en entorno propio de desarrollo. No instalar dependencias ni modificar configuración/servicios. Python 3.12.16 fue verificado en Linux; en Windows suele utilizarse py -3 o python y en macOS python3 según instalación. En PowerShell las comillas exteriores simples pueden resultar más cómodas para los ejemplos, contrastar consola. Los bloques de los laboratorios importan por ruta código (PYTHONPATH de sesión o ejecutar desde codigo). No usar en credenciales reales; todas las operaciones son matemáticas. Los comandos de información OpenSSL y alternativas Windows/macOS no son requisito. Se distingue ejecución verificada en el registro.

## Versión y entorno

| Comando | Interpretación |
|---|---|
| `python3 --version` | Versión probada, no solo requisito nominal |
| `python3 -B -c 'import sys; print(sys.version_info[:3])'` | Tupla versión |
| `python3 -B -c 'import sys; print(sys.byteorder)'` | Orden de byte nativo, no contrato de red |
| `python3 -B -c 'import struct; print(struct.calcsize("!I"))'` | Tamaño estándar entero network order |
| `python3 -B -c 'import math; print(math.isqrt(97))'` | Raíz entera exacta |
| `python3 -B -c 'import math; print(math.gcd(240,46))'` | MCD |
| `python3 -B -c 'print(pow(17,-1,3120))'` | Inverso modular estándar |
| `python3 -B -c 'print(pow(7,13,19))'` | Exponenciación modular |
| `python3 -B -c 'from fractions import Fraction; print(Fraction(3,8))'` | Fracción exacta |
| `python3 -B -c 'import math; print(math.comb(8,3))'` | Combinatoria |
| `python3 -B -c 'import math; print(-math.expm1(-2**(-128)))'` | Estabilidad logarítmica/exponencial |
| `python3 -B -c 'print((2**2048-1).bit_length())'` | Tamaño matemático, no clave |
| `python3 -B -c 'import secrets; print(len(secrets.token_bytes(16)))'` | Solo longitud, no guardar/imprimir bytes |

## Programas

| Comando | Finalidad |
|---|---|
| `python3 -B codigo/bits.py` | Representación |
| `python3 -B codigo/modular.py` | MCD, inverso, potencias, CRT |
| `python3 -B codigo/primos.py` | Primalidad acotada |
| `python3 -B codigo/grupos.py` | Órbitas y unidades |
| `python3 -B codigo/gf256.py` | Aritmética de campo, no AES |
| `python3 -B codigo/probabilidad.py` | Fracciones |
| `python3 -B codigo/entropia.py` | Distribuciones sintéticas |
| `python3 -B codigo/azar.py` | Sesgo, API sin revelar bytes |
| `python3 -B codigo/colisiones.py` | Cálculo, no búsqueda |
| `python3 -B codigo/puente_clasico.py` | Igualdades RSA/DH no seguras |
| `python3 -B codigo/curva.py` | Curva fija de juguete |
| `python3 -B codigo/polinomios.py` | Anillo, ruido simbólico sin KEM |

## Pruebas y documentación local

| Comando | Interpretación |
|---|---|
| `python3 -B -m unittest discover -s tests -v` | Suite detallada |
| `python3 -B -m unittest discover -s tests -q` | Resumen |
| `python3 -B -m unittest discover -s tests -p 'test_matematica.py' -v` | Patrón de archivo |
| `python3 -B -m unittest discover -s tests -k crt -v` | Casos CRT |
| `python3 -B -m unittest discover -s tests -k inverso -v` | Casos inversos |
| `python3 -B -m unittest discover -s tests -k Curva -v` | Casos ECC del juguete |
| `python3 -B -m unittest discover -s tests -k Azar -v` | Casos sesgo y API |
| `python3 -B -m pydoc math.gcd` | Ayuda de MCD local |
| `python3 -B -m pydoc secrets.randbelow` | Contrato de muestreo de API; no generar secreto |
| `python3 -B -m pydoc builtins.pow` | Contrato de pow |
| `python3 -B -m pydoc fractions.Fraction` | Ayuda de racionales |
| `python3 -B -m pydoc random.Random` | API para simulación; no criptografía |

## Alternativas de plataforma y consulta opcional

| Comando | Interpretación |
|---|---|
| `py -3 --version` | Windows Python launcher si instalado; no probado |
| `py -3 -B -m unittest discover -s tests -v` | Windows, sintaxis prevista; no probado |
| `python3 -B -m unittest discover -s tests -v` | macOS si versión compatible; no probado en macOS |
| `openssl version` | Información de herramienta disponible, sin generar claves |
| `openssl version -a` | Metadatos de instalación; no publicar rutas/host innecesarios |

**Total:** 42 filas de comandos (incluye equivalencias). Para ejecutar todos los laboratorios no se necesita OpenSSL ni otro programa criptográfico externo. No usar openssl para claves en esta unidad. Las selecciones de tests siempre deben mostrar el número de casos ejecutados; cero tests no es aprobación.
