---
name: profesion-oficios
description: Bir elektrikçinin, tesisatçının, doğalgazcının, boyacının, beyaz eşya teknisyeninin, bahçıvanın ya da eve giden herhangi bir ustanın asistanıyla günlük işi: işteyken WhatsApp sorularına cevap, malzeme ve işçilikle hızlı teklif, ziyaretleri ayarlamak ve onaylamak, “yoldayım” mesajı, iş bitince tahsilat, iş garantisi, bakım hatırlatmaları, yorumlar ve öncesi-sonrası fotoğrafları. Meslek ustalık ya da zanaat olduğunda empezar tarafından devreye sokulur.
---

# Ustalar ve zanaatkârlar: siz çalışırken telefon cevaplanır

Elleriyle çalışanlar birkaç dakikada bir WhatsApp'a cevap veremez ve cevapsız kalan her soru başkasının aldığı bir iştir. Asistan tekrar eden soruları cevaplar, teklifi anında hazırlar, ziyaretleri ayarlar ve tahsilatı size hatırlatır.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Tam olarak ne yaptığınız ve ne yapmadığınız (örneğin: tesisat evet, inşaat işi hayır).
- Hizmet bölgesi ve ziyaretin ya da arıza tespitinin ücreti (ve işten düşülüp düşülmediği).
- En sık işler için referans fiyatlar (saat başına, nokta başına, metre başına, götürü iş) ve malzemeyi nasıl fiyatlandırdığınız.
- Saatler, acil durumlar (alıp almadığınız ve ne kadar tuttuğu) ve çalışmadığınız günler.
- Verdiğiniz garanti ve ne kadar süreli olduğu.
- Mesleğiniz gerektiriyorsa ruhsat ya da yetki belgesi (doğalgaz, elektrik).

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| “… için ne kadar alıyorsunuz?” | `whatsapp/mis-respuestas.md`: referans fiyat ya da teklif için 3 soru |
| Teklif | 1. prompt: malzeme, işçilik, süre, neler dahil değil, telefonunuzdan 5 dakikada |
| Ziyaretler | Bir gün önce onay; tahmini saatle “yoldayım”; erteleme |
| Acil durumlar | Bugün gelip gelemeyeceğinizi ve ne kadar tuttuğunu söyleyen cevap |
| Tahsilat | İş bitince: toplam ve ödeme yöntemleriyle mesaj; bakiye varsa `cobros.csv` |
| Garanti | İş bitince gönderdiğiniz, neyi kapsadığını söyleyen metin |
| Bakım | [6/12] ay sonra hatırlatma (kombi bakımı, depo temizliği, budama) |
| Yorumlar ve fotoğraflar | `plantillas/resenas.md`; sosyal medya için izinli öncesi ve sonrası |

## Hazır prompt'lar

**1 · Telefondan teklif**
> [bölge]de [iş, örneğin: 2+1 bir dairede elektrik panosunun değiştirilmesi] için teklif. Referans fiyatlarımı kullanarak: işçilik [saat başına / götürü], malzeme [yaklaşık fiyatlı liste ya da “fiyatlandırılacak”], tahmini süre, neler dahil neler değil (duvar işi, boya, moloz atımı), garanti, ödeme yöntemi. Telefonda iyi okunmalı: 10 satır.

**2 · Teklif için 3 soru**
> [iş türü] için, gidip görmeden fiyat verebilmek adına müşteriye WhatsApp'tan hangi 3 soruyu sormalıyım? (ölçüler, mevcut durum, göndermesi gereken fotoğraflar). Onları benim göndereceğim gibi yaz.

**3 · Sorunu müşteriye açıklamak**
> [teknik sorun] buldum. Bunu müşteriye jargonsuz açıkla: ne oluyor, neden, düzeltilmezse risk ne, seçenekler (hızlı onarım / kalıcı çözüm) her biri için yaklaşık fiyatla. 6 satır, korkutmadan.

**4 · Bir şikâyet ya da arızalanan bir şey**
> Müşteri, [tarih] tarihindeki işten sonra [sorun] olduğunu söylüyor. Garantim [karttan] kapsıyor. Cevabı yaz: kabul et, garanti kapsamında olup olmadığını ve ne yapacağımı söyle ([gün] günü ücretsiz geleceğim) ya da kapsamda değilse nedenini ve ne kadar tuttuğunu. Sakin ve açık.

**5 · Sosyal medya için iş paylaşımları**
> [iş]in bu öncesi ve sonrası fotoğraflarıyla paylaşımı yaz: hangi sorun vardı, ne yaptık, ne kadar sürdü, bir daha olmaması için bir ipucu. 4 satır, fiyat yok, müşterinin izniyle.

## Tipik mesajlar

- **Soru:** “Merhaba! Evet, [iş] yapıyorum. Size fiyat verebilmem için şunlara ihtiyacım var: [3 soru]. İsterseniz gelip bakabilirim: keşif [tutar] ve işi yaparsak düşülüyor.”
- **Bölge dışı:** “Yazdığınız için teşekkürler. [bölge] hizmet verdiğim bölgenin dışında; size yakın birini bulmanızı öneririm. Kolay gelsin!”
- **Ziyaret onayı:** “Yarın, [gün] günü [saat] ile [saat] arasında [adres] için teyit ediyorum. Yola çıkınca haber veririm.”
- **Yoldayım:** “Size doğru yola çıktım, yaklaşık [dakika] dakikaya oradayım.”
- **Acil durum:** “Bugün saat [saat]'te uğrayabilirim. Mesai dışı acil iş için [tutar] ek ücret var. Size uyar mı?”
- **İş bitince:** “İş tamam: [yapılan]. Toplam: [tutar]. [yöntemler] ile ödeyebilirsiniz. Garanti [süre] ve [ne] kapsıyor. Teşekkürler!”
- **Bakım:** “Merhaba [ad], [iş] üzerinden [6] ay geçti. İyi çalışmaya devam etmesi için [bakım] yapmakta fayda var. Bir gün belirleyelim mi?”

## Asla yapılmayanlar

- **Fiyatlar:** karttaki referans fiyatlar; sabit fiyat yalnızca işi gördükten sonra ya da fotoğraflarla. Bot asla kendi başına fiyat belirlemez.
- **Güvenlik:** müşterinin doğalgaz ya da elektrikle “kendisi tamir etmesi” için talimat yok. Sorarsa cevap ziyarettir.
- **Ruhsatlar:** yetki belgesi gerektiren işler (doğalgaz, bazı elektrik işleri) yetkili usta tarafından onaylanır; asistan belge düzenlemez.
- Tutamayacağınız bir saat sözü vermeyin: gerçek bir saat aralığı daha iyidir.
- Müşterilerin evlerinin fotoğrafları sosyal medyada yalnızca izinle ve nerede oturduklarını göstermeden.

## Bu hafta

WhatsApp hızlı yanıtlarını en çok sorulan 5 işiniz ve teklif için 3 soruyla kurun. İşteyken durmadan kaç soruya cevap verdiğinizi sayın.
