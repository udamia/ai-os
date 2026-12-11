"""Sabah bildirimi: vadesi gelenler, kime yazmanız gerektiği ve bu haftanın görevleri.

Kullanım (Mac'te python yerine python3 yazın):
    python herramientas/aviso_manana.py                 bildirimi gösterir ve trabajos/manana-<fecha>.md dosyasına kaydeder
    python herramientas/aviso_manana.py --telegram      ayrıca Telegram'ınıza kısa bir özet (yalnızca sayılar) gönderir
    python herramientas/aviso_manana.py --telegram --con-nombres   adları içeren özet (Telegram'ınızda kalır)
    python herramientas/aviso_manana.py --fecha 2026-03-15        bugün o tarihmiş gibi hesaplar

clientes-privado/ klasöründen (GitHub'a yüklenmez) üç dosya okur:
    cobros.csv        cliente,concepto,monto,moneda,vence,estado      (estado: pendiente | pagado | cancelado)
    seguimiento.csv   cliente,ultimo_contacto,proximo_paso,fecha_proximo,estado   (estado: abierto | cerrado)
    tareas.md         «- [ ] metin · vence YYYY-MM-DD» satırları (tarih isteğe bağlıdır)
Sütun adları, estado değerleri (pendiente = bekliyor, pagado = ödendi, cancelado = iptal,
abierto = açık, cerrado = kapalı) ve «vence» (= vadesi) kelimesi olduğu gibi kalır: program onları okur.
Boş şablonlar plantillas/ içindedir. Bir dosya eksikse bunu söyler ve diğerleriyle devam eder.
Yalnızca okur. Müşterilere hiçbir şey göndermez. Yalnızca Python ile gelenleri kullanır: hiçbir şey kurmanız gerekmez.
"""
import csv
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

try:  # Windows cp1252 ile yazdırır ve emojilerde takılır: UTF-8'e zorluyoruz.
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

RAIZ = Path(__file__).resolve().parent.parent
PRIVADO = RAIZ / "clientes-privado"
TRABAJOS = RAIZ / "trabajos"
PIE = "Ekleyebileceğiniz her şeyi görmek için /ver-opciones yazın."
DIAS = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]


def fecha(texto):
    """YYYY-MM-DD ya da DD/MM/YYYY kabul eder. Anlayamazsa None döndürür."""
    texto = (texto or "").strip()
    for formato in ("%Y-%m-%d", "%d/%m/%Y", "%d/%m/%y"):
        try:
            return datetime.strptime(texto, formato).date()
        except ValueError:
            pass
    return None


def leer_csv(nombre):
    ruta = PRIVADO / nombre
    if not ruta.exists():
        return None
    with ruta.open(encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    return [{(k or "").strip().lower(): (v or "").strip() for k, v in fila.items()} for fila in filas]


def cobros(hoy):
    filas = leer_csv("cobros.csv")
    if filas is None:
        return None
    vencidos, pronto = [], []
    for f in filas:
        if f.get("estado", "pendiente").lower() != "pendiente":
            continue
        if not f.get("cliente") and not f.get("concepto"):
            continue
        v = fecha(f.get("vence"))
        linea = f"{f.get('cliente', '?')} · {f.get('concepto', '')} · {f.get('monto', '?')} {f.get('moneda', '')}".strip()
        if v is None:
            pronto.append(linea + " · [tarih yok]")
        elif v < hoy:
            vencidos.append(f"{linea} · vadesi {v.strftime('%d/%m')} idi ({(hoy - v).days} gün)")
        elif v <= hoy + timedelta(days=1):
            pronto.append(f"{linea} · vadesi {'bugün' if v == hoy else 'yarın'}")
    vencidos.sort()
    return vencidos, pronto


def seguimientos(hoy):
    filas = leer_csv("seguimiento.csv")
    if filas is None:
        return None
    salida = []
    for f in filas:
        if f.get("estado", "abierto").lower() != "abierto" or not f.get("cliente"):
            continue
        p = fecha(f.get("fecha_proximo"))
        if p is None or p <= hoy:
            cuando = "tarih yok" if p is None else ("bugün" if p == hoy else f"{p.strftime('%d/%m')} tarihinden beri")
            salida.append(f"{f['cliente']} · {f.get('proximo_paso', '?')} · {cuando}")
    return salida


def tareas(hoy):
    ruta = PRIVADO / "tareas.md"
    if not ruta.exists():
        return None
    salida = []
    limite = hoy + timedelta(days=7)
    for linea in ruta.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"\s*-\s*\[ \]\s*(.+)", linea)
        if not m:
            continue
        texto = m.group(1).strip()
        mv = re.search(r"vence\s+(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2}/\d{2,4})", texto)
        v = fecha(mv.group(1)) if mv else None
        if v is None:
            salida.append(texto)
        elif v < hoy:
            salida.append(f"{texto} · GECİKMİŞ")
        elif v <= limite:
            salida.append(texto)
    return salida


