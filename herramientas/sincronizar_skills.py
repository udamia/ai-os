"""Zkopíruje Skilly z .claude/skills (Claude Code) do .agents/skills (Codex), aby byly stejné.

Použití: python herramientas/sincronizar_skills.py            (na Macu: python3)
         python herramientas/sincronizar_skills.py --ver      ukáže, co by zkopíroval, aniž by kopíroval

Zdrojem je vždy .claude/skills. Co je jen v .agents/skills, se oznámí a nemaže:
když to už nepoužíváte, přesuňte to do archivo/. Používá jen to, co je součástí Pythonu.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windows tiskne v cp1250/cp1252: vynutíme UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print(".claude/skills neexistuje: není co kopírovat.")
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
    verbo = "Zkopíroval bych" if ver else "Zkopíroval jsem"
    print(f"{verbo} do .agents/skills Skillů: {len(copiadas)} · {iguales} už bylo stejných.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nJen v .agents/skills (nesahám na ně; pokud se už nepoužívají, přesuňte je do archivo/):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
