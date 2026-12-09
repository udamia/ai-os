"""Copia le Skill da .claude/skills (Claude Code) a .agents/skills (Codex), perché siano uguali.

Uso: python herramientas/sincronizar_skills.py            (su Mac: python3)
     python herramientas/sincronizar_skills.py --ver      mostra cosa copierebbe, senza copiare

L'origine è sempre .claude/skills. Quello che c'è solo in .agents/skills viene segnalato e non si cancella:
spostalo in archivo/ se non lo usi più. Usa solo quello che viene con Python.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windows stampa in cp1252: forziamo UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print(".claude/skills non esiste: niente da copiare.")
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
    verbo = "Copierei" if ver else "Ho copiato"
    print(f"{verbo} {len(copiadas)} Skill in .agents/skills · {iguales} erano già uguali.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nSolo in .agents/skills (non le tocco; se non si usano più, spostale in archivo/):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
