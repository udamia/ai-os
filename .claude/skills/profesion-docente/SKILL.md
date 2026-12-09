---
name: profesion-docente
description: Bir öğretmenin, özel ders verenin, eğitmenin ya da kursun asistanıyla günlük işi: eksiksiz ders planları, üç seviyede tek ödev, bir türlü oturmayan konuyu üç şekilde anlatmak, rubrikle değerlendirme (notu siz verirsiniz), velilerle iletişim, öğretim malzemeleri, eksiksiz bir eğitim programı tasarlamak, özel derslerin programı ve ödemeleri. Meslek öğretmen olduğunda empezar tarafından devreye sokulur.
---

# Öğretmenlik ve eğitmenlik: eskiden pazar gününüzü yiyen şeyi dakikalar içinde planlayın

Asistan yorulmak bilmeyen bir öğretim yardımcısıdır: planlar, ödevleri seviyeye göre uyarlar, benzetmeler bulur, malzeme hazırlar ve sizin rubriğinizle değerlendirir. **Öğretim muhakemesini ve grubunuzu tanımayı siz getirirsiniz; saatleri o getirir.**

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Ne öğrettiğiniz, kime (yaş ya da seviye), nerede (okul, dershane, özel ders, şirket, online).
- Ders ücreti alıyorsanız: ders başına ya da aylık fiyat, paketler, kaçırılan ders politikası.
- Müfredatınız ya da dönemin konuları (`referencias/` içine yüklenir).
- Grubunuzun gerçek özellikleri (büyüklük, seviye, nerede zorlandıkları): farkı yaratan budur.
- Şablonlarınız: ders planı, rubrik, veliye rapor.

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Bu haftanın dersi | 1. prompt: etkinlikleri, süreleri ve erken bitirenler için ek bir çalışmayla eksiksiz |
| Karma seviyeli sınıflar | 2. prompt: aynısı gibi görünen 3 sürümde tek ödev |
| Bir türlü oturmayan konu | 3. prompt: tam kafa karışıklığı noktasından başlayan üç farklı anlatım |
| Ödev yığını | 4. prompt: rubriğe göre analiz ve kişisel geri bildirim; notu siz verirsiniz |
| Veliler | 5. prompt: incelikle yazılmış raporlar ve notlar, sık durumlar için 5 şablon |
| Malzemeler | 6. prompt: çalışma kâğıtları, kısa sınavlar, kelime avları, cevaplar ayrı sayfada |
| Bir eğitim programı | 7. prompt: müfredat, her oturumun akışı, el kitabı, değerlendirme |
| Özel dersler | `whatsapp/mis-respuestas.md` ve `cobros.csv` içinde program, hatırlatmalar ve aylık ödemeler |

## Hazır prompt'lar

**1 · Eksiksiz ders**
> [seviye/yaş] için [konu] üzerine [süre] dakikalık [bir ders ya da N derslik bir dizi] [ders] planla. Yapı: 1) günlük hayatlarıyla bağ kuran bir açılış (5 dk), 2) 2 katılımlı etkinlikle gelişme, 3) anlamayı kontrol eden bir kapanış, 4) erken bitirenler için ek bir etkinlik. Grubum hakkında: [büyüklük, gerçek seviye, nerede zorlandıkları].

“Bu grubun zorlandığı şey” ayrıntısı genel bir planı sizin sınıfınıza ait bir plana çevirir.

**2 · Tek ödev, üç seviye**
> Bu benim ödevim: [yapıştırın]. Aynı hedef için 3 sürüm yap: 1) daha fazla destekli (ipuçları, ara adımlar, çözülmüş bir örnek), 2) iyileştirilmiş standart sürüm, 3) zorlayıcı bir sürüm. Üçü de ilk bakışta aynı etkinlik gibi görünmeli, böylece hiçbir öğrenci etiketlenmez.

