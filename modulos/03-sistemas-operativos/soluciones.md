# Soluciones razonadas y rúbrica

[Índice](README.md) · [Evaluación](evaluacion.md)

Los ejemplos siguientes no sustituyen tu prueba; los fragmentos de solución sirven de guía y no tuvieron suite separada.

## I. Conceptos

1. Python invoca biblioteca/interfaz del sistema → kernel resuelve objeto y verifica contexto de seguridad → devuelve referencia y datos o error. El kernel puede autorizar el UID/token del portal aunque un usuario de negocio no esté autorizado para ese informe. Hace falta control de aplicación.
2. Proceso: instancia que contiene recursos/contexto; hilo: flujo de ejecución con contexto propio dentro de proceso. PID identifica un proceso en tiempo/ámbito, PPID relación padre reportada. PID se reutiliza y puede variar por namespace. Salida significa resultado de ejecución según contrato, no integridad lógica ni identidad permanente.
3. 640: propietario rw-, grupo r--, otros ---. Una ACL agrega entradas y posibles restricciones mediante máscara; recorrer ruta requiere controles sobre directorios padres. Un directorio de modo 700 puede impedir lectura por otro UID aunque los bits del archivo permitan lectura al grupo.
4. 0666 & ~0027 = 0640; 0777 & ~0027 = 0750. Umask afecta creación según contexto (una ACL predeterminada puede cambiar el cálculo); no modifica existentes.
5. SID identifica entidad; token contiene contexto de identidad/derechos y atributos; DACL expresa acceso discrecional; SACL participa en auditoría y otras políticas. Lista vacía no concede mediante ACE; nula no restringe discrecionalmente. UAC media elevación según política y no constituye una ACL del archivo.
6. Cuenta local se administra en equipo; dominio AD DS centraliza directorio y autenticación/configuración; grupo se usa para asignar acceso; OU organiza/delega/permite ámbito de GPO. Un ticket acredita identidad para el servicio según protocolo, que aún debe autorizar acción. Verificar política resultante, no solo configuración declarada.

## II. Programación

En Python iniciado desde el módulo: `import sys; sys.path.insert(0, "codigo")`.

**7.** Ejemplo:
```python
from procesos import hijo, limite
for esperado in (0, 7):
    d = hijo(esperado)
    assert d["salida"] == esperado
    assert d["padre"] == d["ppid_hijo"]
    assert d["padre"] != d["hijo"]
assert limite()
try:
    hijo(8)
except ValueError:
    print("rechazo esperado")
else:
    raise AssertionError
```
Solo crea los hijos de prueba y demuestra contrato; no verifica que servicios reales terminen en tiempo ni que recursos de la aplicación se restauren.

**8.**
```python
from permisos_posix import permite
for modo in (0o600, 0o640, 0o750):
    for uid, grupos in ((1000, {2000}), (1001, {2000}), (1002, {3000})):
        acceso = "".join(p if permite(modo, 1000, 2000, uid, grupos, p)
                         else "-" for p in "rwx")
        print(oct(modo), uid, acceso)
assert not permite(0o040, 1000, 2000, 1000, {2000}, "r")
assert permite(0o040, 1000, 2000, 1001, {2000}, "r")
```
La clase propietaria no acumula el permiso de grupo. Modo 750 u=rwx, g=r-x, o=---. Observar metadatos con programa no implica suplantar identidades.

**9.**
```python
from dacl_modelo import ACE, autoriza
dacl = [
    ACE("Ana", "denegar", frozenset({"escribir"})),
    ACE("Lectores", "permitir", frozenset({"leer", "escribir"}))
]
ana = {"Ana", "Lectores"}
assert autoriza(ana, {"leer"}, dacl)
assert not autoriza(ana, {"escribir"}, dacl)
assert not autoriza(ana, {"leer", "escribir"}, dacl)
assert not autoriza({"Externo"}, {"leer"}, dacl)
```
El algoritmo evalúa derechos pendientes en orden; en un sistema real intervienen tipos de ACE, privilegios y políticas adicionales.

**10.**
```python
import json
from eventos import resumir
base = {"utc":"2026-01-01T12:00:00Z","servicio":"backup-demo",
        "evento":"verificacion","estado":"ok"}
lineas = [json.dumps(base), json.dumps({**base,"estado":"error"}),
          json.dumps(base), "sin-json", json.dumps({**base,"utc":"ayer"})]
r = resumir(lineas)
assert r == {"totales":{"backup-demo":3},"errores":{"backup-demo":1},
             "lineas_rechazadas":[4,5]}
```
Error observado: 1/3 eventos válidos; rechazo 2/5 entradas. No indica tiempo de caída, transacciones ni cobertura; faltan datos independientes.

## III. Caso

**11. Ejemplo Linux de observación**, adaptar al alcance:
| Paso | Comando/acción | Evidencia y límite |
|---|---|---|
| Contexto | uname -srm, date -u | versión kernel y hora, no prueba actualización ni identidad real de host |
| Recursos | free -h, vmstat 1 3 | presión/muestras, no prueba causa única |
| Servicio | systemctl show de la unidad conocida con ActiveState/SubState/MainPID | estado reportado; no salud |
| Logs | journalctl -u unidad-conocida -n 10 --no-pager (reemplazar nombre solo en entorno autorizado) | errores visibles; cobertura puede ser incompleta |
| FS | df -h e inodos sobre ruta conocida de laboratorio | margen de capacidad; no demuestra integridad del archivo |
| Respaldo | prueba aislada de restauración y comparación con versión esperada | resultado de negocio; no prueba recuperación en todos los escenarios |

No reiniciar, borrar ni cambiar permisos al observar. Si hay evidencia de fallo, prioriza revisión con responsable y ensayo de remediación en entorno controlado.

**12.** Archivo estándar de 19 bytes y huella c497df0609817ecb73f17a242e5f39b47940b6507df527de6ce5b1d04f0cfc2e. Resultado observado en Bash, esperado en PowerShell. Linux 600 señala bits clásicos de propietario; cantidad de ACE Windows no permite saber qué SID tiene qué derechos ni su orden. Explica diferencias de LF/BOM y registra versión.

## Rúbrica
| Parte | Criterio | Puntos |
|---|---|---:|
| I: 1–6 | 3 puntos exactitud, 2 justificación/límite por respuesta | 30 |
| II: 7–10 | 4 implementación, 3 pruebas, 3 interpretación por ejercicio | 40 |
| III: 11 | 2 por seis pasos pertinentes, 4 evidencia, 4 límites y acción segura | 20 |
| III: 12 | 4 evidencia/limitación, 3 comparación bytes/hash, 3 interpretación de accesos | 10 |
| Total | | 100 |
