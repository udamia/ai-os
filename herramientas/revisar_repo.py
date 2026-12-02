"""Checks that your brain is set up correctly and that there are no keys or personal data out of place before uploading it.

Usage: python herramientas/revisar_repo.py              (on Mac: python3)
       python herramientas/revisar_repo.py --estricto   also flags emails and phone numbers in contexto/ (to publish or share the folder)
It only reads: it changes nothing. At the end it says ALL GOOD or the list of things to look at.

It checks:
- That AGENTS.md, CLAUDE.md (with @AGENTS.md), README.md and .gitignore (with .env and clientes-privado/) are there.
- Each Skill: a folder with SKILL.md, a header with name and description, and name equal to the folder.
- That the Skills in .claude/skills (Claude Code) and .agents/skills (Codex) are the same.
- Each subagent in .claude/agents: a header with name and description.
- That .claude/settings.json is valid JSON.
- That no file has anything shaped like a key or token (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, private keys).
- That there are no emails or phone numbers outside contexto/ (your own contact details go there; clients' go in clientes-privado/, which is not checked because it is not uploaded).
- That there are no unfilled [brackets] left in AGENTS.md (it only warns).
- That there is no .env outside the .gitignore.
"""
import json
import re
import sys
from pathlib import Path

try:  # Windows prints in cp1252: we force UTF-8 so it doesn't get stuck on a «» or an emoji.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "Anthropic key"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "OpenAI key"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "Google key"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "Telegram token"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "GitHub token"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "Meta token"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "Stripe key"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "Mercado Pago token"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "Slack token"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "something shaped like an assigned key"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Examples from the templates that are not real data.
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567"}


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
            avisos.append(f"{nombre} is missing")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("CLAUDE.md does not import @AGENTS.md: Claude Code will not read your manual")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f".gitignore does not have «{debe}»")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"The folder {carpeta} is missing")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: SKILL.md is missing")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: the header between the two dashed lines is missing")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: name «{cab.get('name')}» is not the same as the folder «{d.name}»")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: description is missing (it is what tells it when to use the Skill)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: the description is over 1024 characters; Claude Code cuts it off")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"The Skill «{nombre}» is only in one of the two folders: run python herramientas/sincronizar_skills.py")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"The Skill «{nombre}» is different in .claude/skills and in .agents/skills: run python herramientas/sincronizar_skills.py")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: the subagent needs name and description in the header")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: name «{cab['name']}» is not the same as the file name")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.json is not valid JSON: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"AGENTS.md has {len(pendientes)} unfilled [brackets] (normal before /empezar)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"There is a {rel(p)} and .gitignore does not keep it out: it would be uploaded to GitHub")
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
                avisos.append(f"{rel(p)}: it seems to have a {que}. Remove it and save it in .env")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com"))}
        if correos:
            avisos.append(f"{rel(p)}: there is an email written ({', '.join(sorted(correos)[:3])}). Yours go in contexto/; clients', in clientes-privado/")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Dates and long example numbers are not phone numbers: 9 digits are required and it must not look like an ISO date.
        # Dates, invoice numbers (0001-00001234) and ranges are not phone numbers.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: there is something shaped like a phone number ({', '.join(sorted(telefonos)[:3])}). If it belongs to a client, it goes in clientes-privado/")

    print(f"I checked {total} files · Skills: {len(a)} (Claude Code) and {len(b)} (Codex) · Subagents: {len(agentes)}")
    if avisos:
        print(f"\nTo look at ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nWarnings that don't stop you ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nALL GOOD: no keys or personal data out of place, and everything is set up correctly.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
