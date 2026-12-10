# Şablonlar: işletme kendi kendine yürüsün diye

Asistanınızın okumayı bildiği biçimde boş tablolardır. Kopyalarsınız, bir kez doldurursunuz, sonra asistan onayınızla onları güncel tutar.

| Şablon | Ne için | Canlı kopya nereye gider |
|---|---|---|
| `presupuesto.md` | Anlaşılması ve kabul edilmesi kolay bir fiyat teklifi | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | Kim neyi bekliyor ve ona ne zaman yazmanız gerekiyor | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | Size borçlu olunanlar, vadesi ne zaman, neler ödendi | `clientes-privado/cobros.csv` |
| `tareas.md` | Tarihleriyle yapılacaklarınız | `clientes-privado/tareas.md` |
| `caja.csv` | Gün ve ayın size ne bıraktığını bilmek için her gerçek gelir ve gider (`profit-y-caja`) | `clientes-privado/caja.csv` |
| `reclamos.csv` | Hiçbiri görülmeden açık kalmasın diye kodlu her şikâyet ya da iade (`reclamos-y-devoluciones`) | `clientes-privado/reclamos.csv` |
| `pendientes.md` | Haftada bir halledilecek, istenen faturalar, iade faturaları ve belgesiz giderler | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | Her ay muhasebecinize gönderdikleriniz | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | Yorum istemek ve gelenlere cevap vermek | olduğu gibi kullanılır |
| `contenido-semanal.md` | Her hafta paylaştıklarınız, tek bir yerde | `trabajos/contenido/` |
| `acta-de-reunion.md` | Nelerin konuşulduğu ve kimin ne yapacağı | `trabajos/actas/` |
| `plan-de-la-semana.md` | 10 dakikada pazartesi | `trabajos/semana-<fecha>.md` |

**Müşteri bilgisi içerenler** (takip, tahsilatlar, faturalar, müşteri adı geçiyorsa görevler) GitHub'a yüklenmeyen `clientes-privado/` içinde durur. Diğerleri `trabajos/` içine gidebilir.

**Asistan onları nasıl doldurur:** “[müşteri]'yi takibe ekle: teklifi bugün gönderdim, perşembe yazacağım”. “[müşteri]'nin ödemesini ödendi olarak işaretle”. “Haftanın planını yap”. Dosyayı düzenler ve size değişen satırı gösterir.

**CSV dosyaları** Excel, Google E-Tablolar ya da Numbers ile açılır. Her zaman CSV (virgülle ayrılmış) olarak kaydedin, ilk satır tam olarak olduğu gibi kalsın.

**Programların okuduğu kelimeler:** ilk satırdaki sütun adları ve birkaç durum kelimesi programlar onları aradığı için olduğu gibi kalır. `cobros.csv` içinde estado `pendiente` (bekliyor), `pagado` (ödendi) ya da `cancelado` (iptal) olur. `seguimiento.csv` içinde estado `abierto` (açık) ya da `cerrado` (kapalı) olur. `tareas.md` içinde son tarih “· vence YYYY-AA-GG” biçiminde yazılır (vence = vadesi).
