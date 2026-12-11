"""Копира Skills от .claude/skills (Claude Code) в .agents/skills (Codex), за да са еднакви.

Употреба: python herramientas/sincronizar_skills.py            (на Mac: python3)
     python herramientas/sincronizar_skills.py --ver      показва какво би копирал, без да копира

Източникът винаги е .claude/skills. Това, което е само в .agents/skills, се съобщава и не се трие:
преместете го в archivo/, ако вече не го ползвате. Ползва само това, което идва с Python.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windows пише в cp1252: налагаме UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print("Няма .claude/skills: няма какво да се копира.")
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
    verbo = "Бих копирал" if ver else "Копирах"
    print(f"{verbo} в .agents/skills Skills: {len(copiadas)} · {iguales} вече бяха еднакви.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nСамо в .agents/skills са (не ги пипам; ако вече не трябват, преместете ги в archivo/):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
