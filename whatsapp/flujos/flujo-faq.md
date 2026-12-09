# Sık sorulan soruları cevaplayan WhatsApp akışı

Make, Zapier ya da n8n için çalışır: blokların adları değişir, mantık aynıdır. Kurmadan önce, metinlerinizi ve anahtar kelimelerinizi içeren `ficha-del-flujo.md` dosyasına sahip olmak için asistandan “akışın kartını hazırla” diye isteyin.

## Önce elinizde olması gerekenler

1. Facebook ya da Meta Business hesabınızla bir **Meta for Developers hesabı** (developers.facebook.com).
2. **WhatsApp** ürünü eklenmiş “Business” türünde bir **uygulama**. Orada şunları görürsünüz: **test numarası** (her şeyi ücretsiz kurmanızı sağlar), **phone number ID** (telefon numarası kimliğiniz), **token** (önce geçici bir tane; sonra Meta Business Suite'teki bir “system user” üzerinden kalıcı bir tane) ve **Webhooks** ekranı.
3. O uygulamada doğrulanmış **gerçek numaranız** (akış test numarasıyla çalıştıktan sonra).
4. **Make** (ya da Zapier veya n8n) üzerinde bir hesap.
5. Bir takip **tablosu** (Google E-Tablolar) ya da `clientes-privado/` içindeki CSV.

**Kural:** token ve telefon kimliği bağlantıda, **Make/n8n içine** yapıştırılır. Asla asistanınızla bir sohbete ya da bu klasöre değil.

## Bloklar, sırasıyla

### 1 · Tetikleyici: “bir mesaj geldi”

- **Make:** *WhatsApp Business Cloud > Watch Events* modülü (webhook'u oluşturur). Size verdiği URL'yi kopyalayın ve Make'in gösterdiği “verify token” ile birlikte Meta > WhatsApp > Configuration > Webhooks bölümüne yapıştırın. `messages` alanını işaretleyin.
- **n8n:** *WhatsApp Trigger* düğümü (aynı işlem).
- **Zapier:** *Webhooks by Zapier > Catch Hook* ve URL'yi Meta'ya yapıştırırsınız.

Telefonunuzdan test numarasına mesaj göndererek deneyin: akışta metin ve gönderenin numarasıyla görünmelidir.

### 2 · Filtre: bir insandan gelen metin mesajı mı?

Yalnızca `type = text` olanları geçirin. Teslim onayları ve durumlar da webhook üzerinden gelir ve cevap gerektirmez. Ses kaydı ya da görselse: `/nose` ile cevap verin (“Bunu birazdan okuyacağım”) ve size haber versin.

### 3 · İlk kez mi yazıyor?

Numarayı tablonuzda arayın (*Google Sheets > Search rows*). Yoksa:
- `mis-respuestas.md` içindeki **karşılama mesajını** gönderin,
- satırı tabloya ekleyin (`cliente` = profil adı, `ultimo_contacto` = bugün, `estado` = abierto, `notas` = ilk mesaj).

### 4 · Anahtar kelimelere göre sınıflandırma (Make'te “Router”, n8n'de “Switch”, Zapier'de “Paths”)

Her sık sorulan soru için bir dal. Her dalın kelime listesi vardır (küçük harfle ve Türkçe karakter olmadan yazın: ş→s, ı→i, ğ→g, ç→c, ö→o, ü→u; akış da metni böyle karşılaştırır):

| Dal | Metin şunları içeriyorsa… | Şununla cevap verir |
|---|---|---|
| fiyatlar | fiyat, ne kadar, kac para, ucret, tutar | `/precios` |
| saatler | saat, acik, kapali, ne zaman, mesai | `/horarios` |
| konum | nerede, adres, konum, nasil gelirim | `/ubicacion` |
| randevu | randevu, rezervasyon, ayirt, ziyaret, gelebilir misiniz | `/turno` |
| ödeme | odeme, ode, havale, eft, kart, taksit, nakit | `/pago` |
| faq1… | [işletme kartınızdan kelimeler] | `/faq1`… |
| teşekkür | tesekkur, sagol, harika, super, tamam | kısa `/gracias` |
| **kalanlar** | yukarıdakilerin hiçbiri | `/nose` + **size haber ver** (6. blok) |

Metin **“sikayet”, “iade”, “dolandirici”, “kotu”, “acil”** içeriyorsa: `/reclamo` dışında otomatik hiçbir şey göndermez ve size acil işaretiyle haber verir.

### 5 · Cevap

*WhatsApp Business Cloud > Send a Message* modülü, metin türü, gönderenin numarasına. Son mesajından sonraki 24 saat içinde onaylı bir şablona ihtiyacınız yoktur.

### 6 · Cevaplayamadıklarını size bildirme

Zaten hangisini kullanıyorsanız:
- **Telegram:** sohbetinize *Telegram Bot > Send a Message* modülü (botu @BotFather ile oluşturun ve token'ı buraya değil Make'e kaydedin).
- **E-posta:** kendinize *Gmail > Send an Email*, konu “Cevapsız WhatsApp: [ad]”.
- **Tablo:** “Cevaplanacaklar” adlı bir sayfada yeni bir satır.

Bildirim şunları içerir: ad, numara, saat ve mesajın tam metni. Sizin içindir: başka kimseye gitmez.

### 7 · Kayıt

Her mesajda tabloda `ultimo_contacto` = bugün olarak güncelleyin. Dal “randevu” ya da “teklif” ise `proximo_paso` = “randevuyu onayla” / “teklif gönder” ve `fecha_proximo` = bugün yapın. Böylece sabah bildirimi (`manana` Skill'i) siz hiçbir şey yapmadan onu size getirir.

## Açmadan önce deneyin

1. **Test numarasıyla** kendinize 10 farklı mesaj gönderin: her dal için bir tane ve hiçbirine uymayan üç tane. Her biri beklenen cevabı almalı ve üç “tuhaf” mesaj size bildirim göndermelidir.
2. “İade istiyorum”, “bu dolandırıcılık” gönderin: `/reclamo` dışında otomatik hiçbir şey göndermez ve size acil olarak haber verir.
3. Bir ses kaydı gönderin: `/nose` ile cevap verir ve size haber verir.
4. Gerçek numaraya geçin. Bir hafta boyunca her bildirime bir insanın baktığı şekilde bırakın.

## Düşünmesini istediğinizde (3. seviye)

**Kalanlar** dalında, `/nose` öncesine `prompt-del-bot.md` içindeki prompt'la Claude API'sine giden bir HTTP modülü ekleyin (anahtarı limitle oluşturmak için `apis/LEEME.md`; anahtar Make'e kaydedilir). Cevap `DERIVAR` ise `/nose` ve bildirimle devam edin; değilse metni gönderin. Önce bir hafta gölge modunda: Claude'un cevabı müşteriye değil size gelir.
