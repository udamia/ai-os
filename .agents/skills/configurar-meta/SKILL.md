---
name: configurar-meta
description: Kişiyle birlikte, WhatsApp'ı ve Instagram'ı bu İkinci Beyin'e bağlayan kendi Meta uygulamasını izinleri, anahtarları ve denemesiyle oluşturur. Yalnızca /configurar-meta komutu yazıldığında kullanılır (Codex'te $configurar-meta). Sohbette Meta'dan söz etmek onu başlatmaz.
disable-model-invocation: true
---

# Meta uygulamanız

Araçları WhatsApp ve Instagram ile konuşabilsin diye işletmesinin adına, kendisine ait bir geçiş kartıdır. Bir kez kurulur, ikisinde de işe yarar. Oluşturmak ücretsizdir.

**Nasıl çalışırsın:** her mesajda bir adım. Hangi adrese gireceğini, düğmenin adını ve iyi gittiğinde ne görmesi gerektiğini söylersin. Her düğmeyi sade sözlerle, birer birer açıkla. Ekranda farklı bir şey varsa ne yazdığını anlatsın ya da anahtarların görünmediği bir ekran görüntüsü göndersin.

Tek bir şey sor: “WhatsApp için mi, Instagram için mi, yoksa ikisi için mi istiyorsunuz?” ve yalnızca gerekeni yap. İlerleme `contexto/mi-app-de-meta.md` içinde: uygulamanın adı, App ID, kimlikler ve yapılan adımlar. Anahtarlar oraya yazılmaz.

## Adım 1 · Geliştirici hesabı
1. https://developers.facebook.com > **Get Started** (zaten varsa **My Apps**), her zamanki Facebook'uyla.
2. Koşulları kabul eder, telefonunu doğrular ve herhangi bir rol seçer.

## Adım 2 · Meta'daki işletmesi
https://business.facebook.com > **Hesap oluştur**: işletmenin adı, kendi adı ve e-postası. Zaten reklam veriyor ya da bir sayfa yönetiyorsa büyük olasılıkla vardır: o kullanılır.

## Adım 3 · Uygulama
1. https://developers.facebook.com/apps > **Create app**. Ad (“[işletme] asistanı”) ve e-posta.
2. Ne için kullanılacağı (**Use cases**): **Connect with customers through WhatsApp** ve Instagram istiyorsa Instagram'a ait olan (içerik yayınlama ve mesajlar). İkincisi gri görünüyorsa sonradan **Use cases > Add use case** bölümünden eklenir; listede yoksa **Other > Business** ile ikinci bir uygulama açılır ve oraya **Instagram** ürünü eklenir.
3. İşletmesini seçer (Adım 2) > **Create app**.
4. **App ID** bilgisini `contexto/mi-app-de-meta.md` içine not et.

## Adım 4 · Yayına almak
Müşterilerinden mesaj alabilmesi için uygulamanın yayında olması gerekir. Meta; gizlilik politikası, koşullar ve bir simge içeren bir sayfa ister.
1. `landing/privacidad.html` ve karttaki bilgilerle `trabajos/landing/privacidad.html` dosyasını hazırla. Göster ve satış sayfası gibi yayınla (`landing/publicar.md`).
2. **App settings > Basic:** **Privacy Policy URL** ve **User data deletion** için bu adres; **Terms of Service URL** için aynı adresin sonunda `#terminos` olan hali; **App icon** için logosuyla 1024 × 1024 bir kare; **Category** için kendi sektörü. **Save changes**.
3. **Publish > Go live** menüsü. Meta işletmenin doğrulanmasını isterse hangi belgelerin ekleneceğini aynı panel söyler; inceleme sürerken her şey deneme numarasıyla denenebilir.

## Adım 5 · WhatsApp
1. Uygulamada: **WhatsApp > API Setup**. Meta bir deneme numarası oluşturur. **To** bölümüne telefonunu ekleyip **Send message** düğmesine dokunsun: ona bir mesaj gelir.
2. Kendi numarası: **Add phone number**; SMS ya da arama alan ve bir WhatsApp uygulamasında olmayan bir numarayla. İşletmenin adı ve gelen kod.
3. `contexto/mi-app-de-meta.md` içine **Phone number ID** ve **WhatsApp Business Account ID** (**Messaging account ID** diye de geçebilir) bilgilerini not et.
4. Kart: https://business.facebook.com/latest/billing_hub > WhatsApp hesabı > ödeme yöntemi ekle. Güncel fiyatlar: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. Kalıcı anahtar: https://business.facebook.com/settings > **Sistem kullanıcıları > Ekle** (yönetici rolü) > **Varlık ata**: uygulaması, WhatsApp hesabı ve ayrı görünüyorsa mesajlaşma hesabı, tam kontrolle > `business_management`, `whatsapp_business_messaging` ve `whatsapp_business_management` izinleriyle **Jeton oluştur**, son kullanma **Asla**. Kopyalar ve doğrudan n8n'e yapıştırır (`/configurar-whatsapp`, adım 3d).
6. `python whatsapp/revisar_conexion.py --abrir` çalıştır: ayrı bir pencerede numarasını etkinleştirir (6 haneli bir PIN seçmesini ister), her şeyin bağlı olduğunu kontrol eder ve eksik olanı tamamlar.

## Adım 6 · Instagram
1. Uygulamada: **Instagram > API setup with Instagram login**. 1. bölümde içerik yayınlama izinleri bulunmalı (`instagram_business_content_publish`).
2. **Add account**: profesyonel Instagram hesabıyla girer ve kabul eder. Hesap herkese açık olmalı.
3. **Generate token**: o anahtarla `/configurar-instagram`, adım 3 ile devam edilir.

## Adım 7 · Instagram ve Messenger mesajları
**Meta Business Suite > Gelen Kutusu > Otomasyonlar** bölümünde ayarlanır: ilk mesaja cevap ve sık sorulan sorular, `whatsapp/mis-respuestas.md` içindeki metinlerle. Resmî rehber: https://www.facebook.com/business/help/318238182723007

## Bitince
Nelerin bağlandığını üç satırda göster. `contexto/mis-opciones.md` içine `- [x] /configurar-meta` ekle ve `decisiones/registro.md` içine not et: “[tarih] · Meta uygulaması oluşturuldu”.

Resmî rehberler: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
