# WhatsApp cevaplarım

`whatsapp` Skill'i bunu `contexto/ficha-del-negocio.md` dosyasından doldurur. Hepsi sizin tonunuzda (`contexto/voz.md`). Her cevap kısa: 2 ila 5 satır, en fazla bir emoji. İşletme kartında bir şey değişirse “cevaplarımı güncelle” deyin.

## İşletme profili

- **Ad:** [işletmenin adı]
- **Açıklama (en fazla 139 karakter):** [ne yaptığınız ve kimin için, tek cümlede]
- **Kategori:** [WhatsApp listesindeki en yakın olan]
- **Adres:** [ya da “online hizmet”]
- **Çalışma saatleri:** [işletme kartından]
- **Web sitesi ya da sosyal medya:** [işletme kartından]

## Karşılama mesajı

> [Tipik selamlama]. Ben [işletmenin adı]'ndan [ad]. Size nasıl yardımcı olabileceğimi yazın, en kısa sürede dönüş yapayım. Daha hızlı gitmek isterseniz: 1️⃣ fiyatlar · 2️⃣ saatler ve konum · 3️⃣ randevu almak / teklif istemek.

## Uzakta mesajı

> Merhaba! [işletmenin adı]'na yazdığınız için teşekkürler. Şu anda kapalıyız ([işletme kartındaki saatler]). Sorunuzu bırakın, [bir sonraki iş günü ilk iş] cevap vereyim. Acilse: [ne yapılacağı ya da “yine de yazın, en kısa sürede bakarız”].

## Hızlı yanıtlar (kısayol → metin)

| Kısayol | Ne zaman | Metin |
|---|---|---|
| `/precios` | Ne kadar olduğunu soruyorlar | [İşletme kartındaki “sabit” fiyatlı hizmetlerin kısa listesi. Yaklaşık fiyatlar: “… itibaren”. Kapanış: “Size özel bir teklif hazırlamamı ister misiniz?”] |
| `/horarios` | Saatler | [işletme kartındaki saatler] |
| `/ubicacion` | Nerede olduğunuz | [adres + “konumu size gönderiyorum” ya da “online çalışıyoruz / X bölgesinde eve geliyoruz”] |
| `/turno` | Randevu ya da ziyaret istiyorlar | [2 ya da 3 gün ve saat seçeneği isteyin ya da varsa randevu linkinizi verin. “Not aldığım anda onaylayacağım.”] |
| `/presupuesto` | Teklif istiyorlar | [Fiyat verebilmek için ihtiyacınız olan 3 soru. “Bununla teklifi size [süre] içinde gönderirim.”] |
| `/pago` | Nasıl ödenir | [işletme kartındaki ödeme yöntemleri ve kapora] |
| `/datos` | Havale/EFT için banka bilgileri | [IBAN, hesap sahibi; yalnızca bunları genelde WhatsApp'tan veriyorsanız] |
| `/faq1` | [sık sorulan soru 1] | [cevap] |
| `/faq2` | [sık sorulan soru 2] | [cevap] |
| `/faq3` | [sık sorulan soru 3] | [cevap] |
| `/faq4` | [sık sorulan soru 4] | [cevap] |
| `/faq5` | [sık sorulan soru 5] | [cevap] |
| `/confirmo` | Bir randevuyu ya da işi onaylıyorsunuz | [“Her şey tamam, [gün] günü saat [saat]'te [yer]'de buluşuyoruz. Bir şey değişirse lütfen [24 saat] önceden haber verin.”] |
| `/recordatorio` | Bir gün önce | [“Yarın, [gün], saat [saat]'te [randevumuz/ziyaretimiz] olduğunu hatırlatmak istedim. Teyit edelim mi?”] |
| `/cobro` | Bir ödemenin vadesi geldi | [`plantillas/tareas.md` içindeki örnek, uyarlanmış] |
| `/seguimiento` | Teklif gönderdiniz ve cevap gelmedi | [“Merhaba [ad], teklife bakma fırsatınız oldu mu? Sorularınız varsa birlikte üzerinden geçebiliriz. [tarih] tarihine kadar geçerli.”] |
| `/gracias` | Bir işi bitirdiniz | [teşekkür + `plantillas/resenas.md` içindeki yorum isteği] |
| `/nose` | Cevabı bilmiyorsunuz | [“Güzel soru. Kontrol edip size birazdan yazayım, olur mu?”] |
| `/reclamo` | Biri şikâyet ediyor | [“Bunun yaşanmasına üzüldüm. Tam olarak ne olduğunu anlatın, bugün çözelim.” Ve devamını elle yürütürsünüz.] |

İsterseniz kısayolların Türkçe adları olabilir (`/fiyatlar`, `/saatler`…): onları burada ve WhatsApp Business'ta aynı anda değiştirin.

## Asistanın buraya yazmadıkları

- İşletme kartında olmayan fiyatlar.
- Sonuç vaatleri, sizin elinizde olmayan süreler, teşhisler.
- Müşteri bilgileri.
