"""Yüklemeden önce beyninizin doğru kurulduğunu ve yanlış yerde anahtar ya da kişisel veri olmadığını kontrol eder.

Kullanım: python herramientas/revisar_repo.py              (Mac'te: python3)
          python herramientas/revisar_repo.py --estricto   contexto/ içindeki e-postaları ve telefon numaralarını da işaretler (klasörü yayımlamak ya da paylaşmak için)
Yalnızca okur: hiçbir şeyi değiştirmez. Sonunda HER ŞEY YOLUNDA der ya da bakmanız gerekenlerin listesini verir.

Kontrol ettikleri:
- AGENTS.md, CLAUDE.md (@AGENTS.md ile), README.md ve .gitignore (.env ve clientes-privado/ ile) dosyalarının yerinde olması.
- Her Skill: SKILL.md içeren bir klasör, name ve description içeren bir başlık ve klasörle aynı name.
- .claude/skills (Claude Code) ve .agents/skills (Codex) içindeki Skill'lerin aynı olması.
- .claude/agents içindeki her alt ajan: name ve description içeren bir başlık.
- .claude/settings.json dosyasının geçerli JSON olması.
- Hiçbir dosyada anahtar ya da token'a benzeyen bir şey olmaması (Anthropic, OpenAI, Google, Telegram, GitHub, Meta, Stripe, özel anahtarlar).
- contexto/ dışında e-posta ya da telefon numarası olmaması (kendi iletişim bilgileriniz oraya gider; müşterilerinkiler clientes-privado/ içine, yüklenmediği için o kontrol edilmez).
- AGENTS.md içinde doldurulmamış [köşeli parantez] kalmaması (yalnızca uyarır).
- .gitignore dışında kalan bir .env olmaması.
"""
import json
import re
import sys
from pathlib import Path

