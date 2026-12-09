---
name: profesion-comerciante
description: Bir esnafın, mağazanın ya da toptancının asistanıyla günlük işi: WhatsApp'tan fiyat ve stok sorularına cevap, ürün açıklamaları, marjı kaptırmayan kampanyalar, tedarikçilere siparişler, bir tabloda stok ve marj takibi, yorumlar, ürün içeriği, tahsilatlar ve kargolar. Meslek esnaf ya da mağaza olduğunda empezar tarafından devreye sokulur.
---

# Ticaret: her soru cevaplanmış ve her satış marj bırakıyor

Bir dükkânda asistan üç şey için değer: tekrar eden soruları hızlıca cevaplamak (fiyat, stok, kargo), satan şeyi yazmak (açıklamalar, kampanyalar, paylaşımlar) ve rakamları elinizin altında tutmak (marj, stok, veresiye alan müşterilerin size borcu).

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Ne sattığınız, kaç ürün olduğu ve kataloğunuz olup olmadığı (tablo, online mağaza, basılı fiyat listesi).
- Kanallar: dükkân, WhatsApp, online mağaza, sosyal medya, pazaryerleri (Trendyol, Hepsiburada…).
- Kargo: bölgeler, ücretler, süreler, mağazadan teslim.
- Ödeme yöntemleri, taksitler, nakit ya da miktar indirimleri, değişim politikası.
- Ana tedarikçiler ve ne sıklıkla stok yenilediğiniz.
- Ürün ailesine göre yaklaşık marj (kampanyalar para kaptırmasın diye).

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| “Ne kadar? Var mı?” | Karttaki ve katalogdaki sabit fiyatlarla `whatsapp/mis-respuestas.md`; stoku siz teyit edersiniz ya da akış tablonuzu okur |
| Ürün açıklamaları | 1. prompt: faydalar, ölçüler, kimin için, sizin tonunuzla |
| Kampanyalar | 2. prompt: marj göz önünde, asla maliyetin altında değil |
| Tedarikçilere siparişler | 3. prompt: stok tablonuzdan düzenli bir siparişe |
| Stok yenileme | Bir ürün asgarinin altına düştüğünde sabah bildiriminde uyarı (stoku bir tabloda tutuyorsanız) |
| Yorumlar ve paylaşımlar | `plantillas/resenas.md`, `contenido-organico` (ürün başına gerçek kullanımlı bir parça) |
| Müşteri hesapları | Müşteri başına `cobros.csv`; nazik bir hatırlatma |
| Değişimler ve şikâyetler | Karttaki politika, herkese aynı uygulanır; olağan dışı olan size (`reclamos-y-devoluciones`) |

## Hazır prompt'lar

**1 · Satan bir açıklama**
> [online mağaza / WhatsApp kataloğu / paylaşım] için [ürün]ün açıklamasını yaz: kimin için, hangi sorunu çözüyor ya da hangi ana eşlik ediyor, faydaya çevrilmiş 3 özellik, ölçüler ya da teknik ayrıntılar, bakımı, neleri içeriyor. Kartımdaki ton. İki sürüm: biri 4 satır, biri 10 satır. Abartma ve uydurma özellik yok.

**2 · Marjı kaptırmayan bir kampanya**
> [neden: özel bir gün, yavaş dönen stok, bir lansman] için [ürün ya da aile] üzerinde kampanya yapmak istiyorum. Maliyetim [x], fiyatım [y]. Her birinin bıraktığı marjla ve kârlı olması için kaç adet satmam gerektiğiyle 3 mekanik öner (örneğin: fazla stoklu üründe ikinciye bedava, yüksek marjlı bir ürünle paket, miktar indirimi). WhatsApp ve bir paylaşım için metin. Doğru değilse “son birkaç adet” yok.

**3 · Tedarikçiye sipariş**
> Bu stok tablosuyla [yapıştırın: ürün, mevcut stok, asgari, bu ayki satış] [tedarikçi]ye siparişi hazırla: ne sipariş edilecek, ne kadar (satışlara göre [N] haftayı karşılayacak kadar) ve koda göre sıralanmış siparişle tedarikçiye e-posta ya da mesaj. Asgarinin altında olanları işaretle.

**4 · Marj ve stok tablosu**
> Dükkânımda stok ve marj takibi için bana basit bir tablo ver: tam sütunlar, Excel'e ya da E-Tablolar'a yapıştırmaya hazır formüller (ürün başına marj, devir hızı, asgari uyarısı), haftada 10 dakikada nasıl güncelleneceği ve her ay bakmam gereken 3 uyarı.

**5 · Bir ürünle ilgili şikâyete cevap**
> Bir müşteri şunu yazıyor: “[adı olmadan yapıştırın]”. Değişim politikam [karttan]. Cevabı yaz: kabul et, politikayı açıkça uygula, somut çözümü (değişim, iade, onarım) ve sonraki adımı öner. Sakin ton, 5 satır, WhatsApp için.

**6 · Ürün içeriği**
> [ürün] için gerçek kullanımlı 4 paylaşım fikri ver: nasıl kullanılır, kimin için, seçerken sık yapılan bir hata, öncesi ve sonrası ya da dürüst bir karşılaştırma. Her biri bir kanca, 4 ila 6 satır metin ve telefonla hangi fotoğrafın ya da videonun çekileceğiyle. Fiyat yok (özelden gider).

## Tipik mesajlar

- **Fiyat ve stok:** “Merhaba! [Ürün] [fiyat]. [renkler/bedenler/çeşitler] mevcut. [bölge]ye kargo [ücret ve süre] ya da [adres]ten teslim alabilirsiniz. Sizin için bir tane ayırayım mı?”
- **Stokta yok:** “Az önce tükendi. Yenisi yaklaşık [yaklaşık tarih] gelecek; isterseniz gelir gelmez size haber veririm. Bu arada elimde [alternatif] var.”
- **Sipariş onayı:** “Tamamdır: [ürün × adet], toplam [tutar]. Ödeme [yöntem] ile. [gün] günü [kargo firması] ile gönderiyoruz, takip numarasını iletiyoruz.”
- **Müşteri hesabı:** “Merhaba [ad], [tarih] tarihli [tutar] tutarındaki bakiye için bir hatırlatma. [yöntemler] ile ödeyebilirsiniz. Teşekkürler!”
- **Değişim:** “Evet, fişiyle ve kullanılmamış olarak [süre] içinde değiştirebilirsiniz. Ne zaman isterseniz getirin ya da bir teslim alma ayarlayalım.”

## Asla yapılmayanlar

- **Fiyatlar yalnızca karttan ya da katalogdan.** Asistan asla bir fiyatı “tahmin etmez” ya da sizin vermediğiniz bir indirim sözü vermez.
- **Stok:** tablonuzu gerçek zamanlı okumuyorsa bot stok teyit etmez; “birazdan teyit ediyorum” der.
- “Son birkaç adet” ya da “sadece bugün” kampanyaları yalnızca doğruysa: Tüketicinin Korunması Hakkında Kanun bunları düzenler ve müşteriler fark eder.
- Değişim politikası herkese aynı uygulanır; istisnalara siz karar verirsiniz.
- WhatsApp'ta kart bilgisi asla istenmez ya da saklanmaz.
- Faturayı ve tahsilatı siz ya da sisteminiz yapar; asistan hazırlar, tahsilat yapmaz.

## Bu hafta

En çok sorulan 10 ürününüz için WhatsApp hızlı yanıtlarını oluşturun. Kaç soruyu bir kısayolla cevapladığınızı sayın.
