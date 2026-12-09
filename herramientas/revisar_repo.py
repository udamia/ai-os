"""Controlla che il tuo cervello sia montato bene e che non ci siano chiavi o dati personali fuori posto, prima di caricarlo.

Uso: python herramientas/revisar_repo.py              (su Mac: python3)
     python herramientas/revisar_repo.py --estricto   segnala anche e-mail e telefoni dentro contexto/ (per pubblicare o condividere la cartella)
Legge e basta: non cambia niente. Alla fine dice TUTTO OK oppure ti dà l'elenco di cosa guardare.

Cosa controlla:
- Che ci siano AGENTS.md, CLAUDE.md (con @AGENTS.md), README.md e .gitignore (con .env e clientes-privado/).
- Ogni Skill: una cartella con SKILL.md, un'intestazione con name e description, e name uguale alla cartella.
- Che le Skill di .claude/skills (Claude Code) e di .agents/skills (Codex) siano le stesse.
- Ogni subagente di .claude/agents: un'intestazione con name e description.
- Che .claude/settings.json sia un JSON valido.
- Che nessun file abbia qualcosa che sembra una chiave o un token (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, chiavi private).
- Che non ci siano e-mail o telefoni fuori da contexto/ (i tuoi dati di contatto vanno lì; quelli dei clienti in clientes-privado/, che non si controlla perché non si carica).
- Che in AGENTS.md non restino [parentesi quadre] da compilare (avvisa soltanto).
- Che non ci sia un .env rimasto fuori dal .gitignore.
"""
import json
import re
import sys
from pathlib import Path

try:  # Windows stampa in cp1252: forziamo UTF-8 perché non si blocchi su un «» o su un'emoji.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "una chiave di Anthropic"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "una chiave di OpenAI"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "una chiave di Google"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "un token di Telegram"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "un token di GitHub"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "un token di Meta"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "una chiave di Stripe"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "un token di Mercado Pago"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "un token di Slack"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "una chiave privata"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|chiave|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "qualcosa che sembra una chiave assegnata"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Esempi dei modelli, che non sono dati veri.
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567",
               "393331234567", "+393331234567", "+39 333 123 4567"}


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
            avisos.append(f"Manca {nombre}")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("CLAUDE.md non importa @AGENTS.md: Claude Code non leggerà il tuo manuale")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f"Nel .gitignore manca «{debe}»")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"Manca la cartella {carpeta}")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: manca SKILL.md")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: manca l'intestazione tra due righe di trattini")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: name «{cab.get('name')}» non è uguale alla cartella «{d.name}»")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: manca description (è quella che dice quando usare la Skill)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: description supera i 1024 caratteri; Claude Code la taglia")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"La Skill «{nombre}» è solo in una delle due cartelle: esegui python herramientas/sincronizar_skills.py")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"La Skill «{nombre}» è diversa tra .claude/skills e .agents/skills: esegui python herramientas/sincronizar_skills.py")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: il subagente deve avere name e description nell'intestazione")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: name «{cab['name']}» non è uguale al nome del file")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.json non è un JSON valido: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"In AGENTS.md restano {len(pendientes)} [parentesi quadre] da compilare (normale prima di /empezar)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"C'è un {rel(p)} e il .gitignore non lo lascia fuori: finirebbe su GitHub")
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
                avisos.append(f"{rel(p)}: sembra contenere {que}. Il suo posto è il .env, non questo file")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com", "esempio.it"))}
        if correos:
            avisos.append(f"{rel(p)}: c'è un'e-mail scritta ({', '.join(sorted(correos)[:3])}). Le tue vanno in contexto/; quelle dei clienti in clientes-privado/")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Date, numeri di fattura (0001-00001234) e intervalli non sono telefoni: servono 9 cifre e non deve sembrare una data ISO.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: c'è qualcosa che sembra un telefono ({', '.join(sorted(telefonos)[:3])}). Se è di un cliente, va in clientes-privado/")

    print(f"{total} file controllati · Skill: {len(a)} (Claude Code) e {len(b)} (Codex) · Subagenti: {len(agentes)}")
    if avisos:
        print(f"\nDa guardare ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nAvvisi che non ti fermano ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nTUTTO OK: niente chiavi né dati personali fuori posto, e tutto è montato bene.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
