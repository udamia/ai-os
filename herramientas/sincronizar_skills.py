"""Copie les Skills de .claude/skills (Claude Code) vers .agents/skills (Codex), pour qu'elles soient identiques.

Utilisation : python herramientas/sincronizar_skills.py            (sur Mac : python3)
              python herramientas/sincronizar_skills.py --ver      montre ce qu'il copierait, sans rien copier

La source est toujours .claude/skills. Ce qui n'existe que dans .agents/skills est signalé et n'est pas supprimé :
déplacez-le dans archivo/ si vous ne l'utilisez plus. Il n'utilise que ce qui est fourni avec Python.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windows affiche en cp1252 : on force l'UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print(".claude/skills n'existe pas : rien à copier.")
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
    verbo = "Je copierais" if ver else "J'ai copié"
    print(f"{verbo} {len(copiadas)} Skills vers .agents/skills · {iguales} étaient déjà identiques.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nSeulement dans .agents/skills (je n'y touche pas ; si elles ne servent plus, déplacez-les dans archivo/) :")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
