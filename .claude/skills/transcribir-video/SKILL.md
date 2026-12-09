---
name: transcribir-video
description: Bir videoyu ya da sesi (kaydedilmiş bir toplantı, bir sesli mesaj, bir referans video, bir müşteri yorumu) özetlemek, senaryosunu çıkarmak ya da çevirmek için metne dönüştürür. Biri bir ses ya da video dosyası paylaşıp “bunun dökümünü çıkar”, “ne diyor?”, “senaryoyu çıkar”, “toplantıyı özetle”, “bu videoyu çevir” dediğinde kullan. Kuruluysa bilgisayarınızdaki Whisper'ı kullanır; değilse onu kurmanız ya da uygulamanın kendi döküm özelliğini kullanmanız için yol gösterir.
---

# Bir videonun ya da sesin dökümünü çıkarmak

Asistan sesi kendi başına dinlemez: bir konuşma tanıma programı onu metne çevirir, sonra asistan metinle çalışır.

## Adım 1 · Dosya

- Bilgisayarınızdaki bir dosya (`.mp4`, `.mov`, `.m4a`, `.mp3`, `.ogg`, `.wav`): yolunu verin.
- Bir WhatsApp sesli mesajı: telefonunuza ya da bilgisayarınıza dışa aktarın (paylaş → kaydet).
- İnternetten bir video: sizinse ya da herkese açıksa `yt-dlp` ile indirin (asistandan kurmasını isteyin: `pip install yt-dlp`); asla sosyal medya hesabınızla giriş yaparak değil.
- Görüntülü görüşmeyle yapılmış bir toplantı: neredeyse bütün uygulamalar (Meet, Zoom, Teams) dökümü zaten kendileri çıkarır; o dökümü buraya yapıştırın ve Adım 2'yi atlayın.

## Adım 2 · Dökümü çıkarmak

**A seçeneği · Bilgisayarınızda Whisper (ücretsiz, gizli, yalnızca bir kez kurulur):**

```
pip install faster-whisper
```

ve asistan klasörünüze `herramientas/transcribir.py` dosyasını yazar (20 satır: dosyayı açar, `small` ya da `medium` modelini ve dili seçer, metni zaman damgalarıyla yazar). Sesi ve videoyu doğrudan okur. İlk seferde modeli indirir (birkaç dakika).

- **Her zaman sesin gerçek dili.** Başka bir dille program çevirir ya da karıştırır.
- Ne dediğini anlamak için `small` yeter; yeniden kullanılacak bir senaryo için ya da yüksek müzik veya birkaç ses varsa `medium` (3 kat daha yavaştır).
- Yaklaşık süreler: sıradan bir bilgisayarda `small` ile ses dakikası başına yaklaşık 20 saniye.

**B seçeneği · Hiçbir şey kurmadan:** telefonunuzun not uygulaması ya da bilgisayarınızın ses kaydedicisi çoğu zaman döküm çıkarır; sistemin dikte özelliği de öyle. Metni yapıştırın.

**C seçeneği · Bir online hizmet:** dosyayı üçüncü bir tarafa yükler; müşteri bilgisi içeren toplantılar için kullanmayın.

## Adım 3 · Kullanmadan önce temizlemek

Konuşma tanıma adlarda, markalarda ve yöresel ağızlarda hata yapar. Göstermeden önce düzeltin:

- Özel adlar ve markalar (konu hakkında bildiklerinizle karşılaştırın).
- Yanlış duyulmuş ya da birleşmiş kelimeler.
- Yöresel ağızlar ve Türkçe karakterler: program bazen “ş”, “ğ”, “ı” harflerini yanlış yazar ya da ekleri ayırır; aynı metinde “siz” ve “sen” karışmaz.
- Apaçık olmayan tahmin edilmez: çıktığı gibi, `[?]` ile kalır.
- Zaman damgalarıyla, cümle ortasında kesilmiş bölümleri birleştirin.
- Programın müzik ya da sessizlik üstüne uydurduğu cümleler (“izlediğiniz için teşekkürler”): çıkarın.

## Adım 4 · Metinle çalışmak

- **Toplantı:** `resumen-de-reunion` → kararlar ve görevlerle toplantı notu (`plantillas/acta-de-reunion.md`).
- **Referans video:** `viralidad` (çözümleme) ya da `guiones-y-copys` (şablon).
- **Çevirmek:** önce orijinal dilde dökümü çıkarın ve temizleyin; sonra metni çevirin. Programdan asla hedef dili istemeyin. Türkçeye çevirirken “siz” ya da “sen” hitabından birini seçin; İspanyolcaya, pazara göre voseo, tarafsız tuteo ya da İspanya İspanyolcası; İngilizceye, ABD ya da Birleşik Krallık.
- **İstek içeren sesli mesaj:** isteğe cevap verin, dökümün tamamını göstermeyin.

## Adım 5 · Teslim etmek

- Kısa (bir dakikalık video): temiz metin, doğrudan.
- Uzun (bir sayfadan fazla): `trabajos/transcripciones/YYYY-MM-DD-<tema>.txt` içine, sohbette ise sonuç ve ilk satırlar.
- Ses müşteri bilgisi içeriyorsa (adların ve tutarların geçtiği bir toplantı): dosya `clientes-privado/` içine gider ve Telegram'dan ya da e-postayla gönderilmez.
