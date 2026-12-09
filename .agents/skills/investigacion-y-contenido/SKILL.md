---
name: investigacion-y-contenido
description: Bir rehberin, kursun ya da kaynağın araştırması ve içeriği: incelenecek gerçek kitaplar ve kaynaklar, [D] ya da [Ç] işaretli kaynaklarla araştırma, ürünü tanımlayan “megaprompt” (ne satar ve ne satmaz, ne yasak, ne zorunlu, yapı, nasıl yazılır) ve 5 reklam metni. Biri “X'i araştır”, “megaprompt'u hazırla”, “X hakkında gerçek kitaplar bul”, “deneme sürümünü yaz”, “5 lansman metni” dediğinde kullan.
---

# Araştırma ve içerik

Ad ve açı (`ebook-de-cero` P1) ile yazılı metin arasında yer alır. Ürünün vaat ettiği şey buradan gelir: kısaltılmaz.

## Adım 0 · Var olanı oku

`trabajos/<producto>/00-brief.md`, P1 araştırması, varsa müşterinin sesi bankası (`brief-angulo-oferta`). Var olan gözden geçirilir, yeniden yapılmaz.

## Adım 1 · Gerçek kitaplar ve kaynaklar

- Bir uzmanın konu hakkında okuyacağı 3 ya da daha fazla kitap, kurs ya da kaynak: başlık, yazar, link ve **neden işe yaradığı**. `contenido/fuentes.md` içinde.
- Okurların övdüğü ve eleştirdiği: **3 yıldızlı yorumlar dürüst olanlardır**; alıcıların soruları (“X dahil mi?”) alıcının neyi aradığını söyler. İstedikleri ve kitapta olmayan şey bizimkinin içindekiler tablosudur.
- **Ücretsiz olan ve neden yetmediği:** konudaki en çok izlenen ücretsiz eğitim ve en çok beğenilen yorumları. İnsanların izledikten sonra hâlâ çözemedikleri şey (“bir türlü çalıştıramıyorum”), ürünün adım adım çözmesi gereken şeydir.
- **Kategorinin çapası** (bütün kitlenin bildiği kitap) çıkarsa yazmadan önce onu okuyun.
- Bir rakibin ürününü incelemek için satın almak, evet. **İçeriğini almak, asla.**

## Adım 2 · Kaynaklı içerik araştırması

`contenido/investigacion.md`:

