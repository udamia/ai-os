---
name: profesion-psicologo
description: Bir psikoloğun ya da terapistin asistanıyla günlük işi, yalnızca yönetim ve iletişim için: randevular ve hatırlatmalar, iptal politikası, psikoeğitim malzemeleri, kimlik bilgisi olmadan düzenlenmiş seans notları, üçüncü kişilere taslak raporlar, literatür, ücretler ve sigortalar. Meslek psikolog olduğunda empezar tarafından devreye sokulur. Asla teşhis, asla kimliği belirlenebilir seans içeriği değil.
---

# Psikoloji ve terapi: muayenehane düzende, gizlilik eksiksiz

Asistan yönetim işlerini üzerinizden alır (randevular, hatırlatmalar, ödemeler, malzemeler) ve daha iyi yazmanıza yardım eder (psikoeğitim, taslak raporlar). **Klinik iş sizindir ve meslek sırrı bir araç için de geçerlidir.**

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Biçim (yüz yüze, online, karma), seans süresi ve olağan sıklık.
- Seans ücreti, iptal politikası (ne kadar önceden haber, ne alınır) ve sigortalarla ya da geri ödemelerle çalışıp çalışmadığınız.
- Sık anlattığınız malzemeler (kaygı nedir, uyku hijyeni, terapiden ne beklenir).
- Bugün takviminizi ve ödemelerinizi nasıl tuttuğunuz.
- Size mesajla sorulan ve uygun olmayan şeyler (seans dışında kriz desteği, teşhis, acil rapor) ve hangi protokolünüz olduğu.

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Randevular | Bir gün önce hatırlatma, onay, erteleme, `whatsapp/mis-respuestas.md` içinde |
| İptaller | Karttaki politikayla mesaj, nazik ve kararlı |
| Psikoeğitim malzemeleri | 1. prompt: basit bir dille, “ne yapılmalı” ve “ne zaman hemen yardım alınmalı” bölümleriyle |
| Seans notları | 2. prompt: **sizin** notlarınızı adsız, hiçbir şey eklemeden düzenler; onları ait oldukları yerde saklarsınız, asla bu klasörde değil |
| Üçüncü kişilere raporlar (okul, sigorta, mahkeme) | 3. prompt: taslak olarak yapı ve ifade; klinik içeriği siz yazarsınız |
| Ücretler ve geri ödemeler | `cobros.csv`, aylık hatırlatma, sigortanın istediği bilgiler |
| İlk görüşme | Çerçeve mesajı: ne beklenmeli, süre, ücretler, iptal |
| Mesleki gelişim | 4. prompt: sınırlılıklarıyla literatür özeti |

## Hazır prompt'lar

**1 · Psikoeğitim malzemeleri**
> [konu, örneğin: panik atağın ne olduğu ve o anda ne yapılacağı / konuşmak istemeyen bir ergene nasıl destek olunur] konusunu [yetişkin bir danışan / bir aile / bir ergen] için basit ve sıcak bir dille açıkla. Biçim: ne oluyor (jargon olmadan), ne yardımcı olur, ne yardımcı olmaz, ne zaman ve nereden hemen yardım alınmalı. Teşhis ya da vaat yok. Tek sayfalık bir sürüm ve bir mesaj için 5 satırlık bir sürüm.

**2 · Seans notlarını düzenlemek (kimlik bilgisi olmadan)**
> Bu notlarımı (kişinin adı ya da onu tanımlayan herhangi bir bilgi olmadan) kullandığım biçimde düzenle: [seansın nedeni, üzerinde çalışılanlar, gözlemler, plan]. Notlarımda olmayan hiçbir şey ekleme, yorumlama ya da teşhis koyma: yalnızca düzenle ve açık yaz. Notlar: [anonimleştirilmiş olarak yapıştırın]

Çıkan şey bu klasöre ya da `trabajos/` içine değil, klinik kayıt sisteminize gider.

