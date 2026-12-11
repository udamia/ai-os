# Fiyatlarınızla, saatlerinizle ve konuşma tarzınızla cevap veren bir WhatsApp

Bunu asistanınız yanınızdayken, adım adım yapmak için `/configurar-whatsapp` yazın: içe aktarılmaya hazır akışı da getirir.

Üç seviye. 1. seviyeyle başlayın: yarım saat sürer ve tekrar eden mesajların %80'ini karşılar. 2. ve 3. seviyeler mesaj hacmi bunu gerektirdiğinde içindir.

| Seviye | Ne yapar | Neye ihtiyaç duyar | Ne kadar sürer |
|---|---|---|---|
| **1 · Hazır cevaplar** | WhatsApp Business insanları kendiliğinden karşılar, siz yokken bunu söyler, siz de asistanınızın işletme kartınızdan yazdığı kısayollarla (`/precios`, `/turno`) cevap verirsiniz | **WhatsApp Business** uygulaması (ücretsiz) ve eksiksiz işletme kartınız | 30 dakika |
| **2 · Gerçek otomasyon** | Her mesajı alan, yalnızca sık sorulan soruları kendisi cevaplayan, gerisini size ileten ve müşteriyi tablonuza kaydeden bir akış | **Resmi WhatsApp API'si** (Meta) ve kod gerektirmeyen bir araç (Make, Zapier ya da n8n) | Bir öğleden sonra, artı Meta'nın onayı |
| **3 · Düşünen** | 2. seviyedeki akış, ama cevapları sizin koyduğunuz sınırlar içinde, işletme kartınızı kullanarak Claude yazar | 2. seviyedeki her şey artı bir Claude API anahtarı (`apis/`) | Bir öğleden sonra daha |

**Üç seviyede de sabit kuralınız:** bot yalnızca `contexto/ficha-del-negocio.md` içinde olanı cevaplar. Fiyatlar, şikâyetler, acil durumlar ve orada olmayan her şey bir insana gider. Asla uydurmaz, asla söz vermez, asla kart bilgisi istemez.

---

## 1. seviye · Hazır cevaplar (bugün)

### Asistanın sizin için hazırladıkları

