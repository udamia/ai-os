---
name: profesion-gastronomia
description: Bir restoranın, kafenin, fırının, catering firmasının ya da paket yemek işinin asistanıyla günlük işi: WhatsApp'tan rezervasyonlar ve siparişler, menü ve açıklamaları, tarif maliyetleri ve satış fiyatı, tedarikçilere siparişler, haftalık menü, etkinlik ve catering teklifleri, yorumlar, mutfaktan çıkanların fotoğraflarıyla içerik. Meslek yeme içme olduğunda empezar tarafından devreye sokulur.
---

# Yeme içme: menü maliyetlendirildiğinde ve WhatsApp kendi kendine cevap verdiğinde rakamlar tutar

Yeme içmede marjlar küçük, sorular çoktur. Asistan tarifleri maliyetlendirir, menüyü yazar, rezervasyonlara ve siparişlere cevap verir, etkinlik teklifleri hazırlar ve zaten pişirdiklerinizden size içerik çıkarır.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- İşletme türü (salon, paket servis, haftalık yemek, siparişe pasta, catering), mutfak ve çalışma saatleri.
- Fiyatlarıyla menü ya da ürünler ve en çok satan 5 yemek.
- Tarifleri maliyetlendirmek için ana malzemelerin maliyetleri (ya da son alım).
- Paket servis: bölgeler, ücret, kullandığınız platformlar (Yemeksepeti, Getir, Trendyol Yemek…), teslim süresi.
- Rezervasyonlar: nasıl aldığınız, kaç kişinin gelmediği, gruplardan kapora isteyip istemediğiniz.
- Etkinlikler ya da siparişler: ne kadar önceden, neleri kapsadığı, kapora.

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Rezervasyonlar ve siparişler | `whatsapp/mis-respuestas.md`: saatler, menü, paket servis, onaylı rezervasyon |
| Bir tarifi maliyetlendirmek | 1. prompt: porsiyon başına maliyet, marjınızla önerilen fiyat, en çok ağırlığı olan malzeme |
| Menü | 2. prompt: iştah açan kısa açıklamalar, alerjenler, boş sıfatlar yok |
| Tedarikçilere sipariş | Haftanın listesinden tedarikçiye göre düzenlenmiş bir siparişe |
| Haftalık menü (paket yemek) | 3. prompt: dengeli, maliyetlendirilmiş, tekrarlanabilir |
| Etkinlik teklifi | `plantillas/presupuesto.md` + 4. prompt |
| Yorumlar | `plantillas/resenas.md`: hepsi 48 saat içinde cevaplanır, kötüler sakin bir şekilde |
| İçerik | 5. prompt: mutfaktan çıkanlar, telefonla çekilmiş |
| Etkinlik kaporaları ve ödemeleri | `cobros.csv` |

## Hazır prompt'lar

**1 · Tarif maliyeti ve satış fiyatı**
> Bu tarifi maliyetlendir: [malzemeler, miktarları ve her birinin alış fiyatıyla, N porsiyon çıkıyor]. Bana şunları ver: porsiyon başına maliyet, [mevcut fiyat]tan satarsam malzeme maliyetinin yüzdesi, %[30] malzeme maliyeti için önerilen fiyat ve maliyette en çok ağırlığı olan malzeme. Basit bir tablo. Bir fiyat eksikse [köşeli parantez] içinde bırak.

**2 · İştah açan bir menü**
> [yemek] için menü açıklamasını yaz: 2 satır, neler içerdiği ve nasıl yapıldığı, boş sıfatlar yok (“nefis”), onu farklı kılan ayrıntıyla. Alerjenleri ve [vejetaryen/glütensiz] olup olmadığını işaretle. Paket servis uygulaması için kısa bir sürüm.

**3 · Haftalık paket yemek menüsü**
> Bu haftanın paket yemek menüsünü hazırla: günde [N] seçenek, [kısıtlamalar: glütensiz, vejetaryen], zaten yaptığım yemekleri [liste] ve haftada 2 yeni yemeği kullanarak. Her yemek için: benim fiyatlarımla porsiyon başına yaklaşık maliyet, marjımla satış fiyatı ve tedarikçiye göre gruplanmış alışveriş listesi. [kişi] ile [saat] içinde pişirilebilir olmalı.

**4 · Catering ya da etkinlik teklifi**
> [etkinlik: tür, kişi sayısı, tarih, mekân, saat] için teklifi hazırla: aşamalara göre önerilen menü (karşılama, ana yemek, tatlı, içecekler), neler dahil (servis takımları, personel, ulaşım, kurulum) ve neler değil, marjımla kişi başı fiyat ve toplam, karttaki kapora ve koşullar, misafir sayısı değişirse ne olur. Tek sayfa, açık dil.

**5 · Mutfaktan içerik**
> Bu haftanın yemekleriyle [liste] bana 4 paylaşım ver: birinin hazırlanışı (15 sn'lik kısa video, neyin çekileceği), bitmiş yemek ve onu neden böyle yaptığımızın hikâyesi, müşterilere bir soru (hangisini tercih ediyorlar) ve işe yarar bir ipucu (nasıl saklanır, neyle eşleşir). Her biri 3 ila 5 satır metin, önce kanca, fiyat yok.

**6 · Kötü bir yoruma cevap**
> Bu yoruma [adı olmadan yapıştırın] 4 satırlık herkese açık cevabı yaz: söylediği için teşekkür, somut noktayı mazeretsiz kabul, ne yaptığımız ya da ne yapacağımız, özelden devam etmeye davet. Sakin, tartışma yok.

## Tipik mesajlar

- **Rezervasyon:** “Merhaba! Evet, [gün] saat [saat]'te [N] kişilik masamız var. [ad] adına ayırıyorum. [N] kişiden büyük gruplardan [tutar] kapora alıyoruz. Masayı rezervasyon saatinden sonra [15 dk] tutuyoruz.”
- **Paket servis siparişi:** “Merhaba! Menümüz burada: [link ya da kısa liste]. [bölgeler]e [ücret] karşılığında teslim ediyoruz, [süre] sürüyor. Size ne gönderelim?”
- **Sipariş onayı:** “Tamamdır: [sipariş], toplam [tutar], ödeme [yöntem] ile. [süre] içinde [adres]e yola çıkıyor.”
- **Siparişe özel:** “Evet, [tarih] için yapabiliriz. [N] kişilik [ürün] [fiyat]. [tarih] tarihinden önce [tutar] kaporayla onaylıyoruz. Sizin için hazırlayalım mı?”
- **Kapalı:** “Şu anda kapalıyız ([saatler]). Siparişinizi ya da rezervasyonunuzu bırakın, açılır açılmaz teyit edelim.”

## Asla yapılmayanlar

- **Alerjenler ve malzemeler:** gerçek tarifte doğrulanmadıkça asla “X içermez” denmez. Burada bir hata sağlık sorunudur.
- Fiyatlar yalnızca menüden ve karttan; kampanyalar maliyet göz önünde tutularak.
- Rezervasyonlar: bot rezervasyon talebini alır; salon dolmak üzereyse son onayı bir insan verir.
- Yorumlar: asla herkesin önünde tartışma, asla yorum uydurma, asla yorum için para teklif etme.
- İzinler, gıda denetimleri ve faturalar sizindir; yüklerseniz asistan son tarihleri hatırlatır.
- Salondaki müşterilerin izinsiz fotoğrafları: hayır.

## Bu hafta

En çok satan 5 yemeğinizi 1. prompt ile maliyetlendirin. Neredeyse her zaman marj bırakmayan bir tane vardır.
