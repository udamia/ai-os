# Yapay zekâyla bir öğleden sonrada kurulan satış sayfanız

Ne yaptığınızı, kimin için yaptığınızı, size neden güvenilmesi gerektiğini ve sizinle nasıl iletişime geçileceğini anlatan tek bir sayfa. Kod yok: asistanınız onu işletme kartınızdan doldurur, siz telefonunuzda bakarsınız ve bir klasörü sürükleyerek ücretsiz yayımlarsınız.

## Burada neler var

| Dosya | Ne işe yarar |
|---|---|
| `plantilla.html` | İşe yarayan satış yapısıyla boş sayfa: vaat, sorun, çözüm, kanıt, teklif, garanti, düğme. Asistan `{{alanları}}` doldurur |
| `publicar.md` | Üç seçenekle, adım adım ücretsiz nasıl yükleneceği |
| `../herramientas/revisar_landing.py` | Yayımlamadan önceki kontrol: doldurulmamış alan kalmaması, düğmelerin bir yere gitmesi, WhatsApp linkinin doğru yazılması |

## 4 adım

### 1 · İsteyin (10 dakika)

Asistanınıza: **“Satış sayfamı kur”** (`landing-de-venta` Skill'i). Size 5 soru sorar (kime sesleniyorsunuz, onların hangi sorununu çözüyorsunuz, satmak istediğiniz ana hizmet ne, elinizde hangi kanıtlar var, hangi garantiyi veriyorsunuz) ve sayfayı işletme kartınızdaki bilgilerle `trabajos/landing/index.html` içine yazar.

### 2 · Telefonunuzda bakın (10 dakika)

Asistan size her bölümün ekran görüntüsünü bırakır. “Gerçekte” görmek isterseniz: bilgisayarınızda `trabajos/landing/index.html` dosyasını çift tıklayarak açın ya da taslak olarak yayımlayın (Netlify Drop ile 4. adım 1 dakika sürer) ve telefonunuzdan açın. Müşterilerinizin neredeyse hepsi onu telefonda görecek: değerlendirmeyi orada yapın.

Neyi değiştireceğini blok numarasıyla söyleyin: “B2 daha kısa”, “B5'ten ikinci yorumu çıkar”. Beğenene kadar tekrarlayın.

### 3 · Onu yazmamış birine inceletin (5 dakika)

“Satış sayfasına denetçiyi çalıştır” → `revisor-de-landing` alt ajanı `herramientas/revisar_landing.py` dosyasını çalıştırır ve sayfaya akıl süzgecinden bakar: net bir vaat, uydurma hiçbir şey, tek bir eylem düğmesi, yalnızca işletme kartından gelen fiyatlar. GEÇTİ ya da KALDI sonucunu listeyle birlikte verir. Yalnızca GEÇTİ ile yayımlanır.

### 4 · Ücretsiz yayımlayın (10 dakika)

`publicar.md`. En kolayı: **Netlify Drop**; klasörü sürüklersiniz ve bir dakikada asma kilitli (https) herkese açık bir adresiniz olur. Sonra isterseniz kendi alan adınız.

## Sayfada olanlar ve olmayanlar

**Olanlar:** somut bir şey vaat eden bir başlık, çözdüğünüz sorun müşterilerinizin kelimeleriyle, onu 3 adımda nasıl çözdüğünüz, kanıt (izinli gerçek müşteri yorumları, yapılmış işler, yıllar, gerçekse müşteri sayısı), teklif (neleri kapsadığı, başlangıç fiyatı ya da “ücretsiz teklif”), garanti ya da taahhüt, işletme kartınızdan sık sorulan sorular ve en üstte, ortada ve sonda tekrarlanan **WhatsApp'ınıza giden bir düğme**.

**Olmayanlar:** sahte sayaçlar, “sadece 3 kontenjan kaldı”, uydurma yorumlar, hiç çıkmadığınız medya kuruluşlarının logoları, işletme kartında olmayan fiyatlar, tutamayacağınız sonuç vaatleri. Henüz müşteri yorumunuz yoksa bölümde “Benimle çalışmış olanlar ne diyor” yazar, ilk üç yorum için yer ayrılır ve o zamana kadar gizli kalır.

## Her adımın videoları (sonra çekilecek)

- 📹 **“Sayfanızı isteyin”** (45 sn): asistanla sohbet, 5 soru, ortaya çıkan dosya. *[yer tutucu]*
- 📹 **“Bakın ve bloklara göre düzeltin”** (45 sn): HTML'yi açmak, telefondaki görünüm, “B3 daha kısa”. *[yer tutucu]*
- 📹 **“Bir dakikada yayımlayın”** (60 sn): Netlify Drop, klasörü sürüklemek, link, telefonda denemek. *[yer tutucu]*
- 📹 **“Kendi alan adınız”** (60 sn): alan adını satın almak, iki DNS kaydı, beklemek. *[yer tutucu]*

## Çalışmaya başladıktan sonra

- Her değişiklik: “satış sayfasında X'in fiyatını değiştir” → asistan HTML'yi düzenler, denetçiyi çalıştırır ve klasörü yeniden sürüklemenizi söyler (ya da depoyla GitHub Pages kullanıyorsanız kendisi yapar).
- İşe yarayıp yaramadığını anlamak için: WhatsApp'tan kaç kişinin “sayfanızı gördüm” diye yazdığı. Bunu “landing” notuyla `clientes-privado/seguimiento.csv` dosyasına ekleyin. Bir ay sonra “kaç kişi sayfadan geldi?” diye sorun.
- Reklam: reklama para vermeden önce ihtiyacınız olan şey böyle bir sayfadır. Reklam açmadan önce asistana “satış sayfasını reklam için incele” deyin (`evaluar-landing` Skill'i): reklam platformlarının reddettiği şeyleri kontrol eder.
