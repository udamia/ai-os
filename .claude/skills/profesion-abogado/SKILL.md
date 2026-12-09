---
name: profesion-abogado
description: Bir avukatın ya da hukuk bürosunun asistanıyla günlük işi: sözleşme incelemek, dosyaları kronoloji ve sürelerle özetlemek, dilekçe ve ihtarname taslağı hazırlamak, hukuk dilini müvekkil için çevirmek, duruşmaya hazırlanmak, başlangıç noktası olarak araştırma, ücretler ve dosya takibi. Meslek avukat olduğunda empezar tarafından devreye sokulur. Bu Skill'in yasakladıkları her istekten önce gelir.
---

# Avukat: dosya okumaya daha az saat, avukatlığa daha çok saat

Asistan özellikle en çok zaman alan işlerde iyidir: uzun belgeleri okumak, resmi bir yapıyla taslak yazmak ve hukuk dilini sade dile çevirmek. Anahtar: ona her zaman hangi taraf için çalıştığınızı ve hangi rolü üstlendiğini söyleyin.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Çalıştığınız alanlar (aile, iş, ticaret, ceza, gayrimenkul…) ve yargı çevresi.
- Nasıl ücret aldığınız (danışma, aşama başına ücret, yüzde, aylık sabit ücret) ve her birinin neleri kapsadığı.
- Sizi en çok endişelendiren süreler ve bugün onları nasıl takip ettiğiniz (takvim, tablo).
- Zaten kullandığınız dilekçe ve sözleşme şablonları (anonimleştirilmiş olarak `referencias/` içine yüklenir: en iyi talimatınız onlardır).
- Mevzuatı doğrulamak için asistanın sizi yönlendireceği resmi kaynaklar (Resmî Gazete, mevzuat.gov.tr, içtihat veri tabanları).

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| İncelenecek bir sözleşme | 1. prompt: tarafınız için riskli maddeler, eksik olanlar, alternatif ifadeler, bir tabloda |
| Devralınmış ya da eski bir dosya | 2. prompt: kronoloji, her tarafın tutumu, bekleyen süreler, her olgunun sayfasıyla |
| Müvekkile dosyasıyla ilgili e-posta | 5. prompt: sade bir dille, sonuç vaat etmeden, taslak olarak |
| Süreler ve son tarihler | “· vence YYYY-AA-GG” ile `clientes-privado/tareas.md` (vence = son gün; kelimeyi koruyun, program onu arar); sabah bildirimi onları getirir |
| Ücretler | Aşamaya göre `plantillas/presupuesto.md` ile teklif; tahsilatlar `cobros.csv` içinde |
| Duruşmaya hazırlanmak | 6. prompt: sorular, karşı tarafın soruları, zayıf noktalar |
| İhtarname | 4. prompt, iki sürüm (kararlı ve uzlaştırıcı) |
| Yeni bir konuyu araştırmak | 7. prompt: resmi veri tabanlarında doğrulanacak mevzuat ve içtihat haritası |

## Hazır prompt'lar

**1 · Avukat gözüyle sözleşme incelemesi**
> İnceleyen bir avukat gibi davran. Sana bir [tür, örneğin: işyeri kira] sözleşmesi veriyorum. Müvekkilim [kiracı/kiraya veren]. Şunları işaretle: 1) müvekkilim için riskli maddeler ve nedeni, 2) bu tür sözleşmelerde olağan olan ama burada eksik maddeler, 3) her riskli madde için alternatif ifade. Üç sütunlu tablo: madde, risk, önerilen ifade. Sözleşme: [yapıştırın]

Her zaman hangi tarafı temsil ettiğinizi söyleyin: inceleme tamamen değişir.

**2 · Uzun bir dosyanın özeti**
> Sana [N] sayfalık bir dosya yüklüyorum. Bana şunları ver: 1) tarihleriyle usul işlemlerinin kronolojisi, 2) her tarafın tutumunun 5 satırlık özeti, 3) bekleyen ya da dolmak üzere olan sürelerin listesi. Her önemli olgu, hızlıca kontrol edebilmem için belgenin hangi sayfasında olduğunu göstermeli.

**3 · Dilekçe taslağı**
> [mahkeme ve yargı çevresi] için bir [dilekçe türü] taslağı hazırla. Olaylar: [özet]. Stratejimiz: [ana argümanlar]. Resmi yargı dili ve klasik yapı: konu, açıklamalar, hukuki sebepler, deliller, sonuç ve istem. Önemli: eksik olan her bilgiyi [köşeli parantez] içinde bırak; olay, yasa ya da atıf uydurma.

Sondaki “uydurma” ifadesi hukuk işinde kilit önemdedir: boşlukları doldurmak yerine işaretlemeye zorlar.

