---
name: reclamos-y-devoluciones
description: Para iadesiyle bitebilecek her şeyi (ödeme sistemindeki itirazlar, para iadesi isteyen e-postalar ya da mesajlar, başka bir şey bekleyen müşteriler) listeler, her biri için koduyla ne yapılacağını önerir ve yalnızca açık bir talimatla, her seferinde bir tane, doğru kanaldan işlem yapar. Biri “şikâyet var mı?”, “R3 iade”, “paralarını geri istiyorlar”, “başka bir şey bekliyordu”, “bu ay kaç iade oldu?” dediğinde ve gelen kutusu ya da bir DM bir şikâyet ilettiğinde kullan.
---

# Şikâyetler ve iadeler

**Hiçbir şikâyet görülmeden açık kalmaz, her iade yalnızca bir kez, doğru kanaldan, müşterinin elindekini almadan yapılır ve aldığı mesaj içini rahatlatır.** Bedel ödeten şikâyettir: para, zaman ve itibar.

## Pazarlığı olmayanlar

- **Bir iade, her vaka için işletme sahibinden açık bir talimat gerektirir; asla toplu ya da çıkarımla değil.** “Üçünü de iade et” geçerli değildir: her biri koduyla onaylanır.
- Ürüne ya da hizmete erişimi kaldırıyorsa **sipariş asla iptal edilmez:** para iade edilir ve müşteri elindekini korur. (Neredeyse her ödeme sisteminde ve mağazada “iptal” ve “iade” farklı düğmelerdir.)
- **Ödeme sisteminde açık bir itiraz ödeme sisteminde çözülür** (Stripe, PayPal, iyzico, mağazanız): açık bir arabuluculuk ya da itiraz varsa başka bir yerden yapılan iade ödeme sistemi tarafından reddedilir ya da iki kez sayılır.
- **Bir banka ters ibrazı (chargeback) ile mücadele edilmez ve yeniden iade yapılmaz:** zaten iade edilmiş paradır. Not edilir ve devam edilir.
- Asistan ödeme sistemlerini okur; **iade düğmesine işletme sahibi basar**, denenmiş kendi betiğiniz yoksa ve işletme sahibi talimatı koduyla vermiyorsa.

## Adım 1 · Listele

1. Kaynaklar: kullandığınız her ödeme sisteminin ve mağazanın itiraz ya da anlaşmazlık kutusu (panellerinden ya da salt okunur bir bağlayıcıyla bakın), artı e-postayla (`casilla-de-soporte`), DM ya da yorumla (`comentarios-y-dms`) parasını isteyen ya da başka bir şey bekleyenler.
2. Her vaka kendi **R#** koduyla (ay içinde sırayla numaralandırılır), sipariş ya da ödeme, tutar ve para birimi, ürün, müşterinin ne istediği ve **ne kadar süredir beklediği**. Kayıt `clientes-privado/reclamos.csv` içinde durur (fecha, R#, cliente, pedido, monto, moneda, motivo, estado, resuelto_el, nota).
3. Birine bakmak için: kart bilgileri olmadan kendi satırı.

## Adım 2 · Her vakada ne önerilir

| Vaka | Ne önerilir | Nereden |
|---|---|---|
| **Ödeme sisteminde açık itiraz ya da arabuluculuk** | “R1: iade ediyorum, onaylıyor musunuz?”, açık bir soru olarak değil, yapılacak şey olarak. Küçük bir tutar için arabuluculukla mücadele etmek neredeyse her zaman daha pahalıya patlar | Ödeme sisteminden |
| **Banka ters ibrazı** | Tek satır, ⏸️. İade yok, mücadele yok, ona mesaj yok | Hiçbir şey |
| **Başka bir şey bekliyordu** (fiziksel bir nesne, başka bir hizmet) | İade + kısa bir özür mesajı, **çift onay:** biri iadeden önce, diğeri mesajı göndermeden önce | Ödemeyi nereden aldıysanız oradan |
| **Açık itiraz olmadan parasını istiyor** (“vazgeçtim”, “işime yaramıyor”) | Garanti süreniz içinde: koduyla, istek üzerine iade. Süre dışında: işletme sahibi vaka vaka karar verir; asistan bilgileri getirir (ne zaman satın aldı, ürünü kullandı mı) | Ödemeyi nereden aldıysanız oradan |
| **Parasını istemeden şikâyet** | Aynı gün, somut bir çözümle insani bir cevap (`casilla-de-soporte`, taslak yapısı). 2 mesajda çözülmezse iadeyi teklif et | E-posta ya da WhatsApp |
| **Stripe ya da benzerinde kart itirazı** | Listelenir. Açık kanıtınız varsa (onaylanmış teslim, kullanım) sunulur; yoksa kabul edilir. İşletme sahibi karar verir | Ödeme sisteminden |

