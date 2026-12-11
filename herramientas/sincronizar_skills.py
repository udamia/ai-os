"""Átmásolja a Skilleket a .claude/skills mappából (Claude Code) a .agents/skills mappába (Codex), hogy ugyanazok legyenek.

Használat: python herramientas/sincronizar_skills.py            (Macen: python3)
           python herramientas/sincronizar_skills.py --ver      megmutatja, mit másolna, de nem másol

A forrás mindig a .claude/skills. Ami csak a .agents/skills mappában van, arról szól, de nem törli:
ha már nem használod, tedd át az archivo/ mappába. Csak a Pythonba beépített eszközöket használja.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windowson a kiírás cp1250/cp1252 kódolású: UTF-8-at kényszerítünk.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print("A .claude/skills mappa nem létezik: nincs mit másolni.")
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
    verbo = "Ennyi Skillt másolnék" if ver else "Ennyi Skillt másoltam"
    print(f"{verbo} a .agents/skills mappába: {len(copiadas)} · {iguales} már ugyanaz volt.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nCsak a .agents/skills mappában van (nem nyúlok hozzájuk; ha már nem kellenek, tedd át őket az archivo/ mappába):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
