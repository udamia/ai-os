---
name: ebook-de-cero
description: Bir rehberi, e-kitabı ya da indirilebilir bir kaynağı onay duraklarıyla baştan sona oluşturur: brief, araştırma, teklif, içindekiler, asistanın yazdığı tam metin, görünüm ve kapak, PDF, bonuslar, satış sayfası ve teslim. Biri “X hakkında bir rehber yap”, “bir e-kitap satmak istiyorum”, “X'in PDF'ini yap”, “[rehber] ile devam edelim” dediğinde kullan. Satmak (dijital ürün) ya da hediye etmek (sayfanızdaki ücretsiz kaynak) için çalışır.
---

# Sıfırdan bir e-kitap, duraklarla

Metnin tamamını asistan yazar; kapağı ve çizimleri bir görsel aracı çizer; PDF'i bir betik hazırlar. Siz her durakta onaylarsınız. **Önce her seferinde bir tane:** bir örnek, onay ve ancak ondan sonra geri kalanı.

## Pazarlığı olmayanlar

- **Hiçbir durak atlanmaz**, “durmadan devam et” denilse bile. Birini atlamak isterseniz koduyla söylersiniz (“P4'ü atla”).
- **Kitap başına yalnızca bir açık durak.** Her mesaj kitabı, kodu ve neyin onaylandığını tekrarlar.
- **Bütün ilerleme `trabajos/<libro>/estado.md` içinde tutulur**: trafik ışıklı aşama tablosu, güncel kararlar (en fazla 15 satır) ve bir kayıt. Kaldığı yerden devam etmeyi mümkün kılan budur.
- **Uydurma hiçbir şey yok:** kaynaklı bilgiler, alıcı sayısı yok, sahte müşteri yorumu yok. Kapağın vaat ettiği (sayfa, prompt, tarif sayısı) son PDF'te sayılır.
- Kitap başına **tek bir cinsiyet biçimi ve tek bir hitap biçimi**.
- Reddedilen silinmez: `trabajos/<libro>/descartados/` içine gider.

## Rota

| Adım | 🛑 | Ne gönderilir | Neyle |
|---|---|---|---|
| Brief | P0 | 8 ila 10 satır: konu, kimin için, vaat, uzunluk, dil, marka, satmak mı hediye mi; en fazla 3 soru | `brief-angulo-oferta` Adım 1 |
| Araştırma | P1 | Konuda neler var (3 rakip, 3 gerçek kitap, okurların övdüğü ve eleştirdiği), 2 ya da 3 ad, önerilen açı | `investigacion-y-contenido` Adım 1 ve `brief-angulo-oferta` |
| Teklif ve içindekiler | P2 | 10 ila 15 satırda içindekiler, her bonus tek satırda, mod (kısa deneme sürümü ya da tam kitap), satılıyorsa fiyat | `brief-angulo-oferta` Adım 4 ve 5 |
| İçerik | P2B | “Megaprompt”: kitabın ne sattığı ve ne satmadığı, neyin yasak olduğu, neyin zorunlu olduğu, yapı, nasıl yazıldığı | `investigacion-y-contenido` Adım 3 |
| Metin | PİLOT | Basit bir PDF içinde tam bir örnek bölüm. Onayla geri kalanı durmadan | Asistan yazar; uzunsa bölüm başına alt ajanlar |
| İnceleme | durak yok | “12 bölümü inceledim: 0 yasak kelime, 0 hitap değişikliği, kaynaklarıyla doğrulanmış 3 bilgi” | `.md` dosyaları üzerinde arama + başka bir dilse `traductor-nativo` |
| Palet ve kapak | P3 | A, B, C olmak üzere 3 seçenekli tek bir görsel ve seçenek başına bir satır; sonra küçük önizlemesiyle (telefonda nasıl göründüğü) seçilen kapak | Görsel aracı; `tapas-y-mockups` |
| PDF | PDF | PDF (50 MB'ın altındaysa) ve bütün sayfaları küçük resim olarak içeren bir sayfa | `herramientas/armar_pdf.md` (Markdown → HTML → tarayıcıyla PDF) |
| Bonuslar | BONUS | Örnek olarak 1. bonus; onayla geri kalanı | Aynı yöntem, daha kısa |
| Satış sayfası | L | Satılıyorsa: `landing-de-venta` | |
| Teslim | FİNAL | Son dosyanın nerede olduğu, müşterinin onu nasıl aldığı, oturum kapalıyken denenmiş link | `herramientas/entrega.md` |

## Metin nasıl yazılır

- `trabajos/<libro>/texto/` içinde **bölüm başına bir `.md`**, yanında megaprompt. Her sayfa ya da bölüm kendi başına anlam taşır; bölüm başına tek fikir.
- **Hitap:** karttaki ya da pazarınki (Türkçede “siz” ya da “sen”). Asla karışık değil.
- **Doğrulanan, kaynağı ve tarihiyle.** Üçüncü tarafların araçları, uygulamaları, planları ve fiyatları değişir: yazdığınız gün resmi sitesinden kontrol edin ve tarihi not edin. Birkaç ayda eskiyen şey öğretilmez.
- Kitabın içinde **fiyat ya da para birimli tutar yok** (eskirler), kitap bununla ilgili değilse.
- **Yasak:** megaprompt'un yasakladığı her şey (sağlık, para ya da beden konularında: tedaviler, kilo verme rakamları, garantili süreler). **Zorunlu:** megaprompt'un istediği her yerde uyarı notu.
- **Her bölüm PDF'ten önce megaprompt'a göre kontrol edilir:** yasak kelimeler, öteki hitap biçimi, vaat edilen sayılar aranır.

## PDF (tasarımcı olmadan)

1. Kitap için bir CSS ile Markdown → HTML (okunaklı yazı tipi, 11 ila 12 punto, geniş kenar boşlukları, paletteki başlıklar, prompt'lar ya da ipuçları için kutular).
2. Kapak kenardan kenara ilk sayfa olacak şekilde, tarayıcıyla başsız modda HTML → PDF (`chrome --headless --print-to-pdf`).
3. Sayfa numaralı içindekiler ve yer imleri. Sayfa numaraları hazırlarken eklenir, asla bir görsele “gömülmez”.
4. Kontrol: PDF açılıyor mu, her bölüm orada mı, toplam sayfa ve prompt sayısı kapağın söylediğiyle tutuyor mu.

`herramientas/armar_pdf.md` içinde, asistanın betiği klasörünüze yazabilmesi için adım adım anlatım ve temel CSS var (bilgisayarınızda zaten olanlar ve tarayıcıyla yaklaşık 60 satır Python).

## Hediyeyse (ücretsiz kaynak)

Aynı rota, daha kısa: 10 ila 20 sayfa, tek bir konu, tek bir sonuç (“… öncesinde kontrol edilecek 7 şeyin listesi”). P0, P2, PİLOT, P3, PDF, FİNAL. Teslim: e-posta isteyen bir formun arkasında PDF linki (e-posta aracınız bunu yapar) ya da doğrudan WhatsApp üzerinden.

## Baştan söylenecek süreler

- Kapağı ve PDF'iyle yaklaşık 60 sayfa metinli bir rehber: cevaplar hızlı gelirse asistanın bir günlük işi.
- Her sayfada bir çizimle: 2 ya da 3 gün ve yüzlerce görsel (her biri tam boyutta kontrol edilir).
- Darboğaz üretim değil, duraklardaki beklemedir: kısa kartlar, mesaj başına tek karar.

## Kaldığı yerden devam etmek

“[kitap] ile devam edelim” → `estado.md` dosyasını oku, tabloyu güncelle ve kartı gönder: ne yapıldı, hangi durak açık, neye ihtiyaç var.
