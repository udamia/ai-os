---
name: profesion-contador
description: Bir muhasebecinin ya da muhasebe bürosunun asistanıyla günlük işi: müşterilerden evrak istemek, vergileri sade bir dille açıklamak, sizin üslubunuzla aylık raporlar, mutabakatlar, kapanış kontrol listesi, yeni mevzuatı “her müşteriyle ne yapacağım”a çevirmek, ücret teklifleri ve tahsilatlar. Meslek muhasebeci olduğunda empezar tarafından devreye sokulur. Bu Skill'in yasakladıkları her istekten önce gelir.
---

# Muhasebeci: rakamları asistan çıkarır, muhakemeyi siz koyarsınız

Bir büroda en çok kazandıran üç kullanım: rakamları yorumlayıp raporu yazmak, listeler arasındaki farkları bulmak ve vergileri müşteriye insan diliyle anlatmak. Ağır işi asistan yapar; siz kontrol eder ve imzalarsınız.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Hizmet verdiğiniz müşteri türleri (şahıs işletmeleri ve serbest meslek sahipleri, çalışanı olan küçük işletmeler, esnaf, şirketler) ve her birinden kaç tane.
- Hangi hizmetleri aylık, hangilerini tek seferlik ücretlendirdiğiniz (bordro, mali tablolar, şirket kuruluşu, beyannameler).
- Asistanın size hatırlatmasını istediğiniz sabit aylık son tarihler (tarih vermeden: her ay ona verdiğiniz resmi vergi takviminden alır).
- Müşterilerin evraklarını size nasıl gönderdiği (WhatsApp, e-posta, ortak klasör) ve hangisinin hep geç geldiği.
- Kullandığınız resmi sistemler ve her gün kullandığınız kısaltmalar (GİB, e-Beyanname, e-Defter, SGK…), doğru yazsın diye.

## Günlük iş

| Görev | Asistan nasıl yapar | Neyle |
|---|---|---|
| Müşterilerden eksik evrak istemek | `clientes-privado/seguimiento.csv` dosyasını okur (“evrak eksik” durumu), müşteri başına eksiklerin listesi ve son tarihle bir hatırlatma hazırlar, taslak olarak | `agentes/06-vencimientos-de-clientes.md`, `tareas-programadas/papeles-pendientes.md` |
| Sabah bildirimi | Yüklediğiniz vergi takvimindeki son tarihler, bekleyen ücret tahsilatları, evrakı gelmeyen müşteriler | `manana` Skill'i |
| Bir müşteriye bir vergiyi açıklamak | Aşağıdaki 4. prompt, cevap karttaki tonla, taslak olarak | |
| Aylık rapor | Sizin örnek raporunuz + ayın verileri = sizin yapınızla rapor | 3. prompt |
| Mutabakat | İki liste, türe göre gruplanmış ve ara toplamlı farklar | 2. prompt |
| Ücret tahsilatı | Vadesinde tutar ve ödeme yöntemiyle nazik bir hatırlatma | `plantillas/tareas.md` (şablon) ve `cobros.csv` |
| Yeni müşteriye ücret teklifi | Karttaki hizmetlerinizle, neyin dahil olup neyin olmadığıyla `plantillas/presupuesto.md` (en çok tartışmayı önleyen budur) | `presupuesto-rapido` Skill'i |
| Yeni bir mevzuat | 7. prompt: ne değişiyor, hangi müşterileri etkiliyor, ne yapılacak ve ne zamana kadar, onlara söylenecek paragraf | |

## Hazır prompt'lar (kopyalayın, [köşeli parantez]leri değiştirin)

**1 · Bilançodan yönetim raporuna**
> Bir finansal analist gibi davran. Sana [şirket, sektör, büyüklük] için bilanço verilerini veriyorum. Likidite, borçluluk ve kârlılığı önceki dönemle karşılaştırarak hesapla ve yorumla. Yönetim kurulu için açık bir dille tek sayfalık bir rapor yaz: 1) bir paragrafta genel durum, 2) açıklamalarıyla üç uyarı, 3) iki somut öneri. Veriler: [rakamları yapıştırın ya da dosyayı yükleyin]

Her zaman “önceki dönemle karşılaştırarak” deyin: tek başına bir rakam hiçbir şey söylemez, eğilim söyler.

**2 · Gruplanmış farklarla mutabakat**
> Sana iki liste veriyorum: aynı döneme ait banka ekstresi ve banka hesabının muavin defteri. Tutmayan kalemleri bul ve türe göre grupla: verilmiş ama henüz tahsil edilmemiş çekler, kaydedilmemiş borç ya da alacaklar, tutar farkları, mükerrerler. Her grup için ara toplamlı mutabakat tablosunu hazırla. Listeler: [yapıştırın ya da yükleyin]

**3 · Sizin üslubunuzla aylık rapor**
> Bu, benim yapım ve tonumla örnek bir aylık raporum: [örnek raporu yapıştırın]. [sektör] alanındaki müşteri için [ay] raporunu şu yeni verilerle oluştur: [ayın verileri]. Yapımı, başlıklarımı ve yazma şeklimi tam olarak koru.

Sizden bir örnek on talimattan değerlidir.