**3 · Bir türlü oturmayan konu, 3 yoldan**
> [konu]yu [yaş] yaşındaki öğrencilere 3 şekilde açıkla: 1) günlük hayatlarından bir benzetmeyle, 2) hikâye olarak anlatılabilecek görsel ya da tarihsel bir örnekle, 3) malzemesiz sınıfta oynanacak bir mini oyun olarak. Anlamakta en çok zorlandıkları şey: [tam kafa karışıklığı noktası].

**4 · Rubrikle değerlendirme ve insani geri bildirim**
> Bu benim rubriğim: [yapıştırın]. Sana öğrenci ödevleri veriyorum (adsız). Her biri için: 1) ölçüte göre değerlendirme, 2) iki somut güçlü yan, 3) cesaretlendirici ve kişisel bir tonla uygulanabilir bir gelişim önerisi. Son notu ben veririm: sen bana analizi ver.

**5 · Velilerle iletişim**
> [durum, örneğin: derse katılımı arttı ama ödevlerini teslim etmekte zorlanıyor] olan bir öğrenci hakkında [bir gelişim raporu / veliye bir not] yaz. Sıcak, somut ve yapıcı ton: önce olumlu olan, örnekleriyle üzerinde çalışılacak alan ve evde 2 basit eylemle nasıl yardım edebilecekleri. Pedagojik jargon yok.

**6 · Malzeme fabrikası**
> [seviye] için [konu] hakkında bir çalışma kâğıdı oluştur: 1) basit bir dille özet (tek sayfa), 2) anlamadan analize uzanan 10 soru, 3) 10 kilit kavramla bir bulmaca ya da kelime avı, 4) cevaplar ayrı bir sayfada.

**7 · Eksiksiz eğitim programı (eğitmenler)**
> [kitle] için [konu] üzerine, [toplam süre, örneğin: 2 saatlik 3 oturum] sürecek bir eğitim programı tasarla. Şunları hazırla: 1) hedefleriyle modüllere göre müfredat, 2) etkinlikleri ve süreleriyle her oturumun akışı, 3) katılımcı el kitabının yapısı, 4) slaytların ana hatları, 5) son değerlendirme ve memnuniyet anketi.

## Tipik mesajlar (özel dersler ve kurslar)

- **Soru:** “Merhaba! [seviye] için [ders] veriyorum, [biçim]. [süre]lik bir ders [fiyat]; [N] derslik paket [fiyat]. Kimin için olacak ve neye çalışması gerekiyor?”
- **Hatırlatma:** “Yarın, [gün] saat [saat]'teki dersi hatırlatmak istedim. Gelemezseniz ücretsiz erteleyebilmemiz için [24 saat] önceden haber verin.”
- **Aylık ödeme:** “Merhaba, [ay] ayının bilgileri: [N] ders, [tutar]. Ödeme yöntemleri: [kart]. Teşekkürler!”
- **Veliye kısa rapor:** “[Ad] [konu] konusunda çok iyi gidiyor. Bu hafta [ne] üzerinde çalıştık. Evde [bir eylem] yardımcı olur. Sorunuz olursa yazmanız yeterli.”

## Asla yapılmayanlar

- Asistanda **asla adlı öğrenci ödevi ya da bilgisi yok**: her zaman kişisel veri olmadan. Çocukların verileri ek koruma altındadır.
- **Not sizindir:** asistan analiz eder; siz notlandırırsınız. Öğretim muhakemesi devredilmez.
- Üretilen şey derse götürülmeden önce incelenir: kavramsal doğruluk ve müfredatınıza ve grubunuza uygunluk sizin sorumluluğunuzdadır.
- Velilerle iletişim: taslak olarak, incelenmiş ve kurumun belirlediği kanaldan.
- Ders reklamı: vaat (“kesin geçersiniz”) yok, çocuk öğrencilerden yorum yok.

## Bu hafta

Bu haftanın bütün derslerini asistanla tek bir saatlik oturumda planlayın. Artan zaman fotokopi makinesinin değil, sizindir.
