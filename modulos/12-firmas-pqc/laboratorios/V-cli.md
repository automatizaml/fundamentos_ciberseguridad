# Laboratorio V — OpenSSL: comandos de firma, certificado, CMS y TSP

[Índice](../README.md) · [Código](../codigo/cli.py) · [Catálogo E](../anexos/E-comandos.md)

**Objetivo:** asociar cada comando con evidencia, algoritmo y resultado de rechazo. OpenSSL 3.5.10 en Linux. Todas las operaciones se limitan al directorio temporal creado por el wrapper con umask 077, datos sintéticos y CA de aula no instalada. Nunca adaptar rutas a claves reales.

## 1. Ejecución

```bash
python3 -B codigo/cli.py rsa-positive
python3 -B codigo/cli.py rsa-changed
python3 -B codigo/cli.py cert-ku
python3 -B codigo/cli.py verify-wrong-purpose
python3 -B codigo/cli.py cms-print
python3 -B codigo/cli.py cades-missing-ess
python3 -B codigo/cli.py ts-verify-query
python3 -B codigo/cli.py ts-nonce-mismatch
```

Observa que la salida del wrapper expresa (coincidencia de resultado previsto, éxito esperado de proceso hijo), no «certificado válido». Lee diccionario CASES y argumentos fijos del programa, e indica cuáles sólo inspeccionan y cuáles verifican. Los ejemplos de cms sin -signer en este wrapper ilustran rutas/propósito en una jerarquía exclusiva de aula; los programas cms.py/cades.py además fijan certificado esperado y comparan salida con contenido.

## 2. Regresión

```python
from cli import case,CASES
for c,(_,expected) in CASES.items():
    assert case(c)==(True,expected)
print(len(CASES))
```

Ejecuta en PYTHONPATH=codigo python3 -B. Resultado: 32 casos. Diferencia inspección ASN.1 y verificación CMS; separación de propósito smimesign/timestampsign; algoritmo de firma RSA-PSS y digest; nonce mismatched.

## 3. Evidencia y cierre

Completa una matriz con caso, propósito, flags, expectativa, resultado y explicación. Las negativas no son problemas que resolver deshabilitando verificaciones. No se emiten certificados de negocio, no hay red ni CA del sistema. Temporales se eliminan sin garantía de borrado forense. Si una versión no soporta opciones, registra incompatibilidad y utiliza otro ambiente aislado. 
