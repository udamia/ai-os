---
name: ver-opciones
description: Bu İkinci Beyin'e eklenebilecek her şeyi, komutlarıyla birlikte sade kartlar halinde gösterir ve kişinin zaten kullandıklarını ✅ ile işaretler. Biri “/ver-opciones”, “seçenekleri göster”, “menü” ya da “bununla başka ne yapabilirim” yazdığında kullan. Eğik çizgi olmadan bir ayar istediklerinde de (“WhatsApp'ı ayarla”, “configurar-instagram”) doğru komutu söylemek için kullan.
---

# Seçenekleri görmek

1. `python herramientas/opciones.py` çalıştır (Mac'te `python3`).
2. Kartları eksiksiz ve bu sırayla, emojileriyle ve göründüğü yerde ✅ ile göster. Komutları başlarındaki eğik çizgiyle yaz.
3. Tek bir satırla bitir: “Bunlar klasörünüzdeki `opciones.html` dosyasında da var: çift tıkla açılır.”

Kartlar göz önünde kalır; ne zaman kullanacağına kişi karar verir. Hangisini istediğini sorma, başlamayı önerme. Hiçbirinde ✅ yoksa yorum yapmadan göster, yeter.

Python yoksa `herramientas/opciones.py` içindeki `FICHAS` listesini oku ve yine de göster.

Bir ayar, programın görebileceği bir iz bırakmadan bittiğinde (e-posta, ajanlar, asistanlar, telefon, yedek, ürün, meta, uzman), onu yapan Skill `contexto/mis-opciones.md` dosyasına bir satır ekler: `- [x] /configurar-correo`.

Codex'te komutlar `$` ile yazılır: `$configurar-whatsapp`.

Biri eğik çizgi olmadan bir ayar isterse kendiliğinden başlatma: ne yazacağını tek cümleyle söyle, örneğin: “`/configurar-whatsapp` yazın, birlikte adım adım yapalım”. Bu komutların hepsi vardır, Skill'lerin arasında görmesen bile.
