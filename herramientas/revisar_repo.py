"""Prüft, ob Ihr Gehirn richtig eingerichtet ist und ob vor dem Hochladen keine Schlüssel oder persönlichen Daten am falschen Ort liegen.

Aufruf: python herramientas/revisar_repo.py              (auf dem Mac: python3)
        python herramientas/revisar_repo.py --estricto   markiert auch E-Mail-Adressen und Telefonnummern in contexto/ (zum Veröffentlichen oder Teilen des Ordners)
Es liest nur: Es ändert nichts. Am Ende sagt es ALLES IN ORDNUNG oder die Liste der Dinge, die Sie ansehen sollten.

Es prüft:
- Dass AGENTS.md, CLAUDE.md (mit @AGENTS.md), README.md und .gitignore (mit .env und clientes-privado/) da sind.
- Jeden Skill: ein Ordner mit SKILL.md, ein Kopf mit name und description, und name gleich dem Ordner.
- Dass die Skills in .claude/skills (Claude Code) und .agents/skills (Codex) gleich sind.
- Jeden Subagenten in .claude/agents: ein Kopf mit name und description.
- Dass .claude/settings.json gültiges JSON ist.
- Dass keine Datei etwas enthält, das wie ein Schlüssel oder Token aussieht (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, private Schlüssel).
- Dass es keine E-Mail-Adressen oder Telefonnummern außerhalb von contexto/ gibt (Ihre eigenen Kontaktdaten gehören dorthin; die von Kunden nach clientes-privado/, das nicht geprüft wird, weil es nicht hochgeladen wird).
- Dass in AGENTS.md keine unausgefüllten [Klammern] übrig sind (es warnt nur).
- Dass es keine .env außerhalb der .gitignore gibt.
"""
import json
import re
import sys
from pathlib import Path

try:  # Windows gibt in cp1252 aus: Wir erzwingen UTF-8, damit es nicht an einem «» oder einem Emoji hängen bleibt.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "Anthropic-Schlüssel"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "OpenAI-Schlüssel"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "Google-Schlüssel"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "Telegram-Token"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "GitHub-Token"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "Meta-Token"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "Stripe-Schlüssel"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "Mercado-Pago-Token"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "Slack-Token"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "privater Schlüssel"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|passwort|kennwort|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "etwas, das wie ein zugewiesener Schlüssel aussieht"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Beispiele aus den Vorlagen, die keine echten Daten sind.
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567",
               "4915123456789", "+4915123456789", "+49 151 23456789"}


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
            avisos.append(f"{nombre} fehlt")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("CLAUDE.md importiert @AGENTS.md nicht: Claude Code wird Ihr Handbuch nicht lesen")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f".gitignore enthält «{debe}» nicht")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"Der Ordner {carpeta} fehlt")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: SKILL.md fehlt")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: Der Kopf zwischen den zwei Strichlinien fehlt")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: name «{cab.get('name')}» ist nicht gleich dem Ordner «{d.name}»")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: description fehlt (sie sagt, wann der Skill genutzt wird)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: Die description hat mehr als 1024 Zeichen; Claude Code schneidet sie ab")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"Der Skill «{nombre}» liegt nur in einem der beiden Ordner: Führen Sie python herramientas/sincronizar_skills.py aus")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"Der Skill «{nombre}» ist in .claude/skills und in .agents/skills verschieden: Führen Sie python herramientas/sincronizar_skills.py aus")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: Der Subagent braucht name und description im Kopf")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: name «{cab['name']}» ist nicht gleich dem Dateinamen")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.json ist kein gültiges JSON: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"AGENTS.md hat {len(pendientes)} unausgefüllte [Klammern] (normal vor /empezar)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"Es gibt eine {rel(p)}, und .gitignore hält sie nicht draußen: Sie würde zu GitHub hochgeladen")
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
                avisos.append(f"{rel(p)}: Scheint einen {que} zu enthalten. Entfernen und in .env speichern")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com"))}
        if correos:
            avisos.append(f"{rel(p)}: Hier steht eine E-Mail-Adresse ({', '.join(sorted(correos)[:3])}). Ihre gehören nach contexto/, die von Kunden nach clientes-privado/")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Daten und lange Beispielnummern sind keine Telefonnummern: Es braucht 9 Ziffern, und es darf nicht wie ein ISO-Datum aussehen.
        # Daten, Rechnungsnummern (0001-00001234) und Bereiche sind keine Telefonnummern.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: Hier steht etwas, das wie eine Telefonnummer aussieht ({', '.join(sorted(telefonos)[:3])}). Wenn sie einem Kunden gehört, kommt sie nach clientes-privado/")

    print(f"Geprüft: {total} Dateien · Skills: {len(a)} (Claude Code) und {len(b)} (Codex) · Subagenten: {len(agentes)}")
    if avisos:
        print(f"\nAnzusehen ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nHinweise, die Sie nicht stoppen ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nALLES IN ORDNUNG: keine Schlüssel oder persönlichen Daten am falschen Ort, und alles ist richtig eingerichtet.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
