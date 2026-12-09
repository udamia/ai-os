"""Copia as Skills de .claude/skills (Claude Code) para .agents/skills (Codex), para que fiquem iguais.

Uso: python herramientas/sincronizar_skills.py            (no Mac: python3)
     python herramientas/sincronizar_skills.py --ver      mostra o que copiaria, sem copiar

A origem é sempre .claude/skills. O que estiver só em .agents/skills é avisado e não se apaga:
mova para archivo/ se não usar mais. Só usa o que vem com o Python.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # O Windows imprime em cp1252: forçamos UTF-8.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print(".claude/skills não existe: não há nada para copiar.")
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
    verbo = "Copiaria" if ver else "Copiei"
    print(f"{verbo} {len(copiadas)} Skills para .agents/skills · {iguales} já estavam iguais.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nSó em .agents/skills (não mexo; se não forem mais usadas, mova para archivo/):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
