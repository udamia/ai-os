---
name: profesion-medico
description: Bir doktorun, fizyoterapistin ya da başka bir sağlık profesyonelinin asistanıyla günlük işi, yalnızca yönetim ve iletişim için: notlardan yapılandırılmış rapora, hastalar için malzemeler, özetlenmiş makaleler, muayenehane belgeleri, mesaj şablonları (randevular, takip, WhatsApp'taki soruları yönlendirmek), vaka toplantıları. Meslek doktor ya da sağlık olduğunda empezar tarafından devreye sokulur. Asla teşhis ya da tedavi kararı değil.
---

# Sağlık: yazmaya daha az zaman, hastaya daha çok zaman

İki mutlak kural: **asla bir hastayı tanımlayan veri yok ve asla teşhis aracı olarak değil.** Bu netleşince raporlarda, hasta malzemelerinde, makalelerde ve muayenehaneyi yürütmede kazanılan zaman çok büyüktür.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Uzmanlık alanı, hastaları nerede gördüğünüz (kendi muayenehaneniz, bir klinik, ev ziyaretleri, online) ve hangi sigortalarla (SGK, özel sağlık sigortaları) çalıştığınız ya da yalnızca özel mi olduğu.
- Günde on kez anlattığınız şeyler (hazırlıklar, bakım, talimatlar): ilk broşürleriniz onlardır.
- Raporlarınızın ve notlarınızın biçimi (SOAP ya da başka) ve anonimleştirilmiş bir şablon.
- Bugün randevuların nasıl alınıp onaylandığı ve onaylanmadığı için kaçının kaybedildiği.
- WhatsApp'ta size sorulan ve orada cevaplanmaması gereken şeyler (teşhis, reçete, sonuçlar).

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Günün notları | 1. prompt: dağınık notlardan (kimlik bilgisi olmadan) sizin biçiminizde bir rapora, olmayan hiçbir şey eklemeden |
| Hep anlattıklarınız | 2. prompt: yazdırılacak bir broşür ve WhatsApp için kısa bir sürüm |
| Randevular | `whatsapp/mis-respuestas.md` içinde hatırlatma, onay ve erteleme mesajları; takviminiz bağlıysa sabah bildirimi bugünküleri getirir |
| WhatsApp'tan teşhis istekleri | 5. prompttaki 3. şablon: sınırda kararlı, biçimde nazik |
| Literatür | 3. prompt: yöntemi, sınırlılıkları ve ne anlama geldiğiyle (ve neye gelmediğiyle) özetlenmiş bir makale |
| Muayenehane belgeleri | 4. prompt: sigortalara yazılar, şablon onam formları, raporlar; [köşeli parantez]lerle ve meslek odanızla neyin kontrol edileceğiyle |
| Özel ödemeler | `cobros.csv` ve nazik hatırlatma |
| Bir vakayı sunmak | 6. prompt |

## Hazır prompt'lar

**1 · Dağınık notlardan yapılandırılmış rapora**
> Bu muayene notlarını (kimlik bilgisi olmadan) [SOAP ya da başka] biçiminde yapılandırılmış bir rapora dönüştür: başvuru nedeni, ilgili öykü, değerlendirme, plan. Kullandığım teknik terminolojiyi tam olarak koru; yalnızca düzenle ve profesyonelce yaz. Notlarımda olmayan hiçbir şey ekleme. Notlar: [anonimleştirilmiş olarak yapıştırın]

“Notlarımda olmayan hiçbir şey ekleme” ifadesi, sizin kaydetmediğiniz bilgilerle tabloyu tamamlamasını engeller.

**2 · Anlamlı hasta malzemeleri**
> [talimat ya da konu, örneğin: bir tetkike hazırlık / bir tedavi sonrası bakım] konusunu [yaş/bağlam] bir hasta için basit ve empatik bir dille açıkla. Broşür biçimi: ne yapılacak (saatleriyle adım adım), nelerden kaçınılacak, hemen yardım almayı gerektiren belirtiler ve cevaplarıyla sık sorulan 3 soru. Okuma seviyesi: tıp eğitimi olmayan herkes anlamalı. Korkutan değil, sakinleştiren bir ton. Bana yazdırılacak bir sürüm ve WhatsApp için kısa bir sürüm ver.

**3 · Doğru özetlenmiş bir makale**
> Bir makale yüklüyorum. Şöyle özetle: 1) araştırma sorusu, 2) yöntem ve örneklem büyüklüğü, 3) sayılarıyla ana sonuçlar, 4) yazarların kabul ettiği ve senin gördüğün sınırlılıklar, 5) klinik pratik için hangi pratik sonucu olduğu (ve hangisinin OLMADIĞI). Bir şey zayıfsa ya da özet abartıyorsa bunu açıkça söyle.

