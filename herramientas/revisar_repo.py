"""Zkontroluje, že je váš mozek dobře nastavený a že v něm před nahráním nejsou klíče ani osobní údaje na špatném místě.

Použití: python herramientas/revisar_repo.py              (na Macu: python3)
         python herramientas/revisar_repo.py --estricto   upozorní i na e-maily a telefony v contexto/ (když chcete složku zveřejnit nebo sdílet)
Jen čte: nic nemění. Na konci napíše VŠE V POŘÁDKU, nebo seznam toho, na co se podívat.

Kontroluje:
- Že existují AGENTS.md, CLAUDE.md (s @AGENTS.md), README.md a .gitignore (s .env a clientes-privado/).
- Každý Skill: složka se SKILL.md, hlavička s name a description a name stejné jako složka.
- Že Skilly v .claude/skills (Claude Code) a v .agents/skills (Codex) jsou stejné.
- Každý subagent v .claude/agents: hlavička s name a description.
- Že .claude/settings.json je platný JSON.
- Že žádný soubor neobsahuje nic, co vypadá jako klíč nebo token (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, soukromé klíče).
- Že mimo contexto/ nejsou e-maily ani telefony (vaše kontaktní údaje patří tam; údaje zákazníků do clientes-privado/, která se nekontroluje, protože se nenahrává).
- Že v AGENTS.md nezůstaly nevyplněné [hranaté závorky] (jen upozorní).
- Že tam není .env, který by .gitignore nechal projít.
"""
import json
import re
import sys
from pathlib import Path

try:  # Windows tiskne v cp1250/cp1252: vynutíme UTF-8, aby se nezasekl na „“, háčku nebo emoji.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "klíč Anthropic"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "klíč OpenAI"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "klíč Google"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "token Telegramu"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "token GitHubu"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "token Meta"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "klíč Stripe"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "token Mercado Pago"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "token Slacku"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "soukromý klíč"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|heslo|klic|klíč|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "něco, co vypadá jako přiřazený klíč"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Příklady ze šablon, které nejsou skutečné údaje.
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567",
               "420601123456", "+420601123456", "+420 601 123 456"}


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
            avisos.append(f"Chybí {nombre}")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("CLAUDE.md neimportuje @AGENTS.md: Claude Code nebude číst vaši příručku")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f"V .gitignore chybí „{debe}“")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"Chybí složka {carpeta}")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: chybí SKILL.md")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: chybí hlavička mezi dvěma řádky s pomlčkami")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: name „{cab.get('name')}“ není stejné jako složka „{d.name}“")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: chybí description (právě ta říká, kdy Skill použít)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: description má přes 1024 znaků; Claude Code ji zkrátí")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"Skill „{nombre}“ je jen v jedné ze dvou složek: spusťte python herramientas/sincronizar_skills.py")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"Skill „{nombre}“ se liší v .claude/skills a v .agents/skills: spusťte python herramientas/sincronizar_skills.py")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: subagent potřebuje v hlavičce name a description")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: name „{cab['name']}“ není stejné jako název souboru")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.json není platný JSON: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"AGENTS.md má nevyplněné [hranaté závorky]: {len(pendientes)} (před /empezar je to normální)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"Je tu {rel(p)} a .gitignore ho nezastaví: nahrál by se na GitHub")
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
                avisos.append(f"{rel(p)}: zřejmě obsahuje {que}. Smažte ho a uložte do .env")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com", "priklad.cz"))}
        if correos:
            avisos.append(f"{rel(p)}: je tu napsaný e-mail ({', '.join(sorted(correos)[:3])}). Vaše patří do contexto/; zákazníků do clientes-privado/")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Data a dlouhá čísla z příkladů nejsou telefony: je potřeba 9 číslic a nesmí to vypadat jako datum ISO.
        # Data, čísla faktur (0001-00001234) a rozsahy nejsou telefony.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: je tu něco, co vypadá jako telefonní číslo ({', '.join(sorted(telefonos)[:3])}). Pokud patří zákazníkovi, patří do clientes-privado/")

    print(f"Zkontroloval jsem souborů: {total} · Skilly: {len(a)} (Claude Code) a {len(b)} (Codex) · Subagenti: {len(agentes)}")
    if avisos:
        print(f"\nNa co se podívat ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nUpozornění, která vás nezastaví ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nVŠE V POŘÁDKU: žádné klíče ani osobní údaje na špatném místě a všechno je správně nastavené.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
