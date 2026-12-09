"""Skill'leri .claude/skills (Claude Code) klasöründen .agents/skills (Codex) klasörüne kopyalar, böylece aynı kalırlar.

Kullanım: python herramientas/sincronizar_skills.py            (Mac'te: python3)
          python herramientas/sincronizar_skills.py --ver      kopyalamadan neyi kopyalayacağını gösterir

Kaynak her zaman .claude/skills klasörüdür. Yalnızca .agents/skills içinde olan her şey bildirilir ve silinmez:
artık kullanmıyorsanız archivo/ içine taşıyın. Yalnızca Python ile gelenleri kullanır.
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windows cp1252 ile yazdırır: UTF-8'e zorluyoruz.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print(".claude/skills yok: kopyalanacak bir şey yok.")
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
    verbo = "kopyalanacak" if ver else "kopyalandı"
    print(f".agents/skills içine {len(copiadas)} Skill {verbo} · {iguales} tanesi zaten aynıydı.")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\nYalnızca .agents/skills içinde olanlar (onlara dokunmuyorum; artık kullanılmıyorlarsa archivo/ içine taşıyın):")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
