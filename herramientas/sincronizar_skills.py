"""Αντιγράφει τις Skills από το .claude/skills (Claude Code) στο .agents/skills (Codex), ώστε να είναι ίδιες.

Χρήση: python herramientas/sincronizar_skills.py            (σε Mac: python3)
       python herramientas/sincronizar_skills.py --ver      δείχνει τι θα αντέγραφε, χωρίς να αντιγράψει

Η πηγή είναι πάντα το .claude/skills. Ό,τι υπάρχει μόνο στο .agents/skills αναφέρεται και δεν σβήνεται:
μετακινήστε το στο archivo/ αν δεν το χρησιμοποιείτε πια. Χρησιμοποιεί μόνο ό,τι έρχεται με την Python.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Τα Windows τυπώνουν σε cp1252: επιβάλλουμε UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print("Το .claude/skills δεν υπάρχει: δεν έχω τι να αντιγράψω.")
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
    verbo = "Θα αντέγραφα" if ver else "Αντέγραψα"
    print(f"{verbo} {len(copiadas)} Skills στο .agents/skills · {iguales} ήταν ήδη ίδιες.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nΜόνο στο .agents/skills (δεν τις αγγίζω· αν δεν χρησιμοποιούνται πια, μετακινήστε τες στο archivo/):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
