# Laboratorio U — PostgreSQL y RAG: aislamiento de documentos, fragmentos, vectores y agentes

[Índice](../README.md) · [Teoría](../21-rag.md) · [Código](../codigo/rag.py)

**Alcance:** Python 3.12.16, SQLite 3.55.0 y datos sintéticos; sin DSN/red, paquetes de terceros o bases reales. Los programas abren sólo memoria o (concurrencia) directorio temporal propio con dos conexiones, y cierran los recursos. Los modelos puros no abren DB.

## 1. Observar la demostración

```bash
python3 -B codigo/rag.py
```

Salida observada:
```text
{'A': [(1, 1, 1), (2, 1, 1)], 'B': [(1, 1, 2)]}
```

Ranking léxico propio, sin embeddings/LLM/pgvector.

## 2. Oráculo adicional verificado

```bash
PYTHONPATH=codigo python3 -B -c 'import rag as m; from modelo import preparar; from identidad import resolver; c=preparar(); assert m.recuperar(c,resolver('"'"'ana'"'"','"'"'A'"'"'),'"'"'seguridad presupuesto'"'"',3)==[(1,1,1),(2,1,1)]; assert m.recuperar(c,resolver('"'"'ana'"'"','"'"'A'"'"'),'"'"'exclusivo'"'"',3)==[]; c.close(); print('"'"'ámbito antes de ranking'"'"')'
```

Salida: `ámbito antes de ranking`. El proceso exige todas las aserciones; si falla, detener y revisar el contrato.

## 3. Regresión positiva y negativa

```bash
python3 -B -m unittest discover -s tests -k RAG -q
```

Resultado observado: 5 métodos coincidentes, OK. Leer los casos en [test_datos.py](../tests/test_datos.py); verificar que el filtro no ejecuta cero.

## 4. Experimentar y explicar

Compara B y A; prueba k=1 y explica por qué el score B no participa en A.

## 5. Evidencia y recuperación

Registrar versión, comando, estado, resultado exacto y limitación. Si una prueba falla, no cambiar el oráculo para aparentar verde: identificar causa y repetir. Cada ejecución parte de fixture nuevo; cerrar proceso y no trasladar la práctica a una base existente.
