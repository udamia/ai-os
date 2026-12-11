"""Kopiert die Skills von .claude/skills (Claude Code) nach .agents/skills (Codex), damit sie gleich sind.

Aufruf: python werkzeuge/skills_abgleichen.py            (auf dem Mac: python3)
        python werkzeuge/skills_abgleichen.py --zeigen      zeigt, was es kopieren würde, ohne zu kopieren

Die Quelle ist immer .claude/skills. Was nur in .agents/skills liegt, wird gemeldet und nicht gelöscht:
Verschieben Sie es nach archiv/, wenn Sie es nicht mehr nutzen. Es nutzt nur, was bei Python dabei ist.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windows gibt in cp1252 aus: Wir erzwingen UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    zeigen = "--zeigen" in args
    if not ORIGEN.exists():
        print(".claude/skills gibt es nicht: nichts zu kopieren.")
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
        if not zeigen:
            if destino.exists():
                shutil.rmtree(destino)
            shutil.copytree(carpeta, destino, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    solo_destino = sorted(d.name for d in DESTINO.iterdir() if d.is_dir() and not (ORIGEN / d.name).exists())
    verbo = "Würde kopieren:" if zeigen else "Kopiert:"
    print(f"{verbo} {len(copiadas)} Skills nach .agents/skills · {iguales} waren schon gleich.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nNur in .agents/skills (die fasse ich nicht an; wenn sie nicht mehr genutzt werden, nach archiv/ verschieben):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
