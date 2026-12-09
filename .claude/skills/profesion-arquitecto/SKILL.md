---
name: profesion-arquitecto
description: Bir mimarın, stüdyonun ya da müteahhidin asistanıyla günlük işi: proje açıklama raporları, iş kalemlerine göre metraj ve keşif, maddesi belirtilmiş imar mevzuatı, şantiyedeki zor e-posta (ek işler, gecikmeler), ilk görüşmeden ücret teklifine, şantiye takibi, her projenin içeriğe dönüşmesi. Meslek mimar ya da inşaat olduğunda empezar tarafından devreye sokulur. Teknik sorumluluk sizindir.
---

# Mimarlık ve inşaat: raporlara ve şantiye e-postalarına daha az, tasarıma daha çok zaman

Asistan kimsenin size keyif almayı öğretmediği kısımda parlar: proje açıklama raporları, keşifler, imar mevzuatı ve şantiyedeki zor iletişim. Siz ona teknik verileri verirsiniz, o size cilalamaya hazır belgeyi geri verir.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Ne yaptığınız (tasarım, şantiye şefliği, yapım, tadilat, iç mimarlık) ve hangi ölçekte.
- Nasıl ücret aldığınız (yapım bedelinin yüzdesi, m² başına, aşama başına, saat başına) ve her aşamanın neleri kapsadığı.
- Şehrinizin imar yönetmeliği ve mevzuatı (asistan maddelere atıf yapsın diye `referencias/` içine yüklenir).
- Şablonlarınız: en iyi proje açıklama raporunuz, metraj yapınız, ücret teklifiniz (anonimleştirilmiş, `referencias/` içine).
- Şantiyede iletmekte en çok zorlandığınız durumlar (ek işler, gecikmeler, müşteri değişiklikleri).

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Proje açıklama raporu | 1. prompt, referans olarak sizin şablonunuzla |
| Metraj ve keşif | 2. prompt: iş kalemlerine göre birimleriyle eksiksiz yapı; miktarları ve fiyatları siz doldurursunuz |
| İmar mevzuatı | 3. prompt: saniyeler içinde doğrulamak için madde numarası ve sayfayla |
| Zor e-posta | 4. prompt: profesyonel, empatik ve kararlı, WhatsApp için kısa bir sürümle |
| Yeni müşteri | 5. prompt: görüşme notlarından “neler dahil değil” bölümlü teklife |
| Şantiye takibi | Müşteriye haftalık rapor: ilerleme, sonraki adımlar, ondan ihtiyacınız olan kararlar, taslak olarak |
| Aşamalara göre ödemeler | Her hakediş ya da aşamayla `cobros.csv` |
| İçerik | 6. prompt: biten her proje bir aylık paylaşım (`contenido-organico`) |

## Hazır prompt'lar

**1 · Profesyonel proje açıklama raporu**
> [proje, örneğin: 180 m² iki katlı müstakil konut] için proje açıklama raporunu yaz. Teknik veriler: [konum, program, yapım sistemi, bitirme malzemeleri, tesisatlar, tasarım ölçütleri]. [belediye / müşteri / bir yarışma] için uygun, teknik ve profesyonel ama açık bir ton. Yapı: arazideki yerleşim, tasarım konsepti, malzemeler, tesisatlar. Teknik veri uydurma: eksik olanı [köşeli parantez] içinde bırak. Üslup örneği olarak benim şu raporumu kullan: [yapıştırın]