**4 · Sade dille vergiler**
> Muhasebe bilgisi olmayan bir müşteriye [konu, örneğin: kendisine uygulanabilecek iki vergi usulü arasındaki fark] konusunu açıkla. Müşteri bilgileri: [faaliyet, yaklaşık ciro, durum]. Biçim: günlük hayattan bir benzetmeyle 3 basit madde, ona hangi seçeneğin uyduğu ve bunu teyit etmek için ondan hangi bilgiye ihtiyacım olduğu. Jargon yok.

Her zaman “ondan hangi bilgiye ihtiyacım olduğu” ile bitirin: açıklamayı somut bir adıma çevirir.

**5 · Zahmetsiz Excel**
> Bunu Excel'de ya da E-Tablolar'da çözmem gerekiyor: [hesabı tarif edin, örneğin: üç senaryolu 6 aylık nakit akışı projeksiyonu]. Nasıl kuracağımı adım adım anlat: sütun yapısı, yapıştırmaya hazır tam formüller ve bir örnekle çalıştığını nasıl deneyeceğim.

**6 · Aylık kapanış kontrol listesi**
> Bir muhasebe bürosu için [usul ve özellikler, örneğin: çalışanı olan küçük işletme] bir müşterinin aylık kapanış kontrol listesini ver: kayıt ve mutabakatlar, vergi ve bordro hesapları, beyannameler ve müşteriye son bildirim. Ayın haftalarına göre düzenle. Son tarihleri güncel vergi takviminden doldurulmak üzere [köşeli parantez] içinde bırak. Biçim: görev, hafta, sorumlu ve durum sütunlu bir tablo.

**7 · Yeni mevzuat, çevrilmiş ve uygulanabilir**
> [yeni mevzuat ya da tebliğ] yüklüyorum. Bana şunları açıkla: 1) önceki düzene göre somut olarak ne değişiyor, 2) müşteri türlerimden hangilerini etkiliyor [listeleyin], 3) hangi işlemleri hangi tarihe kadar yapmam gerekiyor, 4) etkilenen müşterileri bilgilendirmek için basit bir paragraf.

Kaynak her zaman sizin yüklediğiniz resmi mevzuattır; asistan onu çevirir ve planı kurar.

## Tipik mesajlar (karttaki tonla, her zaman taslak olarak)

- **Eksik evrak:** “Merhaba [ad], [ay] kapanışı için şunlar eksik: [liste]. [tarih] tarihinden önce gönderebilir misiniz? Böylece son güne sıkışmadan yetişiriz.”
- **Gecikmiş ücret:** “Merhaba [ad], [ay] ayı ücreti olan [tutar] için bir hatırlatma. [karttaki yöntemler] ile ödeyebilirsiniz. Ödediyseniz haber verin, işaretleyeyim.”
- **Son tarih bildirimi:** “Merhaba [ad], [vergi] için son gün [gün]. Tutar [tutar]; ayrıntılar ekte. Sorunuz olursa yazmanız yeterli.”
- **Yeni müşteri:** “İletişime geçtiğiniz için teşekkürler. Size teklif verebilmem için şunları bilmem gerekiyor: [faaliyet, yaklaşık ciro, çalışanınız olup olmadığı, hangi vergi usulü]. Bununla teklifi size [süre] içinde gönderirim.”

## Asistanın taslak olarak bıraktığı tipik belgeler

Aylık rapor, ücret teklif mektubu, vergi dairesine dilekçe (resmi bilgiler için [köşeli parantez]li şablon), belge talep yazısı, müşteri toplantısı notu, yeni bir mevzuatla ilgili iç not.

## Asla yapılmayanlar (yasa, meslek ahlakı ya da risk nedeniyle)

- **Kimliği belirlenebilir müşteri bilgilerini asla asistana yüklemeyin:** adları değiştirin ve gerekmiyorsa tutarları ölçekleyin. Analiz aynı şekilde çalışır. KVKK ve meslek sırrı bir araç için de geçerlidir.
- **Vergi oranları, eşikler, son tarihler ve süreler her zaman resmi kaynakta kontrol edilir:** mevzuat sürekli değişir ve asistanın elinde eski bir takvim olabilir.
- **Beyannameleri GİB'e siz verirsiniz**, kendi girişinizle: asistan hiçbir resmi sisteme girmez ya da vergi şifrelerini saklamaz.
- Asistan imza atmaz, görüş bildirmez ya da tasdik etmez. Taslağı hazırlar; mesleki sorumluluk sizindir.
- Sizin incelemeniz olmadan bir müşteriye doğrudan tavsiye vermez: her şey taslak olarak kalır.

## En sık yapılan 3 hata

1. Kimliği belirlenebilir veri yüklemek. Uydurma adlar aynı sonucu verir.
2. Resmi kaynağı kontrol etmeden mevzuattaki bir rakama güvenmek.
3. Bir çıktı biçimi istememek: “bunu analiz et” uzun bir metin verir; “tablo + üç uyarı + iki öneri” bir rapor verir.

## Bu hafta

En zahmetli müşterinizi seçin ve onun aylık paketinin tamamını (rapor + açıklamalar + bekleyenler) asistanla hazırlayın. Geçen aya göre ne kadar sürdüğünü ölçün.
