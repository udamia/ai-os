"""Copia las Skills de .claude/skills (Claude Code) a .agents/skills (Codex), para que sean iguales.

Uso: python herramientas/sincronizar_skills.py            (en Mac: python3)
     python herramientas/sincronizar_skills.py --ver      muestra qué copiaría, sin copiar

La fuente es siempre .claude/skills. Lo que esté solo en .agents/skills se avisa y no se borra:
movelo a archivo/ si ya no lo usás. Solo usa lo que trae Python.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windows imprime en cp1252: forzamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print("No existe .claude/skills: nada que copiar.")
        return 1
    DESTINO.mkdir(parents=True, exist_ok=True)
    copiadas, iguales = [], 0
    for carpeta in sorted(d for d in ORIGEN.iterdir() if d.is_dir()):
        destino = DESTINO / carpeta.name
        if destino.exists():
            comp = filecmp.dircmp(carpeta, destino)
            if not (comp.left_only or comp.right_only or comp.diff_files or comp.funny_files):
                iguales += 1
                continue
        copiadas.append(carpeta.name)
        if not ver:
            if destino.exists():
                shutil.rmtree(destino)
            shutil.copytree(carpeta, destino, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    solo_destino = sorted(d.name for d in DESTINO.iterdir() if d.is_dir() and not (ORIGEN / d.name).exists())
    verbo = "Copiaría" if ver else "Copié"
    print(f"{verbo} {len(copiadas)} Skills a .agents/skills · {iguales} ya estaban iguales.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nEstán solo en .agents/skills (no las toco; si no van más, movelas a archivo/):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