**2 · İş kalemlerine göre metraj ve keşif**
> [iş türü, örneğin: banyo ve mutfaklı 60 m²'lik bir ek bina] için iş kalemlerine göre metraj ve keşif yapısını ver. Bütün tipik iş kalemlerini ve pozları birimleriyle (m², m³, mtül, adet, götürü) dahil et. Miktarları [köşeli parantez] içinde bırak. Her iş kalemi için ara toplamlı bir tablo ve bir öngörülemeyen giderler kalemi. Sonda: bu tür işlerde genelde hangi kalemler unutulur?

Yalnızca o son liste bile günün parasını çıkarır.

**3 · Maddesi belirtilmiş imar mevzuatı**
> [şehir] imar yönetmeliğini yüklüyorum. [imar durumu] bölgesindeki [ölçüler] bir parsel için bana şunları söyle: taban alanı katsayısı (TAKS) ve kat alanı katsayısı (KAKS/emsal), en fazla yükseklik, zorunlu çekme mesafeleri, izin verilen kullanımlar ve otopark gereksinimleri. Her cevap madde numarası ve bulunduğu sayfayla.

Maddeyi belirtmek pazarlığa açık değildir: saniyeler içinde doğrulamanızı sağlar ve belediye karşısında sizi korur.

**4 · Şantiyedeki zor e-posta**
> [müşteri / yüklenici]ye [durum, örneğin: planlanmamış bir yapısal güçlendirme ek işi] hakkında bir e-posta yaz. Bağlam: [ne oldu, tutarlar, süreler]. Amaç: [olmasını istediğim şey]. Profesyonel ve empatik ama kararlı ton: aşırı özür dilemeden ve sonraki adımlar konusunda hiçbir şüphe bırakmadan. Bana WhatsApp için kısa bir sürüm de ver.

**5 · Görüşmeden teklife**
> Bunlar olası bir müşteriyle yaptığım görüşmenin notları: [yapıştırın]. Bir mesleki hizmet teklifi hazırla: 1) müşterinin ihtiyacı, kendi kelimeleriyle, 2) aşamalara göre kapsam, 3) neler dahil, neler değil, 4) ücretler ve ödeme koşulları [karttan ya da köşeli parantez içinde]. Sıcak, profesyonel ton, tek sayfa.

“Neler dahil değil” maddesi gelecekteki tartışmaların %80'inden sizi kurtarır.

**6 · İçeriğe dönüşen projeniz**
> Bu projeyi bitirdim: [kısa açıklama, zorluklar, çözümler, malzemeler]. Bana 3 Instagram paylaşımı ver: 1) projenin hikâyesi (sorun → çözüm), 2) basitçe açıklanmış teknik bir ayrıntı, 3) müşteriye odaklanan öncesi ve sonrası. Her biri bir açılış kancası, 5 ila 8 satır metin ve alana uygun hashtag'lerle. Fiyat yok.

**7 · Haftalık şantiye raporu**
> Bu haftanın notlarıyla [yapıştırın] müşteri için raporu hazırla: iş kalemlerine göre ilerleme (% olarak), yapılanlar, sıradakiler, son tarihiyle ondan ihtiyacım olan kararlar ve önerilen fotoğraflar. Açık ton, gereksiz jargon yok, tek sayfa.

## Tipik mesajlar

- **Yeni başvuru:** “Yazdığınız için teşekkürler. Size yol gösterebilmem için şunlara ihtiyacım var: [ne yapmak istediğiniz, nerede, yaklaşık alan, projeniz olup olmadığı, süre ve tahmini bütçe]. Bununla bir ziyaret ya da görüşme ayarlayabiliriz.”
- **Ziyaret:** “[gün] günü saat [saat]'te [adres] adresindeki ziyareti teyit ediyorum. Projeniz ya da fotoğraflarınız varsa önceden bana gönderin.”
- **Ek iş (WhatsApp):** “[ad], keşifte olmayan [durum] ortaya çıktı. Bunun anlamı [tutar ve gün]. Ayrıntıları e-postayla gönderiyorum; iş durmasın diye [tarih] tarihinden önce onayınıza ihtiyacım var.”
- **Hakediş:** “İlerleme ayrıntılarıyla birlikte [tutar] tutarındaki [n]. aşama hakedişi ekte. Son ödeme tarihi [tarih].”

## Asla yapılmayanlar

- **Teknik veri uydurmasına izin vermeyin:** ona ölçüleri, malzemeleri ve yapım sistemini verin ya da köşeli parantez bırakmasını isteyin.
- **“Hatırladığı” mevzuatı asla kullanmayın:** her zaman dosya olarak yüklenmiş, şehrinizin yürürlükteki yönetmeliği ve doğrulanmış atıf.
- Statik ve tesisat hesapları ilgili mühendislere aittir: asistan bir hesabın yerini tutmaz ya da proje imzalamaz.
- Zor e-postalar göndermeden önce iki kez okunur: asistan taslağı yazar, müşterinizle son tonu siz belirlersiniz.
- Müşterilerin projelerinin fotoğrafları izinleri olmadan sosyal medyada paylaşılmaz.

## Bu hafta

Stüdyodaki her metin belgesi (proje açıklama raporu, şantiye e-postası, teklif) asistanla başlar. Siz çizer ve karar verirsiniz; o ilk taslağı yazar.
