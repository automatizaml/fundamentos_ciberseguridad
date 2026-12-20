# Soluciones razonadas y rúbrica

[Volver al módulo](README.md) · [Evaluación](evaluacion.md)

Consulta después de intentar resolver cada ejercicio. Las propuestas de código son ejemplos; implementaciones equivalentes y pruebas adicionales son válidas. Los cinco programas base se verificaron; estas soluciones ilustrativas no se sometieron a una suite separada.

## I. Conceptos

1. Una implementación de Python y sus bibliotecas para cada plataforma permite reutilizar código fuente compatible. ISA es el contrato visible de instrucciones, registros y operaciones; una microarquitectura implementa esa ISA. Dos equipos de la misma ISA también pueden diferir ampliamente. No basta el nombre de la ISA para deducir rendimiento.
2. 258 = 0x0102 = 00000001 00000010. Big endian: 01 02; little endian: 02 01. Reducido módulo 256 es 2. No es un cambio de endianidad ni una conversión de signo.
3. PC ubica la instrucción en la secuencia según la ISA; registros generales mantienen operandos y resultados; RAM contiene datos e instrucciones según la arquitectura. Una interrupción externa llega por un evento externo al flujo inmediato (p. ej., temporizador), mientras una excepción síncrona deriva de ejecutar una instrucción (p. ej., fallo de página). El kernel coordina manejo y planificación.
4. 54 = 3×16+6: A → 2×16+6 = 38 y B → 4×16+6 = 70. B puede leer; no tiene permiso w y la escritura se debe rechazar. Son índices simulados.
5. Validar evita introducir datos fuera de la regla; escribir temporalmente evita modificar el destino en sitio; flush mueve datos del búfer Python; fsync solicita sincronización; reemplazo permite publicar el nuevo archivo según las garantías del sistema. No cubre toda pérdida de energía, concurrencia, autenticidad ni recuperación. Restaurar un respaldo conocido verifica una capacidad distinta y esencial.
6. Secure Boot comprueba componentes según la cadena de confianza y política de arranque; modo usuario limita operaciones privilegiadas; cifrado de disco protege determinados datos en reposo según el estado de claves. Una aplicación autenticada aún podría exponer datos de otra persona por fallos de autorización.

## II. Programación

Ejecuta desde el directorio del módulo; para los fragmentos, abre Python y agrega `sys.path.insert(0, "codigo")` luego de `import sys`.

### 7. Registro

```python
from representacion import crear_registro, leer_registro
r = crear_registro("año")
assert r.hex() == "53414431000461c3b16f"
try:
    leer_registro(r + b"x")
except ValueError:
    print("Sobrante rechazado")
else:
    raise AssertionError("No se rechazó")
```

Cabecera: 53 41 44 31 y 00 04. Contenido: 61 c3 b1 6f. Tres caracteres, cuatro bytes UTF-8.

### 8. CPU

```python
from cpu_simulada import CPU
c = CPU()
p = [
    ("MOV", "A", 11), ("MOV", "B", 17), ("ADD", "A", "B"),
    ("STORE", 3, "A"), ("LOAD", "B", 3), ("HALT",),
]
for paso in c.ejecutar(p):
    print(paso)
assert c.memoria[3] == c.registros["B"] == 28
try:
    CPU().ejecutar([("STORE", -1, "A")])
except ValueError:
    print("Dirección rechazada")
else:
    raise AssertionError("No se rechazó")
```

A y B primero reciben 11 y 17; ADD deja A=28, STORE guarda ese valor, LOAD deja B=28 y HALT no cambia los datos. La posición negativa no es válida en la ISA ficticia, aunque Python admita índices negativos de lista.

### 9. Memoria

```python
from memoria_virtual import Memoria
m = Memoria()
m.mapear("A", 1, 1, "rw")
m.mapear("B", 1, 3, "r")
m.escribir("A", 20, 77)
assert m.leer("A", 20) == 77
assert m.leer("B", 20) == 0
m.mapear("B", 2, 1, "r")
assert m.leer("B", 36) == 77
m.escribir("A", 20, 99)
assert m.leer("B", 36) == 99
```

El offset es 4. Primero las direcciones físicas son 20 y 52. Después B tiene otro mapeo a marco 1, y lee la misma posición física 20. El permiso de lectura restringe sus propias operaciones, no todas las escrituras de otros mapeos.

### 10. Persistencia

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from persistencia import actualizar
with TemporaryDirectory() as d:
    ruta = Path(d) / "registro.json"
    actualizar(ruta, {"version": 1, "monto": 1000})
    antes = ruta.read_bytes()
    try:
        actualizar(ruta, {"version": 2, "monto": 3.5})
    except ValueError:
        pass
    else:
        raise AssertionError("No se rechazó")
    assert ruta.read_bytes() == antes
```

Prueba adicional: simular OSError al invocar os.replace, comprobar igualdad del registro y ausencia de temporal sobrante. Existe en la suite base. Solo demuestra la ruta de error controlada.

## III. Caso

**11. Ejemplo de flujo:** entrada → parser limitado → proceso aislado y sin privilegios innecesarios → registro validado → temporal → publicación → copia de respaldo independiente. Ejemplo de controles:

| Capa | Control | Evidencia | Límite |
|---|---|---|---|
| Datos | Longitud y formato estricto | Pruebas de truncado, exceso y bytes inválidos | No autentica remitente |
| Ejecución | Recursos y permisos mínimos | Rechazo de operación no permitida en entorno propio | No corrige errores de lógica |
| Persistencia | Escritura temporal y actualización validada | Registro anterior intacto ante fallo simulado | No prueba corte energético |
| Recuperación | Respaldo y restauración aislada | Comparación de registro restaurado con versión esperada | No garantiza recuperación de modificaciones posteriores al respaldo |

**12. Perfil:** si muestra 64 y little, puede afirmarse que el proceso reporta punteros de 64 bits y orden little endian. No puede afirmarse que firmware esté actualizado, Secure Boot activo, disco cifrado o hipervisor correctamente configurado. Para firmware se necesitaría inventario y comparación contra información del fabricante; las comprobaciones dependen del sistema.

## Rúbrica

| Preguntas | Criterio | Puntos |
|---|---|---:|
| 1–6 | Por pregunta: 3 exactitud del mecanismo/cálculo, 2 justificación y límite | 30 |
| 7–10 | Por ejercicio: 4 implementación correcta, 3 evidencia de pruebas positivas y negativas pertinentes, 3 interpretación y alcance | 40 |
| 11 | Flujo coherente 4; cuatro controles con riesgo, evidencia y límite (4 c/u) | 20 |
| 12 | Dos afirmaciones sustentadas 2; cuatro no sustentadas 4; evidencia adicional pertinente 4 | 10 |
| Total | | 100 |

Meta pedagógica propuesta: 80/100 y no omitir errores críticos de autorización o aislamiento. Si no alcanzas la meta, repite el laboratorio relacionado con mayor brecha y escribe una reflexión sobre qué supuesto fue incorrecto.