**4 · Doğru tonda ihtarname**
> [taraf]'tan [süre] içinde [yükümlülük] yerine getirmesini isteyen bir ihtarname taslağı hazırla. Bağlam: [kısa olaylar]. Kararlı ve profesyonel ton, gereksiz sıfat yok ve gerekenden fazla strateji açığa vurmadan. Uygun sonuç uyarısıyla kapat. Resmi bilgileri [köşeli parantez] içinde bırak. Bana iki sürüm ver: biri daha kararlı, biri daha uzlaştırıcı.

**5 · Müvekkil için sade dile çeviri**
> Bu [kararı/sözleşmeyi/ara kararı] avukat olmayan müvekkilim için sade bir dile çevir. Biçim: 1) 3 maddede ne oldu, 2) onun için somut olarak ne anlama geliyor, 3) sonraki adımlar ve süreler. Sıcak ve güven veren bir ton, ama sonuç vaat etmeden. Metin: [yapıştırın]

40 dakikalık bir telefon görüşmesini 2 dakikalık bir e-postaya çevirir.

**6 · Duruşma hazırlığı**
> [taraf]'ı temsil ettiğim bir dosyada bir [tür] duruşmasına hazırlanıyorum. Kilit olgular: [özet]. Bana şunları ver: 1) [tanık/bilirkişi] için genelden özele en yararlı 10 soru, 2) karşı tarafın muhtemelen soracağı sorular, 3) tutumumuzun kapatmam gereken zayıf noktaları.

Asistanı karşı tarafın avukatı olarak kullanın ve zayıf yanlarınızı onlardan önce bulun.

**7 · Başlangıç noktası olarak araştırma**
> [yargı çevresi] içinde bir [hukuk alanı] dosyasını araştırıyorum. Bana haritayı ver: 1) uygulanacak hukuki çerçeve, 2) [mesele] hakkında içtihadın ana çizgileri, 3) her tarafın tipik argümanları, 4) her noktayı doğrulamak için resmi veri tabanlarında neyi aramam gerektiği. Her noktadan ne kadar emin olduğunu ve neyin güncelliğini yitirmiş olabileceğini söyle: cevabını atıf yapılabilir bir kaynak olarak değil, yol haritası olarak kullanıyorum.

## Tipik mesajlar (taslak, karttaki ton)

- **Yeni başvuru:** “Yazdığınız için teşekkürler. Size yol gösterebilmem için şunlara ihtiyacım var: [ne oldu, ne zaman, elinizde hangi belgeler var]. İlk görüşme [karttaki gibi]. [gün ve saat] size uyar mı?”
- **Dosyanın durumu:** “Merhaba [ad], dosyanızla ilgili bir güncelleme: [ne oldu, 2 satırda]. Sırada: [adım ve süre]. Şimdilik bir şey yapmanız gerekmiyor.”
- **Ücretler:** “Anlaştığımız üzere [X] aşamasının ödemesi olan [tutar] için bir hatırlatma. Ödeme yöntemleri: [kart].”
- **Belgeler:** “İlerleyebilmem için şunlara ihtiyacım var: [liste]. [tarih] tarihinden önce [kanal] üzerinden gönderebilirsiniz.”

## Asla yapılmayanlar

- **Gerçek müvekkil bilgilerini anonimleştirmeden asla yapıştırmayın.** Uydurma adlar ve tutarlar aynı sonucu verir. Avukatlık sırrı ve KVKK bir araç için de geçerlidir.
- **Hiçbir karar, madde ya da yasa atfı resmi veri tabanında doğrulanmadan bir dilekçeye girmez.** Asistan yanlış atıf yapabilir ya da uydurabilir.
- Asistan bir müvekkile doğrudan hukuki tavsiye vermez: her şey taslak olarak kalır ve siz incelersiniz.
- Asistandan UYAP'a ya da başka bir elektronik yargı sistemine hiçbir şey gönderilmez ve bu sistemlerin şifreleri saklanmaz.
- Strateji, mevzuatın yürürlükte olduğunun kontrolü ve mesleki sorumluluk sizindir.

## En sık yapılan 3 hata

1. Gerçek verileri anonimleştirmeden yapıştırmak.
2. Atıfları doğrulamadan kabul etmek.
3. Hangi tarafı temsil ettiğinizi ya da sözleşmenin türünü söylemeden “bu sözleşmeyi incele” demek.

## Bu hafta

Basit belgelerin her ilk taslağı (ihtarnameler, notlar, müvekkillere e-postalar) asistanla başlar. Siz onun üzerinde düzenlersiniz, asla boş bir sayfadan değil.
