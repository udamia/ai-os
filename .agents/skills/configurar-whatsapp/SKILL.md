---
name: configurar-whatsapp
description: İşletmenin WhatsApp'ının karttaki fiyatlar, saatler ve sözlerle cevap vermesini sağlar. Önce hazır cevaplar, sonra uygulamanın içindeki WhatsApp ajanı, ardından Meta'nın resmî API'si ve n8n ile, içe aktarılmaya hazır akışıyla tam yol. Yalnızca /configurar-whatsapp komutu yazıldığında kullanılır (Codex'te $configurar-whatsapp). Sohbette WhatsApp'tan söz etmek onu başlatmaz; cevap yazmak ya da değiştirmek için whatsapp Skill'i vardır.
disable-model-invocation: true
---

# WhatsApp'ınız cevap veriyor

Kişinin yanında yürürsün: her mesajda bir adım, sade sözlerle; sonrakine geçmeden “hazır” demesini beklersin. Düğmelerin adları biraz değişebilir: adını ve nerede olduğunu söyle.

**Her şeyin kaynağı:** `contexto/ficha-del-negocio.md`. Fiyatlar, saatler ya da sık sorulan sorular eksikse önce onları birer birer iste ve karta kaydet.

**Neye cevap verir:** kartta olana. Şikâyetler, acil durumlar ve geri kalan her şey kişiye ulaşır.

## Adım 1 · Hazır cevaplar

`whatsapp/mis-respuestas.md` içinde hâlâ [köşeli parantez] varsa, **WhatsApp Business** uygulamasına yapıştırılana kadar `whatsapp` Skill'inin 1. seviyesini izle: karşılama, uzakta mesajı ve hızlı yanıtlar. Yalnızca bununla bile kişi saniyeler içinde cevap verir.

Sonra kendi kendine cevap vermesinin iki yolunu birer satırda anlat ve hangisini söylerse onunla devam et:

- **WhatsApp ajanı:** uygulamanın içinde, aynı numarasıyla çalışır. Yarım saat ya da biraz fazlası.
- **Tam yol:** resmî API'ye bağlı bir işletme numarası; cevap veren, Telegram'dan haber veren ve her müşteriyi not eden bir akışla. Bir öğleden sonra.

## Adım 2 · WhatsApp ajanı

Meta'nın resmî ajanıdır (“Meta Business Agent”). Uygulamanın içinde cevap verir; kişi istediği zaman sohbete girer.

1. Telefonda: **WhatsApp Business > Araçlar > Meta Business Agent** (yapay zekâ ajanı ya da işletmeler için yapay zekâ diye de geçebilir). Meta bunu hesap hesap açıyor: düğme henüz yoksa uygulamayı güncelleyip yeniden baksın; yine görünmezse tam yoldan devam edilir.
2. Ona dokunsun, giriş yapsın ve istenirse hesabını bağlasın. Meta bu ekranda planının neleri kapsadığını gösterir: **Onayla** demeden önce birlikte okursunuz. Güncel planlar ve fiyatlar: https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/
3. Bu sırada `whatsapp/para-el-agente-de-meta.md` dosyasına kopyalanıp yapıştırılacak dört blok yaz: **Bilgi** (hizmetler, “sabit” işaretli fiyatlar, saatler, bölge, ödeme yöntemleri ve sık sorulan sorular), **Kişilik** (`contexto/voz.md` içindeki hitap ve ton), **Talimatlar** (“bu bilgilerde yoksa [ad] teyit edecek de”; “randevuları [ad] onaylar”; “en fazla 4 satır”) ve **Sohbeti bana ne zaman aktarsın** (şikâyetler, iadeler, acil durumlar, bir insanla konuşma istekleri).
4. Her bloğu yerine yapıştırsın ve uygulamanın deneme bölümünde beş soru sorsun: bir fiyat, bir saat, kartta olmayan bir şey, bir şikâyet ve “bir insanla konuşmak istiyorum”. Beşi de iyi çıkana kadar metinleri ayarla.
5. Yeni müşteriler için etkinleştirsin ve uzakta mesajını kapatsın; böylece her saatte ajan cevap verir. İlk günlerde sohbetleri okusun: değiştirmek istediğini sen metinde düzeltirsin.

Resmî bilgi: https://faq.whatsapp.com/291930066973116

## Adım 3 · Tam yol

İşletmenin WhatsApp'ı Meta'nın resmî API'sine bağlanır. Akış, internette çalışan **n8n** adlı araçta yaşadığı için bilgisayar kapalıyken de gece gündüz cevap verir. Geri kalanına kişi Telegram'dan cevap verir: mesajı kaydırır, yazar ve müşterisine WhatsApp'tan ulaşır.

**Neler kullanacak:**
- İşletme için, bir WhatsApp uygulamasında olmayan bir numara: ayrı bir SIM kart en rahatıdır. Şimdiki numarası telefonunda aynen kalır.
- Meta uygulaması. Yoksa önce `/configurar-meta`.
- n8n'de bir hesap: ücretsiz denemesi, sonra aylık planı var. Güncel fiyat: https://n8n.io/pricing/
- Meta'ya kayıtlı bir kart. Her numaranın her ay ücretsiz cevapları vardır; sonrakiler ülkeye göre ücretlendirilir. Güncel fiyatlar: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

### 3a · Bildirim botu
Yalnızca bunun için, `/configurar-telegram` botundan ayrı bir bot. Telegram'da **@BotFather** > `/newbot` > ad “[işletme] WhatsApp” > `bot` ile biten bir kullanıcı adı. Botun sohbetini açıp **Başlat**'a dokunsun. BotFather'ın verdiği anahtar n8n'e yapıştırılır (adım 3d).

