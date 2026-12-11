"""Ellenőrzi, hogy a második agyad jól be van-e állítva, és hogy feltöltés előtt nincsenek-e benne kulcsok vagy személyes adatok rossz helyen.

Használat: python herramientas/revisar_repo.py              (Macen: python3)
         python herramientas/revisar_repo.py --estricto   a contexto/ mappában lévő e-mail-címekre és telefonszámokra is figyelmeztet (ha nyilvánossá akarod tenni vagy meg akarod osztani a mappát)
Csak olvas: semmit nem változtat meg. A végén azt írja ki, hogy MINDEN RENDBEN, vagy felsorolja, mit kell megnézned.

Ezeket ellenőrzi:
- Megvan-e az AGENTS.md, a CLAUDE.md (benne @AGENTS.md), a README.md és a .gitignore (benne .env és clientes-privado/).
- Minden Skill: van-e mappája SKILL.md-vel, fejléce name-mel és description-nel, és a name egyezik-e a mappa nevével.
- Ugyanazok-e a Skillek a .claude/skills (Claude Code) és a .agents/skills (Codex) mappában.
- Minden alügynök a .claude/agents mappában: van-e fejléce name-mel és description-nel.
- Érvényes JSON-e a .claude/settings.json.
- Nincs-e valamelyik fájlban olyasmi, ami kulcsnak tűnik (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, privát kulcsok).
- Nincsenek-e e-mail-címek vagy telefonszámok a contexto/ mappán kívül (a saját elérhetőségeid oda valók; az ügyfelek adatai a clientes-privado/ mappába, ezt nem ellenőrzi, mert nem töltődik fel).
- Maradtak-e kitöltetlen [szögletes zárójelek] az AGENTS.md-ben (csak figyelmeztet).
- Nincs-e olyan .env fájl, amit a .gitignore átengedne.
"""
import json
import re
import sys
from pathlib import Path

try:  # Windowson cp1250/cp1252 kódolással ír ki: UTF-8-at kényszerítünk, hogy ne akadjon el a „” jeleken, ékezeteken vagy emojikon.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "Anthropic-kulcs"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "OpenAI-kulcs"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "Google-kulcs"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "Telegram-kulcs"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "GitHub-kulcs"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "Meta-kulcs"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "Stripe-kulcs"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "Mercado Pago-kulcs"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "Slack-kulcs"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "privát kulcs"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|heslo|klic|klíč|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "valami, ami beírt kulcsnak tűnik"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Példák a sablonokból, ezek nem valódi adatok.
EJEMPLOS_OK = {"+36 30 123 4567", "5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567",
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
            avisos.append(f"Hiányzik: {nombre}")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("A CLAUDE.md nem hivatkozik az @AGENTS.md-re: így a Claude Code nem olvassa el a kézikönyvedet")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f"A .gitignore-ból hiányzik ez: „{debe}”")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"Hiányzik a mappa: {carpeta}")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: hiányzik a SKILL.md")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: hiányzik a fejléc a két kötőjeles sor között")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: a name („{cab.get('name')}”) nem egyezik a mappa nevével („{d.name}”)")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: hiányzik a description (ez mondja meg, mikor kell használni a Skillt)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: a description hosszabb 1024 karakternél; a Claude Code levágja")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"A(z) „{nombre}” Skill csak az egyik mappában van meg: futtasd ezt: python herramientas/sincronizar_skills.py")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"A(z) „{nombre}” Skill eltér a .claude/skills és a .agents/skills mappában: futtasd ezt: python herramientas/sincronizar_skills.py")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: az alügynök fejlécében kell name és description")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: a name („{cab['name']}”) nem egyezik a fájl nevével")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f"A .claude/settings.json nem érvényes JSON: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"Az AGENTS.md-ben kitöltetlen [szögletes zárójelek] vannak: {len(pendientes)} (a /empezar előtt ez normális)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"Itt van a(z) {rel(p)}, és a .gitignore nem állítja meg: felkerülne a GitHubra")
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
                avisos.append(f"{rel(p)}: úgy tűnik, ebben van egy {que}. Töröld innen, és tedd a .env fájlba")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com", "pelda.hu"))}
        if correos:
            avisos.append(f"{rel(p)}: e-mail-cím van benne ({', '.join(sorted(correos)[:3])}). A sajátod a contexto/ mappába való, az ügyfeleké a clientes-privado/ mappába")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # A példákban szereplő dátumok és hosszú számok nem telefonszámok: legalább 9 számjegy kell, és nem nézhet ki ISO-dátumnak.
        # A dátumok, számlaszámok (0001-00001234) és tartományok nem telefonszámok.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: van benne valami, ami telefonszámnak tűnik ({', '.join(sorted(telefonos)[:3])}). Ha egy ügyfélé, a clientes-privado/ mappába való")

    print(f"Átnézett fájlok: {total} · Skillek: {len(a)} (Claude Code) és {len(b)} (Codex) · Alügynökök: {len(agentes)}")
    if avisos:
        print(f"\nEzeket nézd meg ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nFigyelmeztetések, amelyek nem akadályoznak ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nMINDEN RENDBEN: nincsenek kulcsok vagy személyes adatok rossz helyen, és minden jól be van állítva.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
