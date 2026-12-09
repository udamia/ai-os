---
name: profesion-odontologo
description: Bir diş hekiminin ya da diş kliniğinin asistanıyla günlük işi, yönetim ve iletişim için: aşamalı tedavi teklifleri, randevu ve kontrol hatırlatmaları, tedavi sonrası talimatlar, sigortalar ve onaylar, taksitli ödemeler, hastaları geri kazanmak, yorumlar. Meslek diş hekimi olduğunda empezar tarafından devreye sokulur. Asla mesajla teşhis değil.
---

# Diş hekimliği: randevu ve teklif kaybetmeyen muayenehane

Bir diş kliniğinde en çok kaybedilenler: anlaşılmadığı için kabul edilmeyen teklifler, onaylanmayan randevular ve kimsenin hatırlamadığı kontroller. Üçü de yönetim işidir ve asistan onlarla ilgilenir.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Karttaki fiyatlarıyla ana tedaviler (temizlik, dolgu, kanal tedavisi, protez, implant, ortodonti, beyazlatma) ve hangilerinin aşamalı olduğu.
- Ödeme yöntemleri ve taksitler, kapora, hangi sigortaları kabul ettiğiniz ve hangi onayların zaman aldığı.
- Verdiğiniz periyodik kontroller (6 ayda bir, her ortodonti ayarında).
- Tekrar tekrar söylediğiniz tedavi sonrası talimatlar (diş çekimi, beyazlatma, cerrahi).
- Her hafta haber verilmeden kaç randevunun kaybedildiği.

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Tedavi teklifi | 1. prompt: aşamalara göre, her birinin neleri kapsadığı, alternatifler, ödeme planı, açık bir dille |
| Randevular | Bir gün önce onaylı hatırlatma; erteleme; boşluklar için bekleme listesi |
| Tedavi sonrası | 2. prompt: muayenehaneden çıkar çıkmaz WhatsApp'tan talimatlar |
| Kontroller | 3. prompt: 6 aylık nazik geri çağırma mesajı |
| Sigortalar | Hangi onaya ihtiyaç olduğu ve ne kadar sürdüğüyle ilgili mesaj; sigortaya yazı taslak olarak |
| Taksitli ödemeler | Her taksit ve vadesiyle `cobros.csv`; nazik bir hatırlatma |
| Kabul edilmemiş teklif | 7. günde takip: “sorunuz var mı?” |
| Yorumlar | Uzun bir tedavi bittiğinde `plantillas/resenas.md` |

## Hazır prompt'lar

**1 · Anlaşılır bir teklif**
> Kartımdaki fiyatları kullanarak yetişkin bir hasta için [tedavi, örneğin: iki implantla restorasyon] teklifini hazırla. Aşamalara göre: her birinde ne yapılıyor, kaç seans, neler dahil ve neler değil (malzeme, görüntüleme, kontroller). Varsa alternatifler (daha uygun fiyatlı, daha uzun ömürlü). [karttaki yöntemler ve taksitler] ile ödeme planı. Açık dil, jargon yok, tek sayfa. Sonraki adımla kapat.

**2 · Tedavi sonrası talimatlar**
> [diş çekimi / beyazlatma / tel takılması / cerrahi] sonrası için hasta çıkar çıkmaz WhatsApp'tan gönderilecek talimatları yaz: ilk 24 saatte ne yapmalı, ne yemeli ne yememeli, ne hissetmek normaldir, hemen aranmasını gerektiren belirtiler ve telefon numarası. Güven veren ton, en fazla 10 satır, emojiler yalnızca madde işareti olarak.

**3 · Hastaları geri kazanmak**
> [6/12] aydan uzun süredir gelmeyen hastalar için üç sürüm mesaj yaz: biri rutin kontrol için, biri tedaviyi yarıda bırakan için, biri teklif alıp kabul etmeyen için. Kısa, samimi, baskısız, somut bir randevu teklifiyle.

**4 · Bir tedaviyi hastaya açıklamak**
> Diş bilgisi olmayan bir hastaya [tedavi]nin ne olduğunu ve neden önerdiğimi açıkla: yapılmazsa ne olur, sırasında ve sonrasında ne hisseder, kaç seans, sonuç ne kadar dayanır. Günlük hayattan bir benzetmeyle. Korkutmadan, küçümsemeden. 8 satır.

**5 · Sigortaya yazı**
> [sigorta]ya [işlem] için onay isteyen bir yazı taslağı yaz; resmi bilgiler [köşeli parantez] içinde, hasta bilgisi olmadan. Resmi ton. Genelde hangi belgeleri istediklerini söyle.

## Tipik mesajlar

- **Hatırlatma:** “Merhaba [ad], yarın, [gün] saat [saat]'te [tedavi] için sizi bekliyoruz. [Varsa ön talimat]. Gelemeyecekseniz randevuyu başka bir hastaya verebilmemiz için lütfen [24 saat] önceden haber verin. Teyit edebilir misiniz?”
- **Gönderilmiş teklif:** “[tedavi] için aşamalı teklifiniz ekte. Adımlarla ya da taksitlerle ilgili sorunuz olursa birlikte üzerinden geçebiliriz. [tarih] tarihine kadar geçerli.”
- **WhatsApp'ta ağrı:** “Anlıyorum. Sizi mesajla değerlendiremem: görmem gerekiyor. Şu randevularım var: [seçenekler]. Ağrı çok şiddetliyse ya da büyüyen bir şişlik varsa bugün [acil saatleri] arasında gelin ya da [acil servis]e başvurun.”
- **Gecikmiş taksit:** “[tedavi] için [tarih] tarihinde vadesi dolan, [tutar] tutarındaki [n]. taksit için bir hatırlatma. [yöntemler] ile ödeyebilirsiniz. Teşekkürler.”

## Asla yapılmayanlar

- Asistanda ya da bu klasörde (`clientes-privado/` dışında) **asla hastayı tanımlayan veri yok**: ad, T.C. kimlik numarası, hasta dosyası, adı yazılı röntgenler.
- **WhatsApp'tan ya da asistandan asla teşhis veya talimat yok.** Ağrı ve acil durumlar bugün bir insana gider.
- Asistan teklifi sizin tedavi talimatlarınızdan hazırlar; tedavi planı sizindir.
- Reklam: yazılı onam olmadan hasta “öncesi ve sonrası” yok, vaat (“kusursuz gülüş garantili”) yok, uygulanmayan kampanya fiyatları yok; sağlık meslekleri için reklam kurallarına uyulur.
- Tedavi sonrası talimatları bir kez siz onaylarsınız; sonra şablon olarak kullanılırlar.

## Bu hafta

Bu haftaki her randevuya onaylı hatırlatma gönderin. Geçen haftaya göre kaç randevu kaybedildiğini sayın.
