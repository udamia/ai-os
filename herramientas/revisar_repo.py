"""Ελέγχει ότι ο εγκέφαλός σας είναι σωστά στημένος και ότι δεν υπάρχουν κλειδιά ή προσωπικά στοιχεία εκτός θέσης πριν τον ανεβάσετε.

Χρήση: python herramientas/revisar_repo.py              (σε Mac: python3)
       python herramientas/revisar_repo.py --estricto   επισημαίνει επίσης email και τηλέφωνα στο contexto/ (για να δημοσιεύσετε ή να μοιραστείτε τον φάκελο)
Μόνο διαβάζει: δεν αλλάζει τίποτα. Στο τέλος λέει ΟΛΑ ΚΑΛΑ ή τη λίστα με όσα πρέπει να κοιτάξετε.

Ελέγχει:
- Ότι υπάρχουν τα AGENTS.md, CLAUDE.md (με @AGENTS.md), README.md και .gitignore (με .env και clientes-privado/).
- Κάθε Skill: φάκελο με SKILL.md, κεφαλίδα με name και description, και name ίδιο με τον φάκελο.
- Ότι οι Skills στο .claude/skills (Claude Code) και στο .agents/skills (Codex) είναι ίδιες.
- Κάθε υποπράκτορα στο .claude/agents: κεφαλίδα με name και description.
- Ότι το .claude/settings.json είναι έγκυρο JSON.
- Ότι κανένα αρχείο δεν έχει κάτι που μοιάζει με κλειδί ή token (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, ιδιωτικά κλειδιά).
- Ότι δεν υπάρχουν email ή τηλέφωνα έξω από το contexto/ (τα δικά σας στοιχεία επικοινωνίας μπαίνουν εκεί· των πελατών, στο clientes-privado/, που δεν ελέγχεται επειδή δεν ανεβαίνει).
- Ότι δεν έμειναν [αγκύλες] χωρίς συμπλήρωση στο AGENTS.md (μόνο προειδοποιεί).
- Ότι δεν υπάρχει .env έξω από το .gitignore.
"""
import json
import re
import sys
from pathlib import Path

try:  # Τα Windows τυπώνουν σε cp1252: επιβάλλουμε UTF-8 για να μην κολλήσει σε ελληνικά γράμματα, «» ή emoji.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "κλειδί της Anthropic"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "κλειδί της OpenAI"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "κλειδί της Google"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "token του Telegram"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "token του GitHub"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "token της Meta"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "κλειδί του Stripe"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "token του Mercado Pago"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "token του Slack"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "ιδιωτικό κλειδί"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|κλειδί|κωδικός|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "κάτι που μοιάζει με κλειδί σε μεταβλητή"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Παραδείγματα από τα πρότυπα, που δεν είναι πραγματικά στοιχεία.
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567",
               "306912345678", "+306912345678", "+30 691 234 5678", "302101234567", "+30 210 123 4567"}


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
            avisos.append(f"Λείπει το {nombre}")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("Το CLAUDE.md δεν εισάγει το @AGENTS.md: το Claude Code δεν θα διαβάσει το εγχειρίδιό σας")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f"Το .gitignore δεν έχει το «{debe}»")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"Λείπει ο φάκελος {carpeta}")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: λείπει το SKILL.md")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: λείπει η κεφαλίδα ανάμεσα στις δύο γραμμές με παύλες")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: το name «{cab.get('name')}» δεν είναι ίδιο με τον φάκελο «{d.name}»")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: λείπει το description (αυτό λέει πότε να χρησιμοποιηθεί η Skill)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: το description ξεπερνά τους 1024 χαρακτήρες· το Claude Code το κόβει")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"Η Skill «{nombre}» είναι μόνο σε έναν από τους δύο φακέλους: τρέξτε python herramientas/sincronizar_skills.py")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"Η Skill «{nombre}» διαφέρει στο .claude/skills και στο .agents/skills: τρέξτε python herramientas/sincronizar_skills.py")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: ο υποπράκτορας χρειάζεται name και description στην κεφαλίδα")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: το name «{cab['name']}» δεν είναι ίδιο με το όνομα του αρχείου")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f"Το .claude/settings.json δεν είναι έγκυρο JSON: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"Το AGENTS.md έχει {len(pendientes)} [αγκύλες] χωρίς συμπλήρωση (κανονικό πριν από το /empezar)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"Υπάρχει ένα {rel(p)} και το .gitignore δεν το κρατά έξω: θα ανέβαινε στο GitHub")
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
                avisos.append(f"{rel(p)}: φαίνεται να έχει {que}. Αφαιρέστε το και φυλάξτε το στο .env")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com", "paradeigma.gr"))}
        if correos:
            avisos.append(f"{rel(p)}: υπάρχει γραμμένο email ({', '.join(sorted(correos)[:3])}). Τα δικά σας μπαίνουν στο contexto/· των πελατών, στο clientes-privado/")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Οι ημερομηνίες και οι μεγάλοι αριθμοί παραδειγμάτων δεν είναι τηλέφωνα: θέλει 9 ψηφία και να μη μοιάζει με ημερομηνία ISO.
        # Ημερομηνίες, αριθμοί τιμολογίων (0001-00001234) και διαστήματα δεν είναι τηλέφωνα.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: υπάρχει κάτι που μοιάζει με τηλέφωνο ({', '.join(sorted(telefonos)[:3])}). Αν είναι πελάτη, πηγαίνει στο clientes-privado/")

    print(f"Έλεγξα {total} αρχεία · Skills: {len(a)} (Claude Code) και {len(b)} (Codex) · Υποπράκτορες: {len(agentes)}")
    if avisos:
        print(f"\nΓια να κοιτάξετε ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nΠροειδοποιήσεις που δεν σας σταματούν ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nΟΛΑ ΚΑΛΑ: κανένα κλειδί ή προσωπικό στοιχείο εκτός θέσης, και όλα είναι σωστά στημένα.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
