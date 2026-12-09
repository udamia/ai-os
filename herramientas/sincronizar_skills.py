""".claude/skills（Claude Code）のSkillを.agents/skills（Codex）にコピーし、両方を同じにします。

使い方: python herramientas/sincronizar_skills.py            （Macでは python3）
        python herramientas/sincronizar_skills.py --ver      コピーせずに、何をコピーするかだけ表示します

コピー元はいつも.claude/skillsです。.agents/skillsにしかないものは知らせるだけで、削除しません。
もう使わないなら、archivo/に移してください。Pythonに最初から入っているものだけを使います。
"""
import filecmp
import shutil
import sys
from pathlib import Path

try:  # Windowsは文字コードの違うコンソールに表示します。UTF-8にそろえます。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / ".claude" / "skills"
DESTINO = RAIZ / ".agents" / "skills"


def main(args):
    ver = "--ver" in args
    if not ORIGEN.exists():
        print(".claude/skillsがありません。コピーするものはありません。")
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
    verbo = "コピーする予定" if ver else "コピーしました"
    print(f".agents/skillsへ{verbo}: {len(copiadas)}個のSkill · {iguales}個はすでに同じでした。")
    for n in copiadas:
        print(" -", n)
    if solo_destino:
        print("\n.agents/skillsにしかないもの（さわりません。もう使わないなら、archivo/に移してください）:")
        for n in solo_destino:
            print(" -", n)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
