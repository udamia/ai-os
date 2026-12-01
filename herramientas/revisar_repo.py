"""Revisa que tu cerebro esté bien armado y que no haya claves ni datos personales fuera de lugar antes de subirlo.

Uso: python herramientas/revisar_repo.py              (en Mac: python3)
     python herramientas/revisar_repo.py --estricto   también marca correos y teléfonos en contexto/ (para publicar o compartir la carpeta)
Solo lee: no cambia nada. Al final dice TODO BIEN o la lista de lo que hay que mirar.

Revisa:
- Que estén AGENTS.md, CLAUDE.md (con @AGENTS.md), README.md y .gitignore (con .env y clientes-privado/).
- Cada Skill: carpeta con SKILL.md, encabezado con name y description, y name igual a la carpeta.
- Que las Skills de .claude/skills (Claude Code) y .agents/skills (Codex) sean las mismas.
- Cada subagente de .claude/agents: encabezado con name y description.
- Que .claude/settings.json sea un JSON válido.
- Que ningún archivo tenga algo con forma de clave o token (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, claves privadas).
- Que no haya correos ni teléfonos fuera de contexto/ (tus propios datos de contacto van ahí; los de clientes, en clientes-privado/, que no se revisa porque no se sube).
- Que no queden [corchetes] sin completar en AGENTS.md (solo avisa).
- Que no haya un .env fuera del .gitignore.
"""
import json
import re
import sys
from pathlib import Path

try:  # Windows imprime en cp1252: forzamos UTF-8 para que no se trabe con un «» o un emoji.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "clave de Anthropic"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "clave de OpenAI"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "clave de Google"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "token de Telegram"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "token de GitHub"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "token de Meta"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "clave de Stripe"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "token de Mercado Pago"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "token de Slack"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "clave privada"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "algo con forma de clave asignada"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Ejemplos de las plantillas que no son datos reales.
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
            avisos.append(f"Falta {nombre}")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("CLAUDE.md no importa @AGENTS.md: Claude Code no va a leer tu manual")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f".gitignore no tiene «{debe}»")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"Falta la carpeta {carpeta}")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: falta SKILL.md")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: falta el encabezado entre las dos líneas de guiones")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: name «{cab.get('name')}» no es igual a la carpeta «{d.name}»")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: falta description (es lo que le dice cuándo usarla)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: la description pasa los 1024 caracteres; Claude Code la corta")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"La Skill «{nombre}» está solo en una de las dos carpetas: corré python herramientas/sincronizar_skills.py")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"La Skill «{nombre}» dice distinto en .claude/skills y en .agents/skills: corré python herramientas/sincronizar_skills.py")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: el subagente necesita name y description en el encabezado")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: name «{cab['name']}» no es igual al nombre del archivo")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.json no es un JSON válido: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"AGENTS.md tiene {len(pendientes)} [corchetes] sin completar (normal antes de /empezar)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"Hay un {rel(p)} y .gitignore no lo deja afuera: se subiría a GitHub")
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
                avisos.append(f"{rel(p)}: parece tener una {que}. Sacala y guardala en .env")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com"))}
        if correos:
            avisos.append(f"{rel(p)}: hay un correo escrito ({', '.join(sorted(correos)[:3])}). Los tuyos van en contexto/; los de clientes, en clientes-privado/")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Fechas y números largos de ejemplo no son teléfonos: se exigen 9 dígitos y que no parezca una fecha ISO.
        # Fechas, números de factura (0001-00001234) y rangos no son teléfonos.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: hay algo con forma de teléfono ({', '.join(sorted(telefonos)[:3])}). Si es de un cliente, va en clientes-privado/")

    print(f"Revisé {total} archivos · Skills: {len(a)} (Claude Code) y {len(b)} (Codex) · Subagentes: {len(agentes)}")
    if avisos:
        print(f"\nPara mirar ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nAvisos que no frenan ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nTODO BIEN: no hay claves ni datos personales fuera de lugar, y todo está bien armado.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
