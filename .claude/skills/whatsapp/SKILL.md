---
name: whatsapp
description: WhatsApp'ın işletme kartındaki fiyatlar, saatler ve konuşma tarzıyla cevap vermesini sağlar. Biri “WhatsApp cevaplarımı hazırla”, “kendi kendine cevap veren WhatsApp”, “karşılama mesajı”, “hızlı yanıtlar”, “WhatsApp botu istiyorum”, “akışın kartını hazırla”, “bot prompt'unu hazırla” dediğinde kullan. 1. seviye whatsapp/mis-respuestas.md dosyasını yazar; 2. seviye Make, Zapier ya da n8n için akış kartını; 3. seviye Claude'lu bot prompt'unu. Hesap bağlamaz ve token'larla uğraşmaz.
---

# Cevap veren WhatsApp

Önce `whatsapp/LEEME.md` (üç seviye) ve `contexto/ficha-del-negocio.md` dosyalarını oku. Kartta fiyatlarda, saatlerde ya da sık sorulan sorularda [köşeli parantez] varsa dur ve önce o bilgiyi iste: boşlukları olan bir bot uydurur.

## 1. seviye · “WhatsApp cevaplarımı hazırla”

1. `contexto/voz.md` dosyasını (hitap, ton, selamlama, kullanılmayan kelimeler) ve oraya yapıştırılmış gerçek mesajı oku.
2. `whatsapp/mis-respuestas.md` dosyasının tamamını doldur: profil, karşılama, uzakta mesajı ve hızlı yanıtlar tablosu. Kurallar:
   - Her cevap 2 ila 5 satır. Telefonda okunur. En fazla bir emoji ve yalnızca ses tonu emoji kullanıyorsa.
   - **Fiyatlar:** yalnızca karttakiler. “Yaklaşık” olanlar “… itibaren” diye yazılır. Fiyat yoksa `/precios` tekliflerin nasıl hazırlandığını ve ne kadar sürdüğünü söyler.
   - **Kısayollar:** tek kelime, Türkçe karakter ya da boşluk olmadan. Karttaki sık sorulan sorular `/faq1`… yerine onları adlandıran bir kısayol alır (`/otopark`, `/sigorta`).
   - Kartın bir insana bıraktığı konuların `/reclamo` ya da `/nose` dışında otomatik cevabı yoktur.
   - “Değerli müşterimiz” yok, vaat yok, teşhis yok.
3. Karşılamayı, uzakta mesajını ve 3 cevabı göster ve sor: “Bu size benziyor mu? Neyi değiştirirdiniz, söyleyin.” Ayarla ve kaydet.
4. Onları nasıl yapıştıracağını (`whatsapp/LEEME.md`, 1. seviye, 1-7. adımlar) 5 satırda ve 1. videonun bunu gösterdiğini söyle.
5. `decisiones/registro.md` içine not et: “[tarih] · WhatsApp cevapları v1 karttan hazırlandı”.

## 2. seviye · “Akışın kartını hazırla”

`whatsapp/flujos/ficha-del-flujo.md` dosyasını şunlarla yaz:

1. **Dal tablosu:** her hızlı yanıt için küçük harfle ve Türkçe karakter olmadan anahtar kelimeler (dal başına en az 5, insanların kullandığı varyantlarla: “ne kadar”, “fiyat?”, “kaca yapiyorsunuz”).
2. Her cevabın **tam metni** (`mis-respuestas.md` dosyasından kopyalanmış).
3. **Kırmızı liste:** otomatik cevaplanmayan kelimeler (şikâyet, iade, dolandırıcılık, acil, ağrı, şikâyet edeceğim…) ve akışın ne yaptığı (acil bildirim).
4. **Tablo alanları:** `plantillas/seguimiento-clientes.csv` içindeki sütun adları, akış sabah bildirimiyle aynı şekilde yazsın diye.
5. İşletme sahibine **hangi bildirimin** nereye geldiği (Telegram, e-posta ya da tablo), zaten kullandığına göre (`contexto/sobre-mi.md`).

Sonra isterse `whatsapp/flujos/flujo-faq.md` boyunca blok blok yol göster. **Token'lar, kimlikler ve anahtarlar Make, Zapier ya da n8n içine yapıştırılır; birini sohbete yapıştırırsa oradan silmesini ve Meta'da değiştirmesini söyle** (sohbetteki bir token sızmış sayılır).

## 3. seviye · “Bot prompt'unu hazırla”

1. `whatsapp/flujos/prompt-del-bot.md` dosyasını kartla doldur. “BİLDİĞİN TEK ŞEYLER” bloğu yalnızca kartta olanı, kelimesi kelimesine içerir.
2. Kendin dene: 15 müşteri mesajı al (uydurma ama gerçekçi, adsız), prompt'un vereceği gibi cevapla ve mesaj → cevap ya da DERIVAR (bir insana devret) tablosunu göster. Kartta olmayanlar ve tuzak olanlar DERIVAR vermelidir.
3. Gölge haftasını ve anahtardaki harcama limitini açıkla (`apis/LEEME.md`). Bu asistan anahtarı istemez ve burada saklanmaz.

## Bakım

- “Fiyatları değiştirdim” → önce kartı güncelle, sonra `mis-respuestas.md` dosyasını ve varsa `ficha-del-flujo.md` ile `prompt-del-bot.md` dosyalarını yeniden oluştur. Hangi cevapların değiştiğini söyle.
- Ayda bir: “hangi yeni sorular çıktı?” → karta ve cevaplara eklenir.

## Bu Skill'in yapmadıkları

- WhatsApp'ı okumaz ya da mesaj göndermez: bağlayıcı yok. Geleni siz görürsünüz (ya da 2. seviye akış size bildirir).
- Meta'da ya da Make'te hesap oluşturmaz. Yol gösterir, işlem yapmaz.
- Fiyat ya da kural uydurmaz.