def recordatorios(hoy):
    """/configurar-recordatorios ile kaydettikleriniz. Hatırlatma kullanmıyorsanız bildirim yine aynı şekilde çıkar."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import recordatorios as r
        return r.para_hoy(hoy)
    except ImportError:
        return None


def armar(hoy):
    c = cobros(hoy)
    s = seguimientos(hoy)
    t = tareas(hoy)
    faltan = [n for n, x in (("cobros.csv", c), ("seguimiento.csv", s), ("tareas.md", t)) if x is None]
    vencidos, pronto = c if c else ([], [])
    s = s or []
    t = t or []

    primero = []
    primero += [f"Tahsil et: {x}" for x in vencidos[:2]]
    primero += [f"Yaz: {x}" for x in s[:2]]
    primero += [f"Yap: {x}" for x in t if "GECİKMİŞ" in x][:1]
    primero = primero[:3] or ["Klasörde acil bir şey yok. Önceliklerinizde ilerlemek için iyi bir gün."]

    lineas = [f"☀️ Bugün, {DIAS[hoy.weekday()]} {hoy.strftime('%d/%m/%Y')}", "", "Önce bunlar:"]
    lineas += [f"{i}. {x}" for i, x in enumerate(primero, 1)]
    lineas += ["", f"💰 Tahsilatlar: {len(vencidos)} gecikmiş · {len(pronto)} tanesinin vadesi bugün ya da yarın",
               f"📞 Takipler: bugün için {len(s)}", f"☐ Görevler: bu hafta {len(t)} açık",
               "📧 E-postalar ve 📅 takvim: bağlayıcınız varsa asistanınız ekler (manana Skill'i, Adım 2)"]
    r = recordatorios(hoy)
    if r is not None:
        lineas.insert(lineas.index(next(x for x in lineas if x.startswith("📧"))), f"⏰ Hatırlatmalar: bugün için {len(r)}")
    if faltan:
        lineas += ["", "Eksik: " + ", ".join(faltan) + " (clientes-privado/ içinde; şablonu plantillas/ klasöründen kopyalayın)."]
    if vencidos or pronto:
        lineas += ["", "Tahsilatlar:"] + [f"- 🔴 {x}" for x in vencidos] + [f"- 🟡 {x}" for x in pronto]
    if s:
        lineas += ["", "Takipler:"] + [f"- 📞 {x}" for x in s]
    if t:
        lineas += ["", "Görevler:"] + [f"- ☐ {x}" for x in t]
    if r:
        lineas += ["", "Hatırlatmalar:"] + [f"- ⏰ {x}" for x in r]
    lineas += ["", PIE]
    resumen = (f"☀️ {DIAS[hoy.weekday()]} {hoy.strftime('%d/%m')}: {len(vencidos)} gecikmiş tahsilat, {len(pronto)} tanesinin vadesi bugün ya da yarın, "
               f"{len(s)} takip, {len(t)} görev. Ayrıntılar trabajos/manana-{hoy.isoformat()}.md içinde")
    return "\n".join(lineas), resumen, primero


def main(args):
    if any(a in ("--help", "-h", "ayuda") for a in args):
        print(__doc__)
        return 0
    hoy = date.today()
    if "--fecha" in args:
        i = args.index("--fecha")
        hoy = fecha(args[i + 1]) if i + 1 < len(args) else None
        if hoy is None:
            print("--fecha sonrasına tarihi YYYY-MM-DD biçiminde yazın.")
            return 1
    informe, resumen, primero = armar(hoy)
    print(informe)
    TRABAJOS.mkdir(exist_ok=True)
    salida = TRABAJOS / f"manana-{hoy.isoformat()}.md"
    salida.write_text(informe + "\n", encoding="utf-8")
    print(f"\nKaydedildi: {salida.relative_to(RAIZ).as_posix()}")
    if "--telegram" in args:
        texto = resumen
        if "--con-nombres" in args:
            texto += "\n\nÖnce bunlar:\n" + "\n".join(f"{i}. {x}" for i, x in enumerate(primero, 1))
        r = subprocess.run([sys.executable, str(RAIZ / "telegram" / "avisar.py"), texto[:1000]], cwd=RAIZ)
        return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
