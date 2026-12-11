"""Проверява дали мозъкът ви е правилно подреден и дали няма ключове или лични данни на неправилно място, преди да го качите.

Употреба: python herramientas/revisar_repo.py              (на Mac: python3)
     python herramientas/revisar_repo.py --estricto   отбелязва и имейли и телефони в contexto/ (за да публикувате или споделите папката)
Само чете: нищо не променя. Накрая казва ВСИЧКО Е НАРЕД или списък с това, което трябва да се погледне.

Проверява:
- Дали ги има AGENTS.md, CLAUDE.md (с @AGENTS.md), README.md и .gitignore (с .env и clientes-privado/).
- Всеки Skill: папка със SKILL.md, заглавна част с name и description, и name същото като папката.
- Дали Skills в .claude/skills (Claude Code) и .agents/skills (Codex) са едни и същи.
- Всеки подагент в .claude/agents: заглавна част с name и description.
- Дали .claude/settings.json е валиден JSON.
- Дали никой файл няма нещо, което прилича на ключ или токен (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, частни ключове).
- Дали няма имейли или телефони извън contexto/ (вашите собствени данни за контакт са там; тези на клиенти, в clientes-privado/, която не се проверява, защото не се качва).
- Дали в AGENTS.md не са останали непопълнени [скоби] (само предупреждава).
- Дали няма .env извън .gitignore.
"""
import json
import re
import sys
from pathlib import Path

try:  # Windows пише в cp1252: налагаме UTF-8, за да не засича с кавички или емоджи.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "ключ на Anthropic"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "ключ на OpenAI"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "ключ на Google"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "токен на Telegram"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "токен на GitHub"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "токен на Meta"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "ключ на Stripe"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "токен на Mercado Pago"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "токен на Slack"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "частен ключ"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|parola|парола|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "нещо, което прилича на зададен ключ"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Примери от шаблоните, които не са истински данни.
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567"}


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
            avisos.append(f"Липсва {nombre}")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("CLAUDE.md не внася @AGENTS.md: Claude Code няма да прочете ръководството ви")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f".gitignore няма „{debe}“")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"Липсва папката {carpeta}")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: липсва SKILL.md")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: липсва заглавната част между двата реда с тирета")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: name „{cab.get('name')}“ не е същото като папката „{d.name}“")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: липсва description (тя казва кога да се ползва)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: description е над 1024 знака; Claude Code я отрязва")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"Skill „{nombre}“ е само в едната от двете папки: изпълнете python herramientas/sincronizar_skills.py")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"Skill „{nombre}“ е различен в .claude/skills и в .agents/skills: изпълнете python herramientas/sincronizar_skills.py")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: подагентът има нужда от name и description в заглавната част")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: name „{cab['name']}“ не е същото като името на файла")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.json не е валиден JSON: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"AGENTS.md има непопълнени [скоби]: {len(pendientes)} (нормално е преди /empezar)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"Има {rel(p)} и .gitignore не го изключва: ще се качи в GitHub")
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
                avisos.append(f"{rel(p)}: изглежда съдържа {que}. Махнете го и го запазете в .env")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com"))}
        if correos:
            avisos.append(f"{rel(p)}: има написан имейл ({', '.join(sorted(correos)[:3])}). Вашите са в contexto/; тези на клиенти, в clientes-privado/")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Дати и дълги примерни числа не са телефони: изискват се 9 цифри и да не прилича на ISO дата.
        # Дати, номера на фактури (0001-00001234) и диапазони не са телефони.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: има нещо, което прилича на телефон ({', '.join(sorted(telefonos)[:3])}). Ако е на клиент, мястото му е в clientes-privado/")

    print(f"Проверени файлове: {total} · Skills: {len(a)} (Claude Code) и {len(b)} (Codex) · Подагенти: {len(agentes)}")
    if avisos:
        print(f"\nЗа поглеждане ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nПредупреждения, които не спират ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nВСИЧКО Е НАРЕД: няма ключове или лични данни на неправилно място и всичко е подредено правилно.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
