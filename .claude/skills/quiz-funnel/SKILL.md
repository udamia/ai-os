---
name: quiz-funnel
description: Bir satış testi (teşhis koyan ve teklifinizle biten 15 ila 25 ekran) ya da bir eleme testi (8 ila 12 soru, ardından sayfa) kurar; ekran senaryosu, görseller, uyumlu teklif ve aşama aşama ölçümle. Biri “bir test kur”, “sayfam için bir test”, “bunu teste çevir”, “insanlar testte nerede bırakıyor”, “testi ölç” dediğinde kullan. Önce basit bir sayfayla doğrulayın; test katlar, kurtarmaz.
---

# Test hunisi (quiz funnel)

Müşterinin sorununa “teşhis konabiliyorsa” (cildiniz hangi tip?, bilgisayarda sizi ne geri tutuyor?, size hangi plan uyar?), ürün testin içinde açıklanıyorsa ve fiyat düşükse bir test bir sayfadan daha iyi dönüştürür. Bu üçü yoksa sorulu bir sayfadır ve `landing-de-venta` daha iyi seçimdir.

## İki mimari

| Yöntem | Ne zaman | Ekranlar |
|---|---|---|
| **1 · Test satar** | Testin içinde açıklanır ve fiyat düşüktür | 15 ila 25, doğrudan teklife ve ödeme ya da WhatsApp düğmesine |
| **2 · Test eler** | Kişiye özel hizmet, yüksek fiyat, bir görüşme gerekir | 8 ila 12 soru, ardından sonuçla bir sayfa ya da WhatsApp |

Varsayılan: dijital ya da standart bir şey satıyorsanız 1; profesyonel bir hizmet satıyorsanız 2.

## Duraklar

| 🛑 | Ne onaylanır | Ne gönderilir |
|---|---|---|
| Q0 💲 | Teklif brief'i: ne, kime, fiyat, neyin vaat EDİLMEDİĞİ, ses | Mesajda brief (`brief-angulo-oferta`) |
| Q1 | Müşterinin sesiyle açı ve alanınızda zaten işe yarayan bir testin çözümlemesi | 5 satır ve dosya |
| Q2 | Metin olarak ekran senaryosu | `trabajos/<quiz>/guion.md` |
| Q3 | Telefon genişliğinde, bölümlere göre görülen ekranlar | Ekran görüntüleri ya da PDF |
| Q4 | Seçeneklerin görselleri: önce örnek olarak bir tane, sonra hepsi | Görsel ve sayfa |
| Q5 💲 | Ödemeyle uyumlu teklif: adlar, bonuslar, garanti ve fiyat testte ve ödeme ekranında aynı | Kısa tablo |
| Q6 | Baştan sona deneme | 🟢 ve 🔴 içeren rapor |
| Q7 | Yayımlamak | Açık bir talimatla |

## Senaryonun yedi bölümü (ekran sayısı değil, sıra belirleyicidir)

1. **Giriş:** reklamın vaadi 1. ekranda tekrarlanır (“2 dakikada hangi … olduğunu öğrenin”). Bir “Başla” düğmesi.
2. **Bölümlendirme:** kim olduklarıyla ilgili 1 ila 3 soru (yaş, durum, meslek). Ekran başına tek zihinsel soru, en fazla 6 seçenek, her seçenekte tek başına anlam taşıyan bir görsel.
3. **Acılar:** başlarına neler geldiğine dair 3 ila 5 soru. Her 3 sorudan sonra kısa bir rahatlatma ekranı (“Merak etmeyin: buna böyle cevap verenlerin %70'i aynı yerde ve bir çözümü var”). Tıbbi ya da kişisel hiçbir şeyi asla gerçek bir teşhis gibi söyleme.
4. **Arzu:** nereye varmak istediklerine dair 1 ya da 2 soru.
5. **Otorite ve kanıt:** yalnızca doğrulanabilir yeterliliklerle ve izinli gerçek müşteri yorumlarıyla. Bunlar yoksa çıkarılır.
6. **Yükleme ve teşhis:** “cevaplarınızı bir araya getiriyoruz” ekranı (asla “analiz ediyoruz” değil: klinik bir analiz değildir) ve kendi adı olan sonuç (“Profiliniz: teknolojide takılan düzenli kişi”), cevaplarından çıktığı açıklanarak.
7. **Teklif:** neleri kapsadığı, hangi profil için olduğu, ödeme ekranınızdan okunan fiyat (elle yazılmış değil), garanti, tek bir düğme.

Metin: tek ve gerçek bir sosyal kanıt rakamı; otorite, teşhis ve fiyat ekranlarında emoji yok; tek bir hitap biçimi; dil gerektiriyorsa cevaba göre cinsiyet.

## Teknik taraf (çalışmasını sağlayan)

- Her ekranda tek bir ilerleme düğmesi. İki ilerleme yolu ekranların atlanmasına yol açar.
- Cevaplar tarayıcı oturumunda saklanır ve sonuç rastgele değil, onlardan hesaplanır.
- **Fiyat ödeme sayfasından okunur**, teste yazılmaz: böylece tek bir yerde değişir.
- Reklam parametreleri (nereden geldikleri) son düğmeye taşınır: bu olmadan hangi reklamın sattığını bilemezsiniz.
- Seçenek görselleri: metin ya da arayüz olmayan, tek başına anlam taşıyan fotoğraflar, testin barındırıldığı yere yüklenmiş, asla başka bir siteden linklenmemiş.
- Bir test aracıyla kuruyorsanız (kod gerektirmeyen birkaç tane var) onun oluşturucusunu izleyin; asistan HTML olarak kuruyorsa ekran başına bir dosya ve her yolu gezen otomatik bir deneme.

## Q6 · Yayımlamadan önce deneme

- Testin tamamını telefonda 3 farklı yoldan gezin: hata yok, ölü düğme yok, sonuç cevaplarla değişiyor.
- Fiyat ekranı: doğru rakam ve ülkenin para biriminde; alanlarda Türkçe karakterli ve tırnak işaretli bir adla; geri gitmek ve yeniden yüklemek hiçbir şeyi bozmuyor.
- Baştan sona gerçek bir deneme satın alımı ya da gönderimi (kendi kartınızla ya da %100'lük bir kuponla).

## Ölçmek ve yinelemek (neredeyse kimsenin yapmadığı)

| Aşama | Yaklaşık hedef |
|---|---|
| Gelir → başlar | ≥ %60 |
| Testi tamamlar | ≥ %50 |
| E-postasını bırakır (istenirse) | Bitirenlerin ≥ %40'ı |
| Sonuç → ödeme düğmesi | ≥ %25 |
| Ödeme → satın alma | ≥ %10 |

Karar kuralları, sırasıyla: tamamlamayı değil, ziyaret başına satışı iyileştirin · 1. ekranda kayıp → 1. ekranı yeniden yazın · ortada kayıp → o soru gereksiz · yüksek tamamlama ve düşük satış → teşhis ve teklif · e-postadan satın almaya %3'ün altı → trafik değil, teklif. **Deneme başına tek değişken**, `trabajos/<quiz>/pruebas.csv` içine not edilir (tarih, A ne, B ne, metrik, sonuç, karar). Bir şeye dokunmadan önce 2 ya da 3 günlük trafik bekleyin.
