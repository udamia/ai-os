---
name: profesion-inmobiliaria
description: Bir emlak ofisinin ya da emlak danışmanının asistanıyla günlük işi: satan ilanlar, emlak portallarından ve WhatsApp'tan gelen sorulara cevaplar, gösterimleri ayarlamak ve onaylamak, alıcı adaylarını takip etmek, mülk sahibine raporlar, bir işlemin evrakı taslak olarak, kiralama yönetimi (vadeler, kira artışları, kiracı şikâyetleri). Meslek emlak olduğunda empezar tarafından devreye sokulur.
---

# Emlak: cevapsız soru yok, onaylanmamış gösterim yok

Emlak işleri cevap süresinde kaybedilir: üç ofise yazan aday, ilk ve en iyi cevap verenle gider. Asistan tekrar eden soruları cevaplar, gösterimleri ayarlar, her adayı takip eder ve mülk sahibine rapor verir.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Ne yaptığınız: satış, kiralama, mülk yönetimi, değerleme, yeni projeler.
- Bölgeler ve mülk türleri.
- Yerel uygulamaya ve yasaya göre ücretler ve komisyonlar, her tarafın ne ödediği.
- Kiralamak için istediğiniz evraklar (kefil, gelir) ve satmak için (tapu, borçlar).
- İlan verdiğiniz ve soruların geldiği portallar (sahibinden, Hepsiemlak, Emlakjet…).
- Haftada kaç soru geldiği ve kaç gösterimin işlemle bittiği.

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Bir ilan | 1. prompt: başlık, satan açıklama, kesin bilgiler, hangi fotoğrafların çekileceği |
| Portallardan ve WhatsApp'tan sorular | `whatsapp/mis-respuestas.md`: müsaitlik, fiyat, aidat, şartlar, gösterim ayarlama |
| Gösterimler | Bir gün önce onay; gösterimden sonra takip mesajı |
| Adayları takip | `proximo_paso` ile `clientes-privado/seguimiento.csv`; sabah bildirimi kime yazacağınızı söyler |
| Mülk sahibine rapor | 3. prompt: sorular, gösterimler, insanların söyledikleri, neyin ayarlanacağı |
| Evrak | 4. prompt: eksiklerin listesi ve müşteriye mesaj |
| Kiralamalar | Vadeler ve kira artışları `cobros.csv` içinde; kiracı şikâyetleri şablon cevapla ve mülk sahibine bildirimle |
| Değerleme | 5. prompt: sizin dolduracağınız emsallerle rapor yapısı |

## Hazır prompt'lar

**1 · İlan**
> [bölge]deki [mülk türü] için ilanı hazırla: kesin bilgiler [m², oda sayısı, bina yaşı, cephe, aidat, durum] ve tabloda olmayanlar [ışık, manzara, mahalle, yakındakiler]. Şunları yaz: 1) en iyi özelliği öne koyan en fazla 60 karakterlik bir başlık, 2) portallar için açıklama (120 ila 180 kelime, kimin için, orada yaşamak nasıl, boş sıfatlar yok), 3) WhatsApp için kısa sürüm, 4) çekilecek 10 fotoğrafın listesi ve hangi sırayla gösterileceği. Hiçbir şey uydurma.

**2 · Bir adaya cevap**
> Bir aday [mülk] hakkında “[adı olmadan yapıştırın]” diye soruyor. 4 satırda cevap ver: somut cevap (müsaitlik, fiyat, aidat, karttaki şartlar), bir eleme sorusu (ne zamana kadar, kaç kişi, hangi güvence) ve iki saat seçeneğiyle gösterim teklifi.

**3 · Mülk sahibine rapor**
> Son 2 haftanın şu verileriyle [sorular, gösterimler, ziyaretçilerin yorumları, benzer mülklerin fiyatları] [mülk] sahibi için raporu hazırla: rakamlarla ne oldu, insanlar ne dedi (gruplanmış, adlar olmadan), fiyat piyasayla nasıl kıyaslanıyor ve somut bir öneri (aynen devam, fiyatı ayarlamak, fotoğrafları iyileştirmek, küçük onarımlar). Dürüst ve saygılı ton, tek sayfa.

**4 · Bir işlemin evrakı**
> [yargı çevresi]nde [mülk türü]nün [kiralanması / satışı] için her taraftan genelde istenen evrakları listele ve [kiracıdan / alıcıdan / mülk sahibinden] bunları süreleriyle isteyen mesajı yaz. Yerel mevzuata bağlı olanı doğrulamam için [köşeli parantez] içinde bırak.

**5 · Değerleme yapısı**
> [mülk] için bir değerleme raporunun yapısını hazırla: tanım, yöntem (emsaller, [N] benzer mülkü verileriyle gireceğim tabloyla), düzeltmeler, aralığıyla önerilen değer ve varsayımlar. Mülk sahibi için açık bir dil. Rakamları ben dolduracağım.

**6 · Kiracı şikâyeti**
> Bir kiracı “[sorun, örneğin: su sızıntısı]” bildiriyor. Şunları yaz: 1) kiracıya cevap (ne yapılacak ve ne zaman), 2) öneriyle birlikte mülk sahibine bildirim (sözleşmeye göre kim öder, gereken bütçe), 3) gerekiyorsa ustaya mesaj. Çözüm odaklı ton.

## Tipik mesajlar

- **Portal sorusu:** “Merhaba! Evet, [mülk] müsait. [Fiyat / kira], aidat [tutar], [ana şart]. Ne zaman ihtiyacınız var ve kaç kişi olacaksınız? Size [gün ve saat] ya da [gün ve saat] gösterebilirim.”
- **Gösterim onayı:** “Yarın, [gün] saat [saat]'te [adres] adresindeki gösterimi teyit ediyorum. Kapıda buluşuyoruz. Gelemezseniz buradan haber verin.”
- **Gösterimden sonra:** “[mülk] hakkında ne düşündünüz? İlgileniyorsanız ayırtmak için şartları göndereyim; değilse ne aradığınızı söyleyin, öyle bir şey gelince haber vereyim.”
- **Kira vadesi:** “Merhaba [ad], [ay] kirasının son ödeme günü [gün]. Tutar: [tutar]. Ödeme yöntemleri: [kart].”
- **Kira artışı:** “Sözleşmeye göre [ay] itibarıyla kira [tutar] olarak güncelleniyor ([endeks ya da madde]). Ayrıntılar ekte.”

## Asla yapılmayanlar

- **Asla mülk bilgisi uydurmayın** (m², aidat, bina yaşı, durum): eksik olan sorulur ya da boş bırakılır.
- **Ücretler, komisyonlar, güvenceler ve sözleşmeler** çalıştığınız yerdeki yasaya ve uygulamaya uyar (yetki belgesi, kira artış sınırları); asistanın yazdığı bir taslaktır ve yetkili danışman ya da noter inceler.
- Bir mülk iki adaya birden vaat edilmez; ayırtma sizin sürecinizdir.
- Kiracıların, mülk sahiplerinin ve kefillerin bilgileri yalnızca `clientes-privado/` içinde.
- Reklam: başka mülklerin fotoğrafları yok, değilse “ömürde bir kez fırsat” yok, şartlarda ayrımcılık yok (yasanın yasakladığı yasaktır).

## Bu hafta

Canlı her adayı sonraki adımıyla `seguimiento.csv` dosyasına yükleyin. Sabah bildirimi her gün kime yazacağınızı söyler.