Ondan şunu isteyin: **“WhatsApp cevaplarımı hazırla”** (`whatsapp` Skill'i). Sizin tonunuzda ve bilgilerinizle `whatsapp/mis-respuestas.md` dosyasını şunlarla bırakır:

- **karşılama mesajı** (yalnızca biri ilk kez yazdığında gönderilir),
- **uzakta mesajı** (çalışma saatleriniz dışında),
- kısayollarıyla **10 ila 20 hızlı yanıt**: `/precios`, `/horarios`, `/ubicacion`, `/turno`, `/pago`, `/presupuesto`, `/gracias`, `/seguimiento` ve sık sorulan sorularınız için olanlar,
- **bilmediği şey için cevap** (“Bunu size birazdan teyit edeceğim”) ve
- **profil metni** (açıklama, saatler, adres, web sitesi).

Kısayolları Türkçe kelimelerle yeniden adlandırabilirsiniz (`/fiyatlar`, `/saatler`, `/randevu`…): yalnızca sizin sohbete yazmanız içindir.

### WhatsApp Business'a nasıl yapıştırılır

Menüler Android ile iPhone arasında biraz değişir; bir ad tutmuyorsa en yakın olanı arayın.

1. **WhatsApp Business'ı kurun** (ayrı bir uygulamadır; mevcut numaranızla ya da yeni bir numarayla kullanabilirsiniz). Açtığınızda profili `mis-respuestas.md` içindeki metinle doldurun.
2. **Üç noktaya** (Android) ya da **Ayarlar**'a (iPhone) dokunun > **İşletme araçları**.
3. **Karşılama mesajı:** “Karşılama mesajı gönder” seçeneğini açın, metni yapıştırın, “Herkes” ya da yeni kişileri seçin.
4. **Uzakta mesajı:** “Uzakta mesajı gönder” seçeneğini açın, metni yapıştırın ve işletme kartınızdaki saatlerle **Özel program** seçin.
5. **Hızlı yanıtlar:** **+** simgesine dokunun, metni yapıştırın, kısayolu yazın (eğik çizgi olmadan: `precios`) ve kaydedin. Her biri için tekrarlayın. Sohbette `/` yazdığınızda görünürler.
6. **Etiketler** (isteğe bağlı, çok kullanışlı): “Yeni”, “Teklif gönderildi”, “Tahsil edilecek”, “Müşteri” oluşturun. `clientes-privado/seguimiento.csv` dosyasının aynısıdırlar.
7. **Katalog** (sabit fiyatlı ürün ya da hizmet satıyorsanız): **İşletme araçları > Katalog**. Yalnızca işletme kartının “sabit” dediklerini ekleyin.

📹 **Video 1 · “10 dakikada WhatsApp cevaplarınız”** (60 sn): karşılama mesajını, uzakta mesajını ve üç hızlı yanıtı yapıştıran bir telefon ekran kaydı. *[yer tutucu]*

### Gelenlerle ne yaparsınız

Her sabah (`manana` Skill'i) WhatsApp'a bakarsınız: kısayolla cevap verdiğiniz iş bitmiştir; teklif isteyen `seguimiento.csv` dosyasına eklenir (“[ad]'ı ekle, X için teklif istedi”); bir şikâyete aynı gün, sakin bir şekilde elle cevap verilir (ton `plantillas/resenas.md` içinde).

---

## 2. seviye · Kod yazmadan gerçek otomasyon

### Başlamadan önce: resmi API nedir ve ne kadara mal olur

- WhatsApp Business uygulaması **dışarıdaki hiçbir şeye bağlanmaz.** Bir akışın mesajları okuyup cevaplayabilmesi için **WhatsApp Business Platform** gerekir (Meta'nın API'si, Cloud API olarak da bilinir). Meta hesabınızla ve WhatsApp'ta kullanılmayan bir telefon numarasıyla **developers.facebook.com** üzerinden ücretsiz etkinleştirilir (ya da mevcut numaranızı taşırsınız ve o numara için telefon uygulamasını kaybedersiniz).
- **Maliyetler (30/11/2026 tarihinde Meta'nın resmi fiyat sayfasından kontrol edildi):** müşterinin size gönderdiği mesajlar ücretsizdir. Son mesajından sonraki 24 saat içinde sizin cevaplarınız “hizmet” mesajıdır: her numaranın **ayda 1.000 ücretsiz hizmet mesajı** vardır; **1 Ekim 2026**'dan itibaren bu sınırın üstündekiler ücretlendirilir. Sizin başlattığınız mesajlar (hatırlatmalar, kampanyalar) her zaman mesaj başına, ülkeye göre ücretlendirilir; Meta tarafından **onaylanmış bir şablon** ve kayıtlı bir kart gerektirir. Yalnızca cevap veren küçük bir işletme neredeyse her zaman ücretsiz kotada kalır. Karar vermeden önce o sayfanın “Rate cards” bölümünde ülkenizin tarifesine bakın.
- API'den kaçınmayı vaat eden “resmi olmayan” QR kodlu bağlantıları **kullanmayın**: Meta bu yüzden numaraları engeller.

### Kod gerektirmeyen üç araç

| Araç | Artıları | Eksileri | Kimin için |
|---|---|---|---|
| **Make** | WhatsApp Business Cloud modülü hazır; görsel; denemek için ücretsiz plan | Büyüdükçe işlem başına ödersiniz | Çoğu kişi: buradan başlayın |
| **Zapier** | Kurulumu en hızlısı; binlerce uygulama | Büyüdükçe en pahalısı; WhatsApp ücretli planlarda “Webhooks” üzerinden gider | Zaten kullanıyorsanız |
| **n8n** | Hacimle en ucuzu; kendi sunucunuzda barındırılabilir | Biraz daha beceri ister; WhatsApp düğümü resmidir | Onu kuracak biri varsa ya da zaten n8n cloud için ödüyorsanız |

Daha da basit bir seçenek: bir **ortak gelen kutusu platformu** (birkaç tane var; ülkenizde “küçük işletmeler için WhatsApp gelen kutusu” diye arayın). Aylık bir ücretle size bağlı numarayı, otomatik cevapları ve etiketleri verir, Make'e dokunmazsınız. Esneklik kaybedersiniz ve her ay ödersiniz ama hiçbir şey kurmazsınız.

### Kurduğunuz akış (üç araçta da aynı)

Adım adım `flujos/flujo-faq.md` içinde. Kısaca:

1. **Tetikleyici:** numaraya bir mesaj gelir (WhatsApp Cloud API webhook'u).
2. **Filtre:** açık bir sohbeti olan bilinen bir müşteriyse devam eder; ilk kez yazıyorsa karşılama mesajını gönderir.
3. **Sınıflandırma:** soru sık sorulanlardan birine uyuyor mu? (anahtar kelimelerle: “fiyat”, “saat”, “nerede”, “randevu”, “ödeme”). Uyuyorsa `mis-respuestas.md` içindeki metinle cevap verir.
4. **Uymuyorsa:** “Bunu size birazdan teyit edeceğim” diye cevap verir ve müşterinin mesajıyla **size haber verir** (Telegram, e-posta ya da tablonuzda bir satır).
5. **Kayıt:** her yeni sohbet takip tablonuza (Google E-Tablolar ya da CSV) bir satır ekler.
6. **Asla:** ödeme almaz, süre sözü vermez, işletme kartında olmayan fiyat vermez, şikâyetlere cevap vermez.

📹 **Video 2 · “Make'te baştan sona akış”** (60 sn, hızlandırılmış): senaryonun oluşturulması, WhatsApp webhook'u, anahtar kelime filtresi, cevap ve bildirim. *[yer tutucu]*

### Asistandan ne istersiniz

- “WhatsApp akışının kartını hazırla” → işletme kartınızdan alınmış, her sık sorulan soru için anahtar kelimeleri, her cevabın metnini ve devretme kuralını içeren `flujos/ficha-del-flujo.md`.
- “WhatsApp API'sini etkinleştirmem için bana yol göster” → developers.facebook.com üzerinde sizi adım adım götürür, **sohbete hiçbir token yapıştırmadan**: token'lar Make/n8n içine gider, asla bu klasöre değil.

---

## 3. seviye · Düşünen (cevapları Claude yazar)

2. seviyeyle aynı, ama 3. adımda anahtar kelimeler yerine müşterinin mesajı içinde işletme kartınızın ve katı kuralların bulunduğu **bot prompt'uyla** (`flujos/prompt-del-bot.md`) API üzerinden Claude'a gider. Claude cevabı ya da `DERIVAR` (devret) kelimesini döndürür ve akış buna göre hareket eder.

- API anahtarı: harcama limitiyle oluşturun ve bu klasöre değil **Make/n8n içine** kaydedin (`apis/LEEME.md` nasıl oluşturulacağını ve limitin nasıl konacağını anlatır).
- Maliyet: kısa bir cevap bir kuruşun çok küçük bir kısmına mal olur. Ayda 300 mesajla bir kahve parasından biraz fazla.
- **Önce gölge modunda:** Claude'un cevabı yazdığı ama akışın onu müşteri yerine **size gönderdiği** bir hafta. 20 ya da 30 tanesini okursunuz, prompt'u düzeltirsiniz ve ancak ondan sonra cevap vermesine izin verirsiniz.
- Müşteri ısrar etse bile botun asla yapmadıkları: işletme kartı dışında fiyat vermek, randevu onaylamak (onu siz ya da takviminiz yaparsınız), “bunu randevuda konuşuruz” ötesinde sağlık, para ya da hukuk konularına girmek.

📹 **Video 3 · “Bir hafta gölge modunda, sonra kendi başına”** (45 sn): botun ne cevap vereceğini okumak ve prompt'u düzeltmek. *[yer tutucu]*

---

## Hep sorulan sorular

- **Kişisel WhatsApp'ımı kaybeder miyim?** Hayır. WhatsApp Business aynı telefonda başka bir numarayla ya da mevcut numaranızla durabilir (kişisel hesabınız başka bir numaraya geçer). API için (2. seviye) yalnızca işletmeye ait bir numara daha iyidir.
- **Müşteri tuhaf bir şey yazarsa?** Bot “Bunu size birazdan teyit edeceğim” der ve size haber verir. Uydurma bir cevaptan kısa ve doğru bir cevap iyidir.
- **Kampanya gönderebilir miyim?** Evet, Meta'nın onayladığı şablonlarla ve mesaj başına ödeyerek, yalnızca almayı kabul etmiş kişilere (İYS ve KVKK kurallarına dikkat). Dikkatli yapın: engellemeler numaranın kalite puanını düşürür.
- **Müşteri bilgileri ne olacak?** WhatsApp'ta ve tablonuzda kalır. Onları `clientes-privado/` dışında bu klasöre kopyalamayın.
