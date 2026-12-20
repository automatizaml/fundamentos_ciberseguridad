# Soluciones razonadas y rúbrica

[Índice](README.md) · [Evaluación](evaluacion.md)

Consulta después de intentar cada actividad. Fragmentos de solución ilustrativos; se verificaron programas y suite del módulo, no esta colección como suite separada.

## Parte I

1. "false" es texto no vacío; bool("false") es True. False es valor booleano; None puede representar ausencia; 0 entero cero. Son valores falsy algunos, pero no equivalentes. bool deriva de int; para contrato de criticidad que excluye booleanos, type(v) is int.
2. Entradas, precondiciones, salida y errores declarados. Excepción transfiere control a un manejador; with gestiona recursos según contrato. No convertir todo error en éxito: invisibiliza no verificabilidad o datos parciales. finally no garantiza ejecución ante todos los fallos abruptos.
3. search encuentra AS-001 como subcadena, fullmatch rechaza el sufijo. 2026-02-30 coincide con forma YYYY-MM-DD pero calendario no lo permite. Validar gramática y valores por separado.
4. Un campo CSV entrecomillado puede contener comas y saltos de línea. Usar csv.DictReader con dialecto y esquema apropiados. JSON puede contener campos faltantes/incorrectos, duplicados o valores fuera de rango. El importador rechaza una fila con datos incorrectos; una cabecera/sintaxis de archivo inválida impide interpretar todo.
5. Una huella igual compara bytes en el momento observado con referencia; distinto señala cambio; ausente no permite leer nombre esperado; no_verificable no permite concluir. Si quien cambia el archivo también cambia referencia, no hay garantía; la restauración y autoría requieren controles distintos.
6. "día" UTF-8 = 64 c3 ad 61; longitud cuatro, cabecera 00 04. Frame hex 00 04 64 c3 ad 61. recv devuelve hasta cantidad pedida; se repite hasta completar. b"" antes de completar significa flujo cerrado, protocolo incompleto.

## Parte II

Ejemplos en sesión Python desde directorio del módulo. Introduce `import sys; sys.path.insert(0,"codigo")`.

**7.** 

```python
from inventario import evaluar, EJEMPLO
cuarto = {"identificador":"AS-004","tipo":"servidor",
          "criticidad":4,"respaldo_verificado":False}
assert evaluar(EJEMPLO+[cuarto]) == {"total":4,"revisar":["AS-001","AS-004"]}
for datos in (EJEMPLO+[EJEMPLO[0]], [{**cuarto,"criticidad":False}]):
    try:
        evaluar(datos)
    except ValueError:
        print("Rechazo esperado")
    else:
        raise AssertionError
```

Duplicado rompe identidad única; False no es criticidad aceptada.

**8.**

```python
from lector_logs import resumen
base = "2026-01-01T00:00:00Z servicio=portal-demo estado=OK ms=1"
b = base.replace("portal-demo","backup-demo")
r = resumen("\n".join([base,b,base.replace("OK","ERROR"),base.replace("01-01","02-30")]))
assert r == {"observados":{"backup-demo":1,"portal-demo":2},
             "errores":{"portal-demo":1},"rechazos":[4]}
assert resumen(base + " sufijo")["rechazos"] == [1]
```

Tres eventos válidos, uno ERROR entre válidos, un registro inválido entre cuatro entradas. No es disponibilidad del servicio.

**9.**

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from integridad import manifiesto, comparar
with TemporaryDirectory() as t:
    d=Path(t)
    (d/"reporte.txt").write_bytes(b"a")
    (d/"inventario.txt").write_bytes(b"b")
    m=manifiesto(d)
    (d/"reporte.txt").write_bytes(b"c")
    (d/"inventario.txt").unlink()
    assert comparar(d,m) == {"reporte.txt":"distinto","inventario.txt":"ausente"}
    (d/"reporte.txt").write_bytes(b"x"*4097)
    assert comparar(d,m)["reporte.txt"] == "no_verificable"
```

Clave de seguridad: solo nombres permitidos en alcance de directorio privado; no inventariar otras rutas, no sigue enlaces simbólicos deliberados y no garantiza protección contra carreras externas.

**10.** Muestra limpia con umbral 4 → 0; limpia umbral 3 → 1; mixta umbral 3 → 3 (alerta True pero rechazo domina); argumento desconocido → 2. stdout es JSON en resultados interpretables, errores se diagnostican aparte; $? captura estado en Bash. Suite unittest 34 pruebas aprobadas en Linux. El cambio controlado a search causa fallo en test_sufijo; restaura fullmatch para corregir. PowerShell no se ejecutó; no presentar datos esperados como observados.

## Parte III

11. Diseño posible:
| Paso | Decisión |
|---|---|
| Alcance | solo activos.csv y eventos-mixto.log sintéticos |
| Contrato | validar esquema, IDs, booleans, fecha, latencia y tamaño |
| Agregación | por tipo de activo y servicio, no cruzar sin relación definida |
| Calidad | contar entradas inválidas aparte y bloquear afirmación de éxito si existen |
| Alertas | umbral definido y justificado; revisión humana del backup, no acciones irreversibles |
| Evidencia | versión de Python, commit Git de código, comandos, salida saneada, código de retorno |
| Pruebas | muestra limpia, ID duplicado, fecha imposible, límite del umbral |
| Límite | evento OK no verifica restauración; evaluar prueba de restauración aislada posteriormente |

12. Árbol contiene trabajo editable. git add selecciona cambios para índice. git diff y git diff --cached revisan cambios según comparación. git commit registra snapshot preparado y rama apunta a commit. Prueba antes/después. .gitignore ignora archivos no rastreados según patrón, no elimina contenido anterior; metadatos e identificador no autentican persona. Laboratorio Git verificado con prueba base 0, cambio contradiciendo contrato 1, contrato revisado explícitamente 0, dos commits sin remoto y estado limpio.

## Rúbrica

| Parte | Criterio | Puntos |
|---|---|---:|
| I (1–6) | 3 exactitud y 2 razonamiento/límite por respuesta | 30 |
| II (7–10) | por ejercicio 4 implementación, 3 pruebas y evidencia, 3 interpretación | 40 |
| III (11) | 8 flujo/contrato, 6 pruebas, 4 evidencia, 2 límites/acción | 20 |
| III (12) | 4 Git correcto, 3 pruebas/diff, 3 limitaciones | 10 |
| Total | | 100 |
