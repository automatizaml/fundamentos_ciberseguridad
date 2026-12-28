"""Revisión estructural de índices de los 32 módulos. No ejecuta los laboratorios."""
import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def links(body):
    return list(dict.fromkeys(re.findall(r"\]\(([^)]+)\)", body)))


def review(root, indexes_only=False):
    paths = sorted(x for x in links((root / "README.md").read_text(encoding="utf-8"))
                   if re.fullmatch(r"modulos/\d\d-[\w-]+/README.md", x))
    numbers = [int(x.split("/")[1][:2]) for x in paths]
    if numbers != list(range(1, 33)):
        raise ValueError("El índice general debe enlazar una vez cada módulo del 01 al 32")
    result = []
    for i, filename in enumerate(paths, start=1):
        path = root / filename
        body = path.read_text(encoding="utf-8")
        targets = links(body)
        title = body.splitlines()[0]
        if not title.startswith(f"# Módulo {i:02d} "):
            raise ValueError(f"Título en {filename}")
        for neighbor in (i - 1, i + 1):
            if 1 <= neighbor <= 32:
                link = "../" + paths[neighbor-1].split("/", 1)[1]
                if link not in targets:
                    raise ValueError(f"Falta enlace {i} a {neighbor}")
        chapters = [t for t in targets if re.fullmatch(r"\d\d[^/]+\.md", t)]
        labs = [t for t in targets if t.startswith("laboratorios/") and t.endswith(".md")]
        if not labs or not chapters or [int(c[:2]) for c in chapters] != list(range(1, len(chapters)+1)):
            raise ValueError(f"Secuencia o laboratorios en {filename}")
        core = ["evaluacion.md", "registro-pruebas.md"]
        if "soluciones.md" in targets:
            core.append("soluciones.md")
        elif "evaluación y soluciones" not in body.lower():
            raise ValueError(f"Falta referencia de soluciones en {filename}")
        for item in core:
            if item not in targets:
                raise ValueError(f"Falta enlace a {item} en {filename}")
        if not indexes_only:
            for item in core + labs + chapters:
                file = (path.parent / item).resolve()
                if not file.is_relative_to(path.parent.resolve()) or not file.is_file() or not file.stat().st_size:
                    raise ValueError(f"No se encontró un archivo local con contenido en {file}")
            if len(core) == 2 and "soluciones" not in (path.parent / core[0]).read_text(encoding="utf-8").lower():
                raise ValueError(f"Revisar soluciones integradas en {filename}")
        result.append((filename, title[2:], len(chapters), len(labs), len(core)))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solo-indices", action="store_true")
    args = parser.parse_args()
    try:
        rows = review(ROOT, args.solo_indices)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    for _, title, chapters, labs, _ in rows:
        print(f"{title} · {chapters} capítulos · {labs} prácticas enlazadas")
    print("Índices" if args.solo_indices else "Índices y archivos principales",
          len(rows), "módulos,", sum(r[2] for r in rows), "capítulos,",
          sum(r[3] for r in rows), "prácticas,", sum(r[4] for r in rows), "recursos de evaluación y pruebas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