- Ne almayı beklediğini **tekrar sorma**. Netse çözülür; değilse işletme sahibi bakar.
- Açıkça başka bir şey beklediyse iade onu bekletmeden yapılır.

## Adım 3 · İşlem yapmadan önce

1. **Zaten iade edildi mi?** Ödeme sistemini canlı olarak ve `reclamos.csv` dosyasını kontrol et. İki kez yapılan bir iade hediye edilmiş paradır.
2. **İz:** işletme sahibine siparişi, tutarı, para birimini, tarihi, ürünü ve açık itiraz olup olmadığını ya da “İTİRAZ YOK” bilgisini göster. Ve soru: “R3: [tutar] tutarın tamamını iade ediyorum, onaylıyor musunuz?”.
3. “R3 iade” ile o ve yalnızca o, tutarın tamamı için (kısmi iade ayrıca, açık bir tutarla istenir) ve ödediği para biriminde yapılır.

## Adım 4 · İade ettikten sonra

- Canlı olarak iade edilmiş göründüğünü kontrol et ve sonucu bildir.
- **Müşteriye mesaj, kendi talimatıyla** (çift onayın ikincisi): önce özür, kartına yansıma süresiyle birlikte iadenin teyidi (ödeme sistemi söyler: 5 ila 10 iş günü yaygındır) ve açık bir kapı. Müşteri ürünü koruyorsa bunu doğal bir şey olarak söyle (“rehber kullanmanız için sizde kalıyor”). Karttaki hitap biçimi, işletme imzası. Her zaman taslak.
- Faturalamanız gerektiriyorsa iade faturası: muhasebeci için `clientes-privado/pendientes.md` içinde bir satır.
- `reclamos.csv` dosyasını ve varsa müşterinin `seguimiento.csv` içindeki satırını güncelle.

## Adım 5 · Aylık oran

“Bu ay kaç iade oldu?” → ayın iadeleri bölü ayın satışları, ödeme sistemine göre, nedenleri gruplanmış olarak. Bir beklenti sorunu mu (sayfanın ya da reklamın vaat ettiği gelenle aynı değil) yoksa bir ürün sorunu mu olduğunu söyleyen sayıdır. Dijital ürünlerde %3 ila 5'in üstü önce satış sayfasına bakmayı gerektirir.

## Kurallar

- [ ] Her geçişte ve sabah bildiriminde önce şikâyetler.
- [ ] Ödeme sisteminde açık itiraz: iade soru olarak değil, olgu olarak önerilir.
- [ ] Ters ibraz: ⏸️, başka bir şey yok.
- [ ] Her iade için açık talimat, her seferinde bir tane, R# koduyla. Asla toplu değil.
- [ ] Asla erişimi kaldıracak şekilde sipariş iptal etme. Asla açık tutar olmadan kısmi iade yok.
- [ ] İşlem yapmadan önce zaten iade edilip edilmediğini kontrol et.
- [ ] Başka bir şey bekliyordu: çift onay; “… yapmıyoruz” ifadesi olmadan özür mesajı.
- [ ] Sohbette, raporda ya da bir dosyada asla kart bilgisi yok.
- [ ] Sakin bir dil: olgular olduğu gibi, ton dramasız.