Bildirimler sohbetinin numarasına gider. `/configurar-telegram` yapıldıysa bu numara kayıtlıdır. Yapılmadıysa **@userinfobot** botuna yazsın ve cevap olarak gelen numarayı sana versin (bu bir kullanıcı numarasıdır, anahtar değil): akış kartına `telegram_chat` olarak girer.

### 3b · Akış kartı
`whatsapp/flujos/mi-ficha.json` dosyasını `whatsapp/flujos/ficha-de-ejemplo.json` ile aynı biçimde yaz:
- Sorulan her şey için bir konu (fiyatlar, saatler, bölge, randevular, ödemeler ve her sık sorulan soru), `mis-respuestas.md` içindeki metinle.
- `palabras` içinde insanların yazdığı gibi: her konu için birkaç tane; her şeye uyan tek kelimeler yerine kısa ifadeler (“ne kadar”, “hangi günler”).
- Yalnızca “sabit” işaretli fiyatlar; diğerleri “… itibaren” diye.
- `modo`: `"mirando"`.

`python whatsapp/armar_flujo.py --revisar` çalıştır ve istediğini tamamla. Üç cevap göster: “Bu size benziyor mu?”.

### 3c · Kurmak
`python whatsapp/armar_flujo.py`, `whatsapp/flujos/mi-flujo-n8n.json` dosyasını hazırlar.

### 3d · n8n
1. **n8n.io** üzerinde hesabını açsın ve alanına girsin.
2. **Create workflow** > sağ üstteki **⋯** menüsü > **Import from File** > `mi-flujo-n8n.json` (klasöründe, `whatsapp/flujos` içinde).
3. **Örneklerle dene** çalıştırılır ve **Giden cevap** bloğunda her mesaja ne cevap verdiğine birlikte bakılır. Bir şeyi değiştirmek için: `mi-ficha.json` dosyasını düzeltir, 3c adımını tekrarlar ve `mi-ficha-para-pegar.txt` içeriğini **Kartım** bloğunun içine yapıştırırsın.
4. Anahtarlar n8n'e, her blokta **Credential > Create new credential** bölümüne yapıştırılır:
   - **Bir WhatsApp gelir** (WhatsApp OAuth): *Client ID* = App ID ve *Client Secret* = App Secret. Meta uygulamasında, **App settings > Basic** bölümündeler.
   - **WhatsApp ile cevapla** ve **Cevabımı gönder** (WhatsApp API): *Access Token* = kalıcı anahtar ve *Business Account ID*. İkisi de `/configurar-meta` ile alınır.
   - **Telegram blokları**: *Access Token* = 3a adımındaki botun anahtarı.
5. **Publish** (ya da **Activate**) düğmesine dokunulur.

Anahtarlar Meta'dan ya da BotFather'dan doğrudan n8n'e gider. Sohbette biri görünürse yenisini oluşturmasına eşlik et: böylece geçerli olan yalnızca onda olur.

### 3e · İlk konuşma
1. Başka bir telefondan işletme numarasına yazsın: “Merhaba, … ne kadar?”. **“mirando” modunda** müşteriye hiçbir şey gitmez: mesaj ve asistanın vereceği cevap kişiye Telegram'dan gelir.
2. O bildirimi kaydırıp bir cevap yazsın: diğer telefona ulaşmalı.
3. Mesaj n8n'e ulaşmazsa `python whatsapp/revisar_conexion.py --abrir` çalıştır: ayrı bir pencerede Meta bağlantısını kontrol eder ve tamamlar. Uygulamanın yayında olduğuna da bak (`/configurar-meta`, adım 4).

### 3f · Kendi kendine cevap versin
Bildirimleri birkaç gün okuduktan sonra cevapları beğendiğini söylediğinde: `modo` değerini `"solo"` yap, 3c adımını tekrarla ve `mi-ficha-para-pegar.txt` içeriğini **Kartım** bloğuna yapıştır > kaydet ve **Publish**.

Kişi Telegram'dan birine cevap verdiğinde asistan o sohbeti birkaç saatliğine ona bırakır. Bildirime “sen devam et” diye cevap verince yine asistan ilgilenir.

WhatsApp, her müşterinin son mesajından sonraki 24 saat içinde cevap vermeye izin verir. Daha sonra yazmak için kişi kendi telefonunu kullanır: bildirimde bağlantı vardır.

### 3g · Müşterileri, kendi klasöründe
n8n'de **Data tables > WhatsApp müşterileri > ⋯ > Download CSV**, sonra `python whatsapp/traer_clientes.py <dosya>`: her kişiyi `clientes-privado/seguimiento.csv` dosyasına ekler ve ertesi sabah `/manana` kime yazılacağını söyler.

### Bir de Claude düşünsün
Kartın cevapladığı ama başka sözlerle gelen sorular için. `mi-ficha.json` içinde `"usar_claude": true`; 3c adımını tekrarla, akışı içe aktar ve **Claude yazılımına sor** bloğuna harcama sınırı olan bir API anahtarı gir (`apis/LEEME.md`). Claude'un yazdığı, gitmeden önce kontrol edilir: kartta olmayan bir sayı geçiyorsa mesaj kişiye ulaşır.

## Fiyatlar değiştiğinde
Önce işletme kartı, sonra `mis-respuestas.md`, `para-el-agente-de-meta.md` ve `mi-ficha.json` (hangilerini kullanıyorsa); gerekeni yapıştırın. Hangi cevapların değiştiğini söyle.

## Her zaman
- Numara Meta'nın resmî yollarıyla, bu rehberdekilerle bağlanır: böylece her zaman güvendedir.
- `decisiones/registro.md` içine not et: “[tarih] · WhatsApp: [yol] çalışıyor”.
