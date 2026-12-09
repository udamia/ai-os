"""Confere se o seu cérebro está bem montado e se não há chaves nem dados pessoais fora do lugar, antes de subir.

Uso: python herramientas/revisar_repo.py              (no Mac: python3)
     python herramientas/revisar_repo.py --estricto   também aponta e-mails e telefones dentro de contexto/ (para publicar ou compartilhar a pasta)
Só lê: não muda nada. No final diz TUDO CERTO ou a lista do que olhar.

O que confere:
- Que existam AGENTS.md, CLAUDE.md (com @AGENTS.md), README.md e .gitignore (com .env e clientes-privado/).
- Cada Skill: uma pasta com SKILL.md, um cabeçalho com name e description, e name igual ao da pasta.
- Que as Skills de .claude/skills (Claude Code) e de .agents/skills (Codex) sejam as mesmas.
- Cada subagente de .claude/agents: um cabeçalho com name e description.
- Que .claude/settings.json seja um JSON válido.
- Que nenhum arquivo tenha algo com cara de chave ou token (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, chaves privadas).
- Que não haja e-mails nem telefones fora de contexto/ (os seus dados de contato vão lá; os dos clientes, em clientes-privado/, que não é conferido porque não sobe).
- Que não fiquem [colchetes] sem preencher no AGENTS.md (só avisa).
- Que não haja um .env fora do .gitignore.
"""
import json
import re
import sys
from pathlib import Path

try:  # O Windows imprime em cp1252: forçamos UTF-8 para não travar num «» ou num emoji.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "uma chave da Anthropic"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "uma chave da OpenAI"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "uma chave do Google"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "um token do Telegram"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "um token do GitHub"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "um token da Meta"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "uma chave do Stripe"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "um token do Mercado Pago"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "um token do Slack"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "uma chave privada"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|senha|chave|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "algo com cara de chave atribuída"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Exemplos dos modelos, que não são dados reais.
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567",
               "5511912345678", "+5511912345678", "+55 11 91234-5678"}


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
        avisos.append("O CLAUDE.md não importa o @AGENTS.md: o Claude Code não vai ler o seu manual")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f"Falta «{debe}» no .gitignore")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"Falta a pasta {carpeta}")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: falta o SKILL.md")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: falta o cabeçalho entre as duas linhas de tracinhos")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: o name «{cab.get('name')}» não é igual ao da pasta «{d.name}»")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: falta a description (é ela que diz quando usar a Skill)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: a description passa de 1024 caracteres; o Claude Code corta")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"A Skill «{nombre}» está só numa das duas pastas: rode python herramientas/sincronizar_skills.py")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"A Skill «{nombre}» está diferente em .claude/skills e em .agents/skills: rode python herramientas/sincronizar_skills.py")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: o subagente precisa de name e description no cabeçalho")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: o name «{cab['name']}» não é igual ao nome do arquivo")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.json não é um JSON válido: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"O AGENTS.md tem {len(pendientes)} [colchetes] sem preencher (normal antes do /empezar)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"Existe um {rel(p)} e o .gitignore não deixa ele de fora: ele subiria para o GitHub")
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
                avisos.append(f"{rel(p)}: parece ter {que}. Tire daqui e guarde no .env")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com", "exemplo.com", "exemplo.com.br"))}
        if correos:
            avisos.append(f"{rel(p)}: há um e-mail escrito ({', '.join(sorted(correos)[:3])}). Os seus vão em contexto/; os dos clientes, em clientes-privado/")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Datas, números de nota fiscal (0001-00001234) e intervalos não são telefones: são precisos 9 dígitos e não pode parecer uma data ISO.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: há algo com cara de telefone ({', '.join(sorted(telefonos)[:3])}). Se for de um cliente, vai em clientes-privado/")

    print(f"Conferi {total} arquivos · Skills: {len(a)} (Claude Code) e {len(b)} (Codex) · Subagentes: {len(agentes)}")
    if avisos:
        print(f"\nPara olhar ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nAvisos que não travam ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nTUDO CERTO: nada de chaves nem dados pessoais fora do lugar, e tudo está bem montado.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
