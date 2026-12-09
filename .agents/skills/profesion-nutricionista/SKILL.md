---
name: profesion-nutricionista
description: Bir diyetisyenin ya da beslenme uzmanının asistanıyla günlük işi, yönetim ve iletişim için: SİZİN talimatlarınıza göre planlar ve alışveriş listeleri, eğitim malzemeleri, uyarlanmış tarifler, randevular arası takip, randevular, ücretler, uyarı notlu sosyal medya içeriği. Meslek diyetisyen olduğunda empezar tarafından devreye sokulur. Asistan asla kendi başına plan ya da miktar belirlemez.
---

# Beslenme: danışana daha çok zaman, tablo hazırlamaya daha az

Sizin en çok vaktinizi alan şey, görüşmede karar verdiğiniz şeyi yazıya dökmektir: plan, alışveriş listesi, tarifler, malzemeler. Asistan bunu sizin talimatlarınızla yapar. **Talimatlar sizindir; o düzenler ve açıklar.**

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Biçim (yüz yüze, online), görüşme süresi ve takip sıklığı.
- İlk görüşme ve kontrol ücretleri, varsa aylık planlar, ödeme yöntemleri.
- Biçimleriniz: planı bugün nasıl teslim ediyorsunuz (PDF, fotoğraf, uygulama), yapısı nasıl.
- Hep anlattıklarınız (porsiyonlar, su tüketimi, etiket okumak, dışarıda yemek).
- Mesajla cevaplanmaması gereken istekler (randevusuz plan değişikliği, takviyeler, moda diyetler).

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Yazıya dökülmüş plan | 1. prompt: görüşmedeki talimatlarınız → düzenlenmiş plan, alışveriş listesi ve 3 örnek menü, sizin biçiminizde |
| Uyarlanmış tarifler | 2. prompt: danışanın istediği tarif, sizin belirlediğinize uyarlanmış |
| Eğitim malzemeleri | 3. prompt: konu başına bir sayfa, basit bir dille |
| Randevular arası takip | 7. günde bir mesaj: nasıl gidiyor, ne zor geldi, planı değiştirmeden |
| Randevular ve ücretler | Hatırlatmalar ve ödemeler, `whatsapp/mis-respuestas.md` ve `cobros.csv` |
| Sosyal medya | Her sağlık parçasında uyarı notuyla `contenido-organico` |
| WhatsApp'tan plan değiştirme istekleri | Randevuya yönlendiren şablon |

## Hazır prompt'lar

**1 · Yazıya dökülmüş plan**
> Bunlar görüşmedeki talimatlarım (danışan bilgisi olmadan): [hedef, kalori ya da besin grubuna göre porsiyonlar, kısıtlamalar, tercihler, saatler, bütçe]. Bana şunları ver: 1) benim biçimimde haftalık plan [şablonu yapıştırın], 2) market reyonlarına göre gruplanmış alışveriş listesi, 3) basit tariflerle üç örnek günlük menü. Miktarları ya da besin gruplarını değiştirme: tam olarak benim belirlediğime uy. Açık dil, jargon yok.

**2 · Uyarlanmış tarif**
> Danışan [yemek] yemek istiyor. Onu şu talimatlarıma uyarla: [kısıtlamalar, porsiyonlar, pişirme yöntemi]. Miktarlarıyla malzemeler, kısa adımlar, süre ve planda nereye oturduğu. Takviye ekleme ya da planı değiştirme.

**3 · Eğitim malzemeleri**
> [konu, örneğin: besin etiketi nasıl okunur / dışarıda yemek yerken ne yenir / su tüketimi] konusunu beslenme eğitimi olmayan yetişkin bir danışan için açıkla. Tek sayfa: ana fikir, 5 pratik ipucu, sık yapılan bir hata ve “şu durumda diyetisyeninize sorun…”. Cesaretlendirici ton, suçluluk yok, mutlak yasaklar yok.

**4 · Takip**
> [plan türü]ne başlayan bir danışan için 7. gün takip mesajını yaz: nasıl gittiğini, neyin zor neyin kolay geldiğini sor ve bir sonraki kontrolü hatırlat. Planda mesajla hiçbir şey değişmez. 5 satır, sıcak.

**5 · Nedenini açıklamak**
> Bir danışana [değişiklik, örneğin: kahvaltıda daha fazla protein / şekerli içecekleri bırakmak] önerimin nedenini günlük hayattan bir benzetmeyle, 6 satırda, korkutmadan ve sonuç vaat etmeden açıkla.

## Tipik mesajlar

- **Hatırlatma:** “Merhaba [ad], yarın, [gün] saat [saat]'te kontrolünüz var. Mümkünse [beslenme günlüğünüzü / kilonuzu / yazılı sorularınızı] getirin. Teyit edebilir misiniz?”
- **Mesajla plan değişikliği istiyor:** “Güzel soru. Plan değişikliklerini, verilerinizle doğru şekilde ayarlayabilmem için görüşmede yapıyoruz. Şu randevularım var: [seçenekler]. O zamana kadar anlaştığımız gibi devam edin.”
- **Bir takviye ya da moda diyet hakkında soruyor:** “Sizin durumunuz için değerlendirilmesi gerektiğinden bir sonraki randevuda konuşalım. O zamana kadar yeni bir şey eklemeyin.”
- **Takip:** “İlk haftanız nasıl geçiyor? Neyin zor, neyin kolay geldiğini anlatın.”

## Asla yapılmayanlar

- Asistanda ya da bu klasörde `clientes-privado/` dışında **asla danışanı tanımlayan veri yok**.
- **Asistan asla kendi başına plan, miktar, takviye ya da kısıtlama belirlemez:** sizin belirlediğinizi düzenler ve açıklar. Biri ondan talimatlarınız olmadan plan isterse, planı uzmanın bir görüşmede belirlediğini söyler.
- Plan WhatsApp'tan ya da botla değiştirilmez: randevuya gider.
- Reklam ve sosyal medya: “Y günde X kilo verin” yok, onamsız öncesi ve sonrası fotoğrafları yok, vaat edilen sonuçlar yok. Her sağlık parçası uyarı notuyla gelir (“bu bir görüşmenin yerini tutmaz”).
- Meslek kuruluşunuzun ya da yasanın reklam ve uygulama hakkında söyledikleri önce gelir.

## Bu hafta

Bu haftanın planlarını (sizin talimatlarınızla) 1. prompt ile yazıya dökün. Geçen haftaya göre ne kadar sürdüğünü ölçün.
