"""アップロードする前に、セカンドブレインの設定が正しいか、キーや個人情報が場違いな場所にないかを確認します。

使い方: python herramientas/revisar_repo.py              （Macでは python3）
        python herramientas/revisar_repo.py --estricto   contexto/の中のメールアドレスと電話番号も知らせます（フォルダを公開・共有するとき用）
読むだけで、何も変更しません。最後に「すべてOK」か、確認すべきことの一覧を表示します。

確認すること:
- AGENTS.md、CLAUDE.md（@AGENTS.mdつき）、README.md、.gitignore（.envとclientes-privado/つき）があること。
- 各Skill: SKILL.mdの入ったフォルダがあり、見出しにnameとdescriptionがあり、nameがフォルダ名と同じであること。
- .claude/skills（Claude Code）と.agents/skills（Codex）のSkillが同じであること。
- .claude/agentsの各サブエージェント: 見出しにnameとdescriptionがあること。
- .claude/settings.jsonが正しいJSONであること。
- どのファイルにも、キーやトークンのようなもの（Anthropic、OpenAI、Google、Telegram、GitHub、Meta、Stripe、秘密鍵）がないこと。
- contexto/の外にメールアドレスや電話番号がないこと（自分の連絡先はcontexto/へ。お客様のものはclientes-privado/へ。ここはアップロードされないので確認しません）。
- AGENTS.mdに埋めていない[かっこ]が残っていないこと（知らせるだけです）。
- .gitignoreの対象外になっている.envがないこと。
"""
import json
import re
import sys
from pathlib import Path

try:  # Windowsは文字コードの違うコンソールに表示します。「」や絵文字で止まらないよう、UTF-8にそろえます。
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
# re.ASCII: 日本語の文字のすぐ隣にあるキー、メールアドレス、電話番号も見つけられるようにします。
A = re.ASCII
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}", A), "Anthropicのキー"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}", A), "OpenAIのキー"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}", A), "Googleのキー"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b", A), "Telegramのトークン"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}", A), "GitHubのトークン"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}", A), "Metaのトークン"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}", A), "Stripeのキー"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}", A), "Mercado Pagoのトークン"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}", A), "Slackのトークン"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----", A), "秘密鍵"),
    (re.compile(r"(?i)(?:\b(?:api[_-]?key|token|password|contraseña|secret)|APIキー|パスワード|トークン|シークレット)\s*[:=：]\s*['\"]?[A-Za-z0-9_\-]{16,}", A), "キーが書き込まれているように見えるもの"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", A)
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])", A)
CORREOS_OK = {"noreply@anthropic.com"}
# テンプレートの見本で、実際のデータではないもの。
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567",
               "819012345678", "+819012345678", "+81 90 1234 5678", "090-1234-5678"}


def encabezado(texto):
    m = re.match(r"^---\n(.*?)\n---\n", texto.replace("\r\n", "\n"), flags=re.S)
    if not m:
        return None
    campos = {}
    for linea in m.group(1).splitlines():
        if ":" in linea:
            k, v = linea.split(":", 1)
            campos[k.strip()] = v.strip()
    return campos


def archivos():
    for p in RAIZ.rglob("*"):
        if p.is_file() and not (set(p.relative_to(RAIZ).parts) & SALTEAR):
            yield p


def main(args):
    estricto = "--estricto" in args
    avisos, suaves = [], []
    rel = lambda p: p.relative_to(RAIZ).as_posix()

    for nombre in ("AGENTS.md", "CLAUDE.md", ".gitignore", "README.md"):
        if not (RAIZ / nombre).exists():
            avisos.append(f"{nombre}がありません")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("CLAUDE.mdが@AGENTS.mdを読み込んでいません。Claude Codeがあなたのマニュアルを読みません")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f".gitignoreに「{debe}」がありません")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"{carpeta}フォルダがありません")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: SKILL.mdがありません")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: 2本の破線ではさまれた見出しがありません")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: name「{cab.get('name')}」がフォルダ名「{d.name}」と違います")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: descriptionがありません（いつSkillを使うかを伝える部分です）")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: descriptionが1024文字を超えています。Claude Codeが途中で切ります")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"Skill「{nombre}」が片方のフォルダにしかありません。python herramientas/sincronizar_skills.pyを実行してください")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"Skill「{nombre}」が.claude/skillsと.agents/skillsで違います。python herramientas/sincronizar_skills.pyを実行してください")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: サブエージェントの見出しにnameとdescriptionが必要です")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: name「{cab['name']}」がファイル名と違います")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.jsonが正しいJSONではありません: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"AGENTS.mdに埋めていない[かっこ]が{len(pendientes)}個あります（/empezarの前なら普通です）")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"{rel(p)}があり、.gitignoreで除外されていません。GitHubにアップロードされてしまいます")
            continue
        if p.suffix.lower() not in EXTENSIONES:
            continue
        try:
            texto = p.read_text(encoding="utf-8-sig")
        except (UnicodeDecodeError, OSError):
            continue
        es_este = p.resolve() == Path(__file__).resolve()
        for patron, que in CLAVES:
            if not es_este and patron.search(texto):
                avisos.append(f"{rel(p)}: {que}が入っているようです。消して、.envに保存してください")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com", "example.jp"))}
        if correos:
            avisos.append(f"{rel(p)}: メールアドレスが書かれています（{', '.join(sorted(correos)[:3])}）。自分のものはcontexto/へ、お客様のものはclientes-privado/へ")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # 日付や長い見本の番号は電話番号ではありません。数字が9つ以上必要で、ISO形式の日付に見えるものは除きます。
        # 日付、請求書番号（0001-00001234）、範囲も電話番号ではありません。
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: 電話番号のようなものがあります（{', '.join(sorted(telefonos)[:3])}）。お客様のものなら、clientes-privado/へ")

    print(f"確認したファイル: {total}件 · Skill: {len(a)}個（Claude Code）と{len(b)}個（Codex） · サブエージェント: {len(agentes)}個")
    if avisos:
        print(f"\n確認が必要なこと（{len(avisos)}件）:")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\n止める必要はないお知らせ（{len(suaves)}件）:")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nすべてOK: キーや個人情報が場違いな場所になく、設定もすべて正しくできています。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