- Ürünün her konusu için somut bilgilerle bir blok.
- **Her bilgi [D]** (doğrulanmış, okunduğu sayfanın URL'siyle) **ya da [Ç]** (çıkarım) **ile işaretli**. **Bir arama motorunun özeti kaynak değildir:** URL'yi bulmaya yardım eder; bilgi sayfada okunur ve sayısı ve birimiyle birebir kopyalanır.
- Bir bilgi bulunamazsa: “Eksik bilgi” ve neyin aranacağı. Asla uydurulmaz.
- Sonda: kaynaklar, **“Açık sorular”** (“eksik bilgiler” bir arada) ve **“Çürütülenler”** (doğru sanılan ama kaynakların yalanladığı şeyler: üründe yazılmaz).
- Yarısı okunmuş bir kaynak (ödeme duvarı, dökümü olmayan video) “kısmi” diye işaretlenir, asla okunmuş sayılmaz.
- Pazarın dilinde ve insanların kendi kelimeleriyle arayın; arama motorunun otomatik tamamlaması ve “diğer kullanıcılar şunları da sordu” bölümü kitlenin ne sorduğunu söyler: tekrar eden her soru aday bir bölümdür.
- **Üçüncü tarafların araçları, uygulamaları, planları ve fiyatları resmi sitesinden, tarihiyle doğrulanır.** Birkaç ayda eskiyen şey öğretilmez.
- Uydurulamayacak teknik içerik (tarifler, dozlar, kalıplar, mevzuat): nasıl yapılacağına dair kararı işletme sahibi yazılı olarak verir (zorunlu kaynak ya da sıkı kontrollü yapay zekâ, vaka vaka).

## Adım 3 · Megaprompt

`contenido/megaprompt.md`. Ürün sohbette yazılmaz: bu belge yanındayken yazılır. Bölümler, sırasıyla:

1. **Başlık:** ad, marka, sürüm ve tarih. Pazar ve hitap biçimi. Kitle.
2. **ROL:** kim yazıyor, kimin için, hangi tonda. Abartı yok, asla küçümseyici değil, kısa cümleler, jargon yok. Düşük fiyatlı, anlık bir satın almaysa: pahalı bir kursun mantığı yok (uzun yazar hikâyesi, derin itirazlar); anılan başarısız denemeler gündelik denemelerdir (“üç kez denedim ve yanlış çıktı”).
3. **NE SATAR (ve ne SATMAZ):** vaat ve **kendi adı olan** mekanizma (“kendi adı yoksa bir mekanizma değil, birbirinin yerine geçebilen bir vaattir”). Ve ücretsiz olanın neden yetmediği.
4. **YASAK:** girmeyen kelimeler ve vaatler. Sağlık, para ya da beden konularında: tedaviler, kilo verme rakamları, garantili süreler, ilaçlar, markalar.
5. **ZORUNLU:** uyarı notları ve bildirimler, her birinin gideceği sayfayla.
6. **YAPI:** kaç sayfa ve her birinin neleri kapsadığıyla bloklar. Bölüm başına tek fikir; her bölüm kendi başına anlam taşır. Sonuç vaatte zaten yüksektir: yapının oynattığı şey **zaman ve emektir** (günlere bölünmüş bir plan, kısa adımlar, hazır şablonlar).
7. **BONUSLAR** (en fazla 5): ücretsiz, pratik, her biri bir itiraza bağlı (“2. bonus ‘vaktim yok’ itirazına cevap verir”).
8. **ÜCRETLİ EKLER:** asla bonus değil; her biri aynı işin farklı bir boyutunu kapsar (daha fazla içerik, adım adım anlatım, sonucu gösteren). Fiyatlar burada değil, kartta.
9. **NASIL YAZILIR:** hitap biçimi, birimler, uzunluk, “14. sayfada gördüğümüz gibi” yok.
10. **Bitti demeden önce NELER KONTROL EDİLİR:** sayfanın ve reklamların vaat ettiği her şey içinde; sıfır yasak kelime; ilan edilen toplam kapsadıklarıyla tutuyor; olgu gibi söylenmiş sıfır [Ç] ya da çürütülmüş bilgi; **nişinden kaymamış** (“dijital ürün” biçimdir, niş değil: niş o değilken “girişimci”, “ölçeklenmek”, “guru” çıkıyorsa yeniden yazılır).

İşletme sahibinin fikri **düzenlenir, tamamlanır ve güçlendirilir**, yerine başkası konmaz.

## Adım 4 · 5 reklam metni

- Temel: alanınızda en uzun süredir reklam verenlerin metinleri: kazanan hangisi ve ne zamandan beri, hangi ikincil açıları sürdürüyor, bu hafta neyi deniyor, hangi sürtünmeye cevap veriyor (“nasıl ulaşıyor”, “… olursa işe yarar mı”). Fiyat içerenler yalnızca yapıları için incelenir: sizinkiler fiyatsız gider.
- 5 varyant, **her biri farklı bir açıyla**, ana metin, başlık ve açıklamayla, yapıştırmaya hazır. İlk satırda kanca, somut faydalar, net bir çağrı. En az biri ana sürtünmeyi ortadan kaldırır.
- `guiones-y-copys` G2 kuralları: fiyat yok, sorun genel olarak (asla kişi hakkında iddia değil), teslim doğal bir şey gibi anlatılır, aciliyet yalnızca gerçekse, tek bir hitap biçimi.

## 🛑 P2 · İçerik ve metin

Gösterilenler: 10 ila 15 satırda içindekiler, her bonus ve ek tek satırda, mod (deneme sürümü ya da tam), geçici satış biçimi, belge olarak 5 metin. İşletme sahibi içindekileri, bonusları ve metni düzeltir. Burada fiyat sorulmaz.

## Adım 5 · Deneme sürümü (yalnızca mod “ucuza denemek” ise)

- İşletme sahibinin daralttığı kapsam: ana ürün ve 1 ya da 2 bonus; gerisi ilk kazanandan sonra.
- Metin: `contenido/texto/` içinde megaprompt bloğu başına bir `.md`.
- Megaprompt'a göre kontrol, not edilmiş: sıfır yasak kelime, listeden sıfır vaat, gereken yerlerde uyarı notları, öteki hitap biçimine sıfır kayma (`contenido/` ile sınırlı arama).
- Basit PDF: `ebook-de-cero`, “PDF”.

## 🛑 P2B · Yazılmış metin

Sayımla bir satır (“14.500 kelime, 0 yasak kelime, 0 hitap değişikliği”) ve PDF.

## Kontrol listesi

- [ ] Yazmadan önce P0 ve P1 kapandı.
- [ ] Her bilgi kaynaklı ve [D] ya da [Ç] işaretli; eksik olan “Eksik bilgi”, kısmi olan “kısmi” diyor.
- [ ] Hiçbir bilgi yalnızca bir arama motorunun özetinden gelmiyor.
- [ ] 10 bölümlü, tek hitap biçimli, niş hassassa yasak listeli megaprompt.
- [ ] Ücretsiz bonuslar ve ücretli ekler ayrı tutulmuş; her bonus itirazıyla.
- [ ] Niş dışı jargon yok.
- [ ] 5 metin, her biri bir açıyla, fiyatsız.
- [ ] Vaat edilecek her şey içinde.