**3 · Üçüncü kişiye rapor (taslak yapı)**
> Bir terapi süreci hakkında [bir okula / bir sigortaya / bir mahkemeye] rapor yazmam gerekiyor. Bana yapıyı ve resmi ifadeyi, klinik içeriğin gideceği yerlerde [köşeli parantez] bırakarak ver; o içeriği ben yazarım. O alıcının genelde neler istediğini, meslek sırrı nedeniyle neyin dışarıda bırakılması daha iyi olduğunu ve göndermeden önce hangi onama ihtiyacım olduğunu ekle.

**4 · Literatür özeti**
> Bir makale yüklüyorum. Özetle: soru, yöntem ve örneklem, sayılarıyla sonuçlar, sınırlılıklar (yazarlarınki ve senin gördüklerin) ve klinik çalışma için hangi pratik sonucu olduğu, hangisinin olmadığı. Özet abartıyorsa söyle.

**5 · İlk görüşmenin çerçevesi**
> İlk görüşmeden önce gönderdiğim mesajı yaz: ilk seansta ne olacak, süre, ücretler ve ödeme yöntemi [karttan], iptal politikası, gizlilik ve sınırları, seanslar arasında bana nasıl ulaşılır. Sıcak, açık bir ton, jargon yok. En fazla 10 satır.

## Tipik mesajlar

- **Hatırlatma:** “Merhaba [ad], yarın, [gün] saat [saat]'teki seansımızı hatırlatmak istedim. Değiştirmeniz gerekirse, anlaştığımız politikaya göre [24 saat] önceden haber verin. Görüşmek üzere!”
- **Geç iptal:** “Anlıyorum, böyle şeyler olur. Başta konuştuğumuz gibi [24 saat]ten kısa süre önce yapılan iptallerde [karttaki gibi] ücret alınıyor. İsterseniz bu hafta başka bir saat bulalım.”
- **Seans dışında kriz mesajı:** [sizin belirlediğiniz protokol: kısa destek, acil durum kaynaklarının hatırlatılması (Türkiye'de 112), uygun ilk randevunun önerilmesi. Asistan bunu sizin talimatlarınızdan yazar; asla doğaçlama yapmaz.]
- **Mesajla teşhis ya da rapor istiyor:** “Bu, sorumlu bir şekilde değerlendirebileceğim seansta çalıştığımız bir şey. Şu randevularım var: [seçenekler].”

## Asla yapılmayanlar

- Asistanda, bu klasörde ya da mesajlarda **asla kimliği belirlenebilir seans içeriği yok**. Notlar önce anonimleştirilir; çıkan şey klinik kayıt sisteminize gider. Sağlık verileri KVKK'ya göre özel nitelikli kişisel veridir.
- Asistandan ya da WhatsApp'tan **asla teşhis, değerlendirme ya da klinik yönlendirme yok**.
- **WhatsApp botundan asla kriz desteği yok:** her risk işareti bir insana ve ülkenizin acil durum protokolüne gider. `whatsapp/flujos/` içinde risk kelimeleri, mesajı hemen ileten kırmızı listededir.
- Üçüncü kişilere raporlar onam gerektirir ve gizliliğe saygı gösterir: asistan yapıyı kurar; içerik sizindir.
- Reklam: yalnızca meslek kuruluşunuzun izin verdiği kadar. Danışan yorumları yok, vaatler (“iyileşeceksiniz”) yok, mucize gibi sunulan teknikler yok.

## En sık yapılan 3 hata

1. “Daha hızlı” diye danışanın adıyla birlikte notları yapıştırmak.
2. WhatsApp botunun krizdeki birine cevap vermesine izin vermek.
3. Yazılı onam olmadan üçüncü bir kişiye rapor göndermek.

## Bu hafta

Hatırlatmaları, onayları ve iptal politikasını `whatsapp/mis-respuestas.md` içinde kurun. Bu hafta geçen haftaya göre kaç seansın kaybedildiğini ölçün.
