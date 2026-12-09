"""Vérifie que votre cerveau est bien réglé et qu'il n'y a ni clés ni données personnelles mal placées avant de l'envoyer en ligne.

Utilisation : python herramientas/revisar_repo.py              (sur Mac : python3)
              python herramientas/revisar_repo.py --estricto   signale aussi les e-mails et les téléphones de contexto/ (pour publier ou partager le dossier)
Il ne fait que lire : il ne modifie rien. À la fin, il affiche TOUT EST BON ou la liste des points à regarder.

Il vérifie :
- Que AGENTS.md, CLAUDE.md (avec @AGENTS.md), README.md et .gitignore (avec .env et clientes-privado/) sont là.
- Chaque Skill : un dossier avec SKILL.md, un en-tête avec name et description, et name identique au dossier.
- Que les Skills de .claude/skills (Claude Code) et de .agents/skills (Codex) sont les mêmes.
- Chaque sous-agent de .claude/agents : un en-tête avec name et description.
- Que .claude/settings.json est un JSON valide.
- Qu'aucun fichier ne contient quelque chose qui ressemble à une clé ou à un jeton (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, clés privées).
- Qu'il n'y a ni e-mails ni téléphones en dehors de contexto/ (vos coordonnées vont là ; celles des clients vont dans clientes-privado/, qui n'est pas vérifié parce qu'il n'est pas envoyé en ligne).
- Qu'il ne reste pas de [crochets] non remplis dans AGENTS.md (simple avertissement).
- Qu'il n'y a pas de .env hors du .gitignore.
"""
import json
import re
import sys
from pathlib import Path

try:  # Windows affiche en cp1252 : on force l'UTF-8 pour qu'il ne bloque pas sur un « » ou un émoji.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "clé Anthropic"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "clé OpenAI"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "clé Google"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "jeton Telegram"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "jeton GitHub"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "jeton Meta"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "clé Stripe"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "jeton Mercado Pago"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "jeton Slack"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "clé privée"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|jeton|password|mot[_ -]de[_ -]passe|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"),
     "chose qui ressemble à une clé recopiée"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Exemples des modèles, qui ne sont pas de vraies données.
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567",
               "33612345678", "+33612345678", "+33 6 12 34 56 78", "06 12 34 56 78"}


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
            avisos.append(f"Il manque {nombre}")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("CLAUDE.md n'importe pas @AGENTS.md : Claude Code ne lira pas votre manuel")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f".gitignore ne contient pas « {debe} »")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"Il manque le dossier {carpeta}")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)} : il manque SKILL.md")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)} : il manque l'en-tête entre les deux lignes de tirets")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)} : name « {cab.get('name')} » n'est pas identique au dossier « {d.name} »")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)} : il manque description (c'est elle qui indique quand utiliser la Skill)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)} : la description dépasse 1024 caractères ; Claude Code la coupe")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"La Skill « {nombre} » n'est que dans un des deux dossiers : lancez python herramientas/sincronizar_skills.py")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"La Skill « {nombre} » n'est pas la même dans .claude/skills et dans .agents/skills : lancez python herramientas/sincronizar_skills.py")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)} : le sous-agent a besoin de name et description dans l'en-tête")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)} : name « {cab['name']} » n'est pas identique au nom du fichier")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.json n'est pas un JSON valide : {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"AGENTS.md a {len(pendientes)} [crochets] non remplis (normal avant /empezar)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"Il y a un {rel(p)} et .gitignore ne l'exclut pas : il partirait sur GitHub")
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
                avisos.append(f"{rel(p)} : il semble contenir une {que}. Retirez-la et gardez-la dans .env")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com", "exemple.fr", "exemple.com"))}
        if correos:
            avisos.append(f"{rel(p)} : il y a un e-mail écrit ({', '.join(sorted(correos)[:3])}). Les vôtres vont dans contexto/ ; ceux des clients, dans clientes-privado/")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Les dates et les longs numéros d'exemple ne sont pas des téléphones : il faut 9 chiffres et que ça ne ressemble pas à une date ISO.
        # Les dates, les numéros de facture (0001-00001234) et les intervalles ne sont pas des téléphones.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)} : il y a quelque chose qui ressemble à un téléphone ({', '.join(sorted(telefonos)[:3])}). S'il est à un client, il va dans clientes-privado/")

    print(f"J'ai vérifié {total} fichiers · Skills : {len(a)} (Claude Code) et {len(b)} (Codex) · Sous-agents : {len(agentes)}")
    if avisos:
        print(f"\nÀ regarder ({len(avisos)}) :")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nAvertissements qui ne bloquent pas ({len(suaves)}) :")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nTOUT EST BON : ni clés ni données personnelles mal placées, et tout est bien réglé.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
