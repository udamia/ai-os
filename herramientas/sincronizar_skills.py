"""Copies the Skills from .claude/skills (Claude Code) to .agents/skills (Codex), so they are the same.

Usage: python herramientas/sincronizar_skills.py            (on Mac: python3)
       python herramientas/sincronizar_skills.py --ver      shows what it would copy, without copying

The source is always .claude/skills. Anything that is only in .agents/skills is reported and not deleted:
move it to archivo/ if you no longer use it. It only uses what comes with Python.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windows prints in cp1252: we force UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print(".claude/skills does not exist: nothing to copy.")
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
    verbo = "I would copy" if ver else "I copied"
    print(f"{verbo} {len(copiadas)} Skills to .agents/skills · {iguales} were already the same.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nOnly in .agents/skills (I don't touch them; if they are no longer used, move them to archivo/):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