try:  # Windows cp1252 ile yazdırır: bir «» ya da emojide takılmasın diye UTF-8'e zorluyoruz.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
SALTEAR = {".git", "__pycache__", "clientes-privado", "secretos", "node_modules"}
EXTENSIONES = {".md", ".txt", ".py", ".json", ".yaml", ".yml", ".csv", ".html", ".css", ".js", ".env", ""}
CLAVES = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "Anthropic anahtarı"),
    (re.compile(r"sk-(?:proj-)?[A-Za-z0-9_\-]{32,}"), "OpenAI anahtarı"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{35}"), "Google anahtarı"),
    (re.compile(r"\b\d{8,10}:[A-Za-z0-9_\-]{35}\b"), "Telegram token'ı"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}"), "GitHub token'ı"),
    (re.compile(r"\bEAA[A-Za-z0-9]{40,}"), "Meta token'ı"),
    (re.compile(r"\b(?:sk|rk)_(?:live|test)_[A-Za-z0-9]{16,}"), "Stripe anahtarı"),
    (re.compile(r"\bAPP_USR-[A-Za-z0-9\-]{20,}"), "Mercado Pago token'ı"),
    (re.compile(r"\bxox[abp]-[A-Za-z0-9\-]{20,}"), "Slack token'ı"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "özel anahtar"),
    (re.compile(r"(?i)\b(?:api[_-]?key|token|password|parola|şifre|contraseña|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"), "atanmış bir anahtara benzeyen bir şey"),
]
CORREO = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
TELEFONO = re.compile(r"(?<![\w/:.-])\+?\d[\d\s().-]{8,}\d(?![\w.-])")
CORREOS_OK = {"noreply@anthropic.com"}
# Şablonlardaki, gerçek veri olmayan örnekler.
EJEMPLOS_OK = {"5491112345678", "+54 9 11 1234 5678", "+15551234567", "15551234567", "+1 555 123 4567",
               "905321234567", "+905321234567", "+90 532 123 45 67"}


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
            avisos.append(f"{nombre} eksik")
    if (RAIZ / "CLAUDE.md").exists() and "@AGENTS.md" not in (RAIZ / "CLAUDE.md").read_text(encoding="utf-8-sig"):
        avisos.append("CLAUDE.md @AGENTS.md'yi içe aktarmıyor: Claude Code kılavuzunuzu okumayacak")
    gi = (RAIZ / ".gitignore").read_text(encoding="utf-8-sig").splitlines() if (RAIZ / ".gitignore").exists() else []
    for debe in (".env", "clientes-privado/", "CLAUDE.local.md"):
        if debe not in gi:
            avisos.append(f".gitignore içinde «{debe}» yok")

    skills = {}
    for carpeta in (".claude/skills", ".agents/skills"):
        base = RAIZ / carpeta
        skills[carpeta] = {}
        if not base.exists():
            avisos.append(f"{carpeta} klasörü eksik")
            continue
        for d in sorted(x for x in base.iterdir() if x.is_dir()):
            sk = d / "SKILL.md"
            if not sk.exists():
                avisos.append(f"{rel(d)}: SKILL.md eksik")
                continue
            texto = sk.read_text(encoding="utf-8-sig")
            cab = encabezado(texto)
            if cab is None:
                avisos.append(f"{rel(sk)}: iki kesik çizgi arasındaki başlık eksik")
                continue
            if cab.get("name") != d.name:
                avisos.append(f"{rel(sk)}: name «{cab.get('name')}», «{d.name}» klasörüyle aynı değil")
            if not cab.get("description"):
                avisos.append(f"{rel(sk)}: description eksik (Skill'in ne zaman kullanılacağını o söyler)")
            elif len(cab["description"]) > 1024:
                suaves.append(f"{rel(sk)}: description 1024 karakteri geçiyor; Claude Code onu kısaltır")
            skills[carpeta][d.name] = texto.replace("\r\n", "\n")
    a, b = skills.get(".claude/skills", {}), skills.get(".agents/skills", {})
    for nombre in sorted(set(a) ^ set(b)):
        avisos.append(f"«{nombre}» Skill'i iki klasörden yalnızca birinde: python herramientas/sincronizar_skills.py komutunu çalıştırın")
    for nombre in sorted(set(a) & set(b)):
        if a[nombre] != b[nombre]:
            avisos.append(f"«{nombre}» Skill'i .claude/skills ve .agents/skills içinde farklı: python herramientas/sincronizar_skills.py komutunu çalıştırın")

    base = RAIZ / ".claude/agents"
    agentes = sorted(base.glob("*.md")) if base.exists() else []
    for f in agentes:
        cab = encabezado(f.read_text(encoding="utf-8-sig"))
        if not cab or not cab.get("name") or not cab.get("description"):
            avisos.append(f"{rel(f)}: alt ajanın başlığında name ve description olmalı")
        elif cab["name"] != f.stem:
            avisos.append(f"{rel(f)}: name «{cab['name']}» dosya adıyla aynı değil")

    ajustes = RAIZ / ".claude/settings.json"
    if ajustes.exists():
        try:
            json.loads(ajustes.read_text(encoding="utf-8-sig"))
        except ValueError as e:
            avisos.append(f".claude/settings.json geçerli bir JSON değil: {e}")

    agents_md = RAIZ / "AGENTS.md"
    if agents_md.exists():
        pendientes = re.findall(r"\[[^\]\n]{2,50}\]", agents_md.read_text(encoding="utf-8-sig"))
        if pendientes:
            suaves.append(f"AGENTS.md içinde {len(pendientes)} doldurulmamış [köşeli parantez] var (/empezar öncesinde normaldir)")

    total = 0
    for p in archivos():
        total += 1
        if p.name == ".env" or (p.name.startswith(".env.") and p.name != ".env.ejemplo"):
            if ".env" not in gi:
                avisos.append(f"Bir {rel(p)} var ve .gitignore onu dışarıda tutmuyor: GitHub'a yüklenirdi")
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
                avisos.append(f"{rel(p)}: içinde bir {que} var gibi görünüyor. Silin ve .env içine kaydedin")
        en_contexto = p.relative_to(RAIZ).parts[0] == "contexto"
        if en_contexto and not estricto:
            continue
        correos = {c for c in CORREO.findall(texto) if c.lower() not in CORREOS_OK and not c.lower().endswith(("ejemplo.com", "example.com"))}
        if correos:
            avisos.append(f"{rel(p)}: yazılı bir e-posta var ({', '.join(sorted(correos)[:3])}). Sizinkiler contexto/ içine; müşterilerinkiler clientes-privado/ içine")
        telefonos = {t.strip() for t in TELEFONO.findall(texto) if sum(ch.isdigit() for ch in t) >= 9 and t.strip() not in EJEMPLOS_OK}
        # Tarihler ve uzun örnek numaralar telefon numarası değildir: 9 rakam gerekir ve ISO tarihine benzememelidir.
        # Tarihler, fatura numaraları (0001-00001234) ve aralıklar telefon numarası değildir.
        telefonos = {t for t in telefonos if not re.match(r"\d{4}-\d{2}-\d{2}", t) and not re.match(r"\d{4,5}-\d{8}$", t)}
        if telefonos:
            avisos.append(f"{rel(p)}: telefon numarasına benzeyen bir şey var ({', '.join(sorted(telefonos)[:3])}). Bir müşteriye aitse clientes-privado/ içine gider")

    print(f"{total} dosya kontrol edildi · Skill'ler: {len(a)} (Claude Code) ve {len(b)} (Codex) · Alt ajanlar: {len(agentes)}")
    if avisos:
        print(f"\nBakılacaklar ({len(avisos)}):")
        for x in avisos:
            print(" -", x)
    if suaves:
        print(f"\nSizi durdurmayan uyarılar ({len(suaves)}):")
        for x in suaves:
            print(" -", x)
    if avisos:
        return 1
    print("\nHER ŞEY YOLUNDA: yanlış yerde anahtar ya da kişisel veri yok ve her şey doğru kurulmuş.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