**4 · Muayenehanenin yönetim belgeleri**
> [belge, örneğin: sigortadan onay isteyen bir yazı / X için şablon bilgilendirilmiş onam formu] için bir taslak yaz. Bağlam: [hasta bilgisi olmadan]. Resmi idari ton. Doldurulacak bilgileri [köşeli parantez] içinde bırak ve hangi noktaları hukuki danışmanla ya da meslek odamla kontrol etmem gerektiğini söyle.

**5 · Muayenehane mesajları**
> [uzmanlık alanı] muayenehanem için mesaj şablonları ver: 1) ön talimatlarla randevu hatırlatması, 2) 7. günde takip, 3) WhatsApp'tan teşhis ya da sonuç isteyen hastalar için onları bir randevuya yönlendiren nazik bir cevap, 4) randevu erteleme. Profesyonel, sıcak ve kısa ton. 30 saniyede kişiselleştirebilmeliyim.

**6 · Vaka toplantısı ya da vaka sunumu**
> Bir [uzmanlık alanı] vaka toplantısı için (anonimleştirilmiş) bir klinik vakanın sunumunu yapılandırmama yardım et. Vaka bilgileri: [kimlik bilgisi olmadan özet]. Bana şunları ver: 1) her birinin içeriğiyle slayt sırası, 2) meslektaşların muhtemelen soracağı sorular, 3) elimin altında olması gereken literatür.

## Tipik mesajlar (`whatsapp/mis-respuestas.md` içinde)

- **Hatırlatma:** “Merhaba, yarın, [gün] saat [saat]'te [uzman] ile randevunuzu hatırlatırız. [Varsa ön talimat]. Gelemeyecekseniz randevuyu başkasına verebilmemiz için lütfen [24 saat] önceden haber verin. Teyit edebilir misiniz?”
- **WhatsApp'tan teşhis istiyor:** “Endişenizi anlıyorum. Bu kanaldan sorumlu bir şekilde değerlendirme yapamam ya da tavsiye veremem: sizi görmem gerekiyor. Şu randevularım var: [seçenekler]. Acil bir durumsa 112'yi arayın ya da en yakın acil servise başvurun.”
- **Sonuçlar:** “Sonuçları size doğru şekilde açıklayabilmem için randevunuzda birlikte bakalım. [gün ve saat] size uyar mı?”
- **Takip:** “[randevu/tedavi] sonrasından beri nasılsınız? Sizi rahatsız eden yeni bir şey olursa bana yazın.”

## Asla yapılmayanlar

- **Bir hastayı tanımlayan hiçbir şeyi asla yüklemeyin:** ad, T.C. kimlik numarası, doğum tarihi, dosya numarası, fotoğraf. Her zaman anonimleştirilmiş, istisnasız. Bu hem hekimlik sırrı hem de KVKK'ya göre özel nitelikli kişisel veridir.
- **Asla teşhis koymak ya da tedavi kararı vermek için değil.** Bir yönetim ve iletişim asistanıdır. Biri ona “neyim var?” diye sorarsa cevap 3. şablondur.
- **Üretilen tıbbi bilgiler** hastalarla kullanılmadan önce güvenilir kaynaklarla **kontrol edilir**. Hatalı bir broşür ciddi bir sorundur.
- WhatsApp'tan teşhis, reçete ya da sonuç verilmez.
- Onam formları ve sigortalara yazılar taslaktır: kullanmadan önce hukuki ve meslek odası incelemesinden geçer.
- Reklam: yalnızca meslek odanızın ya da yasanın izin verdiği kadar (Türkiye'de sağlık meslekleri için reklam kuralları sıkıdır). “Tedavi ediyoruz” yok, tanınabilir hasta yorumları yok, vaat edilen sonuçlar yok.

## En sık yapılan 3 hata

1. Kimlik belirleyici herhangi bir veri yüklemek.
2. Onu klinik bir araç olarak kullanmak.
3. Üretilen tıbbi bilgiyi kullanmadan önce kontrol etmemek.

## Bu hafta

Tek bir kategori seçin (raporlar, broşürler ya da mesajlar) ve bu hafta hepsini asistanla yapın. Ustalaşılmış bir kategori, denenmiş beş kategoriden değerlidir.
