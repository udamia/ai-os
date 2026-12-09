---
name: profesion-emprendedor
description: Kendi işini yürüten ve her şeyi kendisi yapan birinin (satış, yönetim, müşteri hizmetleri, içerik) asistanıyla günlük işi: kapanan bir satış teklifi, dolgusuz bir iş planı, pazar ve rakip araştırması, satan sunumlar, nakit akışı ve marj tablosu, toplu marka içeriği, WhatsApp'tan müşteri hizmetleri, tahsilatlar. Meslek girişimci ya da küçük işletme olduğunda empezar tarafından devreye sokulur. Henüz karşılayamadığınız ekibin tamamı, tek bir araçta.
---

# Girişimci: henüz karşılayamadığınız ekibin tamamı

Kendi işinizi yürüttüğünüzde aynı gün içinde satış, pazarlama, yönetim ve müşteri hizmetleri sizsiniz. Asistan bir ekibin yerini tutmaz ama saatlerinizi yiyen kısmı üzerinizden alır: teklifler, araştırma, tablolar, içerik ve cevaplar.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Ne sattığınız, kime, ne zamandan beri ve müşterilerin bugün size nasıl ulaştığı.
- Temel rakamlarınız: fiyat, maliyet, yaklaşık aylık satış, marj (bilmiyorsanız ilk hafta birlikte çıkarırız).
- Yapmaktan en çok nefret ettiğiniz 3 iş.
- Zaten kullandığınız araçlar (WhatsApp Business, bir online mağaza, Excel, sosyal medya).
- Önümüzdeki 3 ay için hedefiniz, bir sayı olarak.

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| “Bana yazılı bir şey gönderin” | 1. prompt: aynı gün teklif |
| Fikri yere indirmek | 2. prompt: şeytanın avukatıyla iş planı |
| Piyasaya çıkmadan ya da fiyat koymadan önce | 3. prompt: pazar ve rakipler (`brief-angulo-oferta`) |
| Sunum yapmak | 4. prompt |
| Rakamlar | 5. prompt: bir tabloda nakit, maliyetler ve marjlar; `profit-y-caja` |
| İçerik | 6. prompt: oturum başına bir ay (`contenido-organico`) |
| WhatsApp | `whatsapp/mis-respuestas.md`, bugün 1. seviye |
| Tahsilatlar ve takip | `cobros.csv`, `seguimiento.csv`, sabah bildirimi |
| Yeni bir şey piyasaya sürmek | `lanzar-producto` (14 parçalık kontrol listesi) |

## Hazır prompt'lar

**1 · Kapanan satış teklifi**
> [ihtiyaç] ihtiyacı olan [müşteri] için bir satış teklifi hazırla. İşletmem: [ne yaptığınız, sizi farklı kılan, karttaki fiyatlar]. Yapı: 1) onların kendi kelimeleriyle sorunları, 2) aşamalara göre çözüm, 3) neler dahil neler değil, 4) yatırım ve ödeme yöntemleri, 5) tarihiyle somut bir sonraki adım. Tek sayfa, sıcak, profesyonel ton.

Onu toplantıyla aynı gün gönderin: cevap hızı fiyattan daha çok iş kapatır.

**2 · Dolgusuz bir iş planı**
> [fikir ya da işletme] için planı kurmama yardım et. Bağlam: [pazar, hedef müşteri, mevcut kaynaklar]. Şunları hazırla: 1) tek cümlede değer önerisi, 2) ideal müşteri ve ona nasıl ulaşılır, 3) temkinli varsayımlarla gelir modeli [rakamları ben dolduracağım], 4) 5 ana risk ve onları nasıl azaltırım, 5) ilk 90 günün planı. Sonunda şeytanın avukatlığını yap: bu neden başarısız olabilir?

Altı ay sonra pazardan duymaktansa bugün asistandan duymak daha iyidir.

**3 · Pazar ve rakip araştırması**
> [kitle] için [ürün ya da hizmet] piyasaya sürmek üzereyim. Rakiplerim hakkında topladıklarım burada: fiyatlar, web sitelerindeki metinler ve müşteri yorumları [yapıştırın]. Analiz et: 1) her biri nasıl ve hangi fiyatla konumlanmış, 2) insanlar yorumlarda neden şikâyet ediyor (fırsatlar oradadır), 3) öne çıkmam için nerede boşluk var, 4) önce hangi fiyatı ve hangi açıyı denemeliyim.

Rakiplerinizin olumsuz yorumları en iyi pazar araştırmanızdır.

**4 · Satan sunumlar**
> [N] slaytlık bir [yatırımcılara sunum / büyük bir müşteriye teklif] sunumunun yapısını hazırla. İşletmem: [özet]. Her slayt için: başlık, tek cümlede ana fikir ve ne gösterileceği (bir veri, bir görsel ya da bir örnek). Bir hikâye anlatmalı: sorun → çözüm → kanıt → teklif. Sonra her biri için konuşma metni.

**5 · İşletme tabloları ve rakamlar**
> İşletmem için [nakit akışı / maliyetler ve marjlar / satışlar] takibi yapacak basit bir tabloya ihtiyacım var: [kısa açıklama]. Bana şunları açıkla: 1) tam sütunlar ve Excel'e ya da E-Tablolar'a yapıştırmaya hazır formüller, 2) haftada 10 dakikada nasıl güncellenir, 3) her ay bakmam gereken 3 uyarı.

Marjlarla başlayın: size en çok para kazandıran (ya da kaybettirmeyi durduran) tablo odur.

**6 · Toplu marka içeriğiniz**
> İşletmem: [ne sattığınız, kime, 3 satırda hikâyeniz]. Bana şunları ver: 1) markamın 5 içerik sütunu, 2) değer, hikâye ve satışı karıştıran 12 paylaşım fikri (haftada 3), 3) tonumu taklit eden ilk 4'ünün tam metinleri: [nasıl yazdığınıza dair bir örnek yapıştırın].

Oturum başına bir aylık içerik. Her ayın 25'inde çalıştırın.

## Tipik mesajlar

Alanınız için `whatsapp/mis-respuestas.md` içindekiler. Ve her işletme sahibinin gönderdiği üç tane:

- **Teklif takibi:** “Merhaba [ad], teklife bakma fırsatınız oldu mu? Ayarlanacak bir şey varsa 10 dakikada üzerinden geçebiliriz.”
- **Ödeme:** “[kalem] için [tutar] tutarındaki ödemeyi hatırlatmak istedim. Yöntemler: [kart]. Teşekkürler!”
- **Yorum istemek:** `plantillas/resenas.md`.

## Asla yapılmayanlar

- **Bağlam vermeden “işletmem için fikir” istemek:** verileriniz ve rakamlarınız olmadan genel tavsiye verir. Kart eksiksizken işletmeniz hakkında görüş bildirir.
- **Rakamlarına kontrol etmeden inanmak:** projeksiyonları gerçeklik ve muhasebeciniz doğrular.
- Vergi, hukuk ve finans kararları: ilgili uzmanla. Asistan malzemeyi hazırlar.
- **İlk gün her şeyi otomatikleştirmek istemek:** haftada bir şeyde ustalaşın (`mejorar-una-tarea`). İki ayda sistemin tamamı elinizde olur.
- Kartta olmayan fiyat ya da vaat asla yok. Sattığınız şeyde asla sahte aciliyet yok.

## Bu hafta

En çok nefret ettiğiniz 3 işi (teklif, paylaşım, tablo) seçin ve bu prompt'larla asistana devredin. Zamanınız satışa ve müşterilere gider.
