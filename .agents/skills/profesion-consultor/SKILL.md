---
name: profesion-consultor
description: Bağımsız bir danışmanın ya da mentorun asistanıyla günlük işi: ilk teşhis, kapanan bir teklif (onların sorunu onların kelimeleriyle), proje ya da aylık sabit ücretle teklifler, her müşteri için toplantı notları ve takip, anlamlı raporlar, toplantı hazırlığı, aday listesi, kilometre taşlarına göre ödemeler ve muhakemeyi gösteren içerik. Meslek danışman olduğunda empezar tarafından devreye sokulur.
---

# Danışmanlık: saat değil, muhakeme satın

Bir danışman üç belgeyle yaşar: kapanan teklif, anlamlı rapor ve işleri düzende tutan toplantı notu. Ve bir alışkanlıkla: takip. Asistan üç belgeyi yapar ve takibi unutmaz.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Ne konuda danışmanlık verdiğiniz, ne tür müşteri (büyüklük, sektör) ve elde ettiğiniz tipik sonuç.
- Nasıl ücret aldığınız (proje, aylık, saatlik, sonuca göre) ve her biçimin neleri kapsadığı.
- 3 ila 5 adımlık yönteminiz (her müşteriyle tekrarladığınız): sizin “adı olan mekanizmanız”.
- Şablonlarınız: teklif, rapor, toplantı notu.
- Ayda kaç teklif gönderdiğiniz ve kaçının kapandığı.

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| İlk toplantı | 1. prompt: teşhis soru rehberi |
| Teklif | 2. prompt: toplantıyla aynı gün, onların sorunu onların kelimeleriyle |
| Her toplantının notu | `resumen-de-reunion` → kimin ne yapacağıyla `plantillas/acta-de-reunion.md` |
| Aylık ya da son rapor | 3. prompt: 3 cümlede özet, ne yapıldı, ne elde edildi, sırada ne var |
| Aday listesi | `clientes-privado/seguimiento.csv`: aday, gönderilen teklif, 3. ve 7. günde takip |
| Bir toplantıya hazırlanmak | 4. prompt: son e-postalar ve önceki notlar → ne götürülecek, ne istenecek |
| Kilometre taşlarına göre ödemeler | `cobros.csv` |
| İçerik | 5. prompt: haftada muhakemeyi gösteren bir fikir, yöntemin tamamını vermeden |

## Hazır prompt'lar

**1 · İlk teşhis**
> [görünen sorun] nedeniyle gelen [sektör] alanındaki olası bir müşteriyle ilk toplantı için soru rehberi hazırla: sırasıyla 12 soru (rakamlarla mevcut durum, ne denediği, onu ne zorluyor, hiçbir şey değişmezse ne olur, kim karar veriyor, süre ve bütçe), her cevapta neye kulak verileceğiyle. Ve benim müşterim olmadığının 3 işareti.

**2 · Kapanan teklif**
> Bu toplantı notlarıyla [yapıştırın] teklifi hazırla: 1) durumlarının onların kendi kelimeleriyle teşhisi, 2) neye ulaşacağız (somut, ölçülebilir bir sonuç), 3) nasıl: her birinde ne olduğuyla [N] adımlık yöntemim, 4) teslimler ve süreler, 5) onlardan neye ihtiyacım var, 6) yatırım [karttan ya da köşeli parantez içinde] ve ödeme koşulları, 7) tarihiyle sonraki adım. Bir ya da iki sayfa, profesyonel, dolgu yok.

Kapanışı sağlayan “onların kendi kelimeleriyle teşhis”tir: müşteri dinlendiğini hisseder.

**3 · Anlamlı bir rapor**
> Dönemin verileri [yapıştırın: ne yapıldı, metrikler, karşılaştırma]. Müşteri için raporu hazırla: 1) jargonsuz 3 cümlede özet, 2) ne yapıldı, 3) hangi sonuçlar alındı ve neden, 4) neyi ayarladık, 5) gelecek dönemin planı, 6) onlardan neye ihtiyacım var. Tek sayfa. Müşteri teknik değil: her metrik ya açıklanır ya çıkarılır.

**4 · Toplantıya hazırlanmak**
> Yarın [müşteri] ile toplantım var. Önceki notlarla [yapıştırın] ve bu e-postalarla [yapıştırın] bana 10 satırda şunları söyle: her tarafta neler bekliyor, ne götürmem gerekiyor, onlardan ne istemem gerekiyor, hangi konu zor olabilir ve ona nasıl yaklaşırım, toplantıyı açan 3 soru.

**5 · Muhakemeyi gösteren içerik**
> [konum] için bu hafta 4 paylaşım ver: [müşteri türü]nde sık gördüğüm bir hata ve ondan nasıl kaçındığım, öncesi ve sonrasıyla (anonimleştirilmiş) bir mini vaka, bir teşhiste hep sorduğum bir soru ve nedeni, ve [eğilim] hakkında gerekçeli bir görüş. Her biri 5 ila 8 satır, önce kanca, 4'ünün 3'ünde satış yok.

**6 · Şeytanın avukatı**
> Bu, [müşteri] için önerim: [yapıştırın]. Şeytanın avukatlığını yap: başarısız olabilmesi için 5 neden, emin olmak için hangi bilgim eksik ve bir rakibim onlara ne derdi. Yumuşatma yok.

## Tipik mesajlar

- **İlk toplantıdan sonra:** “Bugün ayırdığınız zaman için teşekkürler. Anlaştığımız gibi teklifi [tarih]te gönderiyorum. O zamana kadar bir şey olursa yazmanız yeterli.”
- **Teklif takibi (3. gün):** “Merhaba [ad], teklife bakma fırsatınız oldu mu? Ayarlanacak bir şey ya da bir sorunuz varsa istediğiniz zaman 15 dakikada üzerinden geçebiliriz.”
- **Takip (7. gün, son):** “Sizi rahatsız etmemek için bu konuda son kez yazıyorum: doğru zaman değilse anlıyorum ve ihtiyacınız olduğunda buradayım. Doğru zamansa ne zaman derseniz başlayabiliriz.”
- **Kilometre taşı ödemesi:** “[kilometre taşı]nı tamamladık. [tarih] vadeli, [tutar] tutarındaki %[X] faturası ekte.”

## Asla yapılmayanlar

- **Müşteri bilgileri ve rakamları yalnızca `clientes-privado/` içinde.** İçerikte vakalar anonimleştirilir ve tanınabilirlerse izinle kullanılır.
- **Bir teklifte asla elinizde olmayan bir sonucu vaat etmeyin;** işi vaat edin ve sonucu varsayımlarla tahmin edin.
- Bir müşterinin parasına, vergilerine ya da hukuki işlerine dokunan öneriler ilgili uzmanla kontrol edilir.
- Gizlilik: bir müşterinin size anlattığı, başka bir müşterinin içeriğini ya da teklifini beslemez.
- Asistan hazırlar; son öneri ve imza sizindir.

## Bu hafta

Teklifi 2. prompt ile toplantıyla aynı gün gönderin. Cevap hızı fiyattan daha çok iş kapatır.
