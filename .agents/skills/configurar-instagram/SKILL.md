---
name: configurar-instagram
description: Profesyonel Instagram hesabını Meta'nın resmî API'siyle bağlar; nasıl göründüklerini gösterdikten sonra fotoğraf, kaydırmalı gönderi ve reel yayınlar, haftanın takvimiyle birlikte. Hiçbir şey bağlamadan, Meta Business Suite ile yapılan yolu da öğretir. Yalnızca /configurar-instagram komutu yazıldığında kullanılır (Codex'te $configurar-instagram). Sohbette Instagram'dan söz etmek onu başlatmaz.
disable-model-invocation: true
---

# Instagram'ınız, asistanınızla

Sonunda kişi “bugünkü işin fotoğrafını yayınla” der, nasıl göründüğünü görür ve evet deyince hesabında yayınlanır.

**Nasıl çalışırsın:** her mesajda bir adım, “hazır” demesini bekleyerek. `python instagram/publicar.py --revisar` ile başla (Mac'te `python3`): hesap zaten bağlıysa doğrudan “Yayınlamak” bölümüne geç.

Her yolu bir satırda anlat ve hangisini söylerse onunla devam et:
- **Meta Business Suite ile:** gönderiyi sen hazırlarsın, o yükler ya da gün ve saat vererek bırakır. Birkaç dakika.
- **Bağlı:** sen hazırlar, gösterir ve evet deyince yayınlarsın. Yarım saat ya da biraz fazlası, yalnızca bir kez.

## Meta Business Suite ile

1. Bilgisayarda, işletmesinin Facebook ya da Instagram hesabıyla https://business.facebook.com adresine girsin.
2. Fotoğrafları ve metni kopyalanmaya hazır olarak `trabajos/instagram/` içine koyarsın (Skill `contenido-organico`).
3. **Planlayıcı > Gönderi oluştur**: Instagram'ı seçer, fotoğrafları yükler, metni yapıştırır ve **Yayınla** ya da gün ve saatle **Planla** der.

## Bağlı

### Adım 1 · Hesabı
Instagram'da: **Ayarlar > Hesap türü ve araçlar > Profesyonel hesaba geç** (İşletme ya da İçerik Üreticisi, ücretsiz). Hesap da **herkese açık** olsun.

### Adım 2 · Meta uygulaması
Yoksa `/configurar-meta` içindeki Instagram bölümünü izle ve geri dön. Kendi hesabında yayınlamak için o uygulama yeter, Meta'nın incelemesinden geçmesi gerekmez.

### Adım 3 · Anahtar
1. https://developers.facebook.com/apps adresinde uygulaması > **Instagram > API setup with Instagram login** > hesabının yanındaki **Generate token** > giriş yapar > izinleri kabul eder > anahtarı kopyalar.
2. `python instagram/publicar.py --abrir-llave` çalıştır: bir pencere açılır, yapıştırıp Enter'a basar. Bilgisayarında, yalnızca onun için saklanır. Sonrasında her yayınladığında kendiliğinden yenilenir; iki ay yayınlamazsa aynı adımla yenisini oluşturur.
3. `python instagram/publicar.py --revisar` hesabının adını gösterir.

Anahtar sohbette görünürse yenisini oluştursun: böylece geçerli olan yalnızca onda olur.

## Yayınlamak (her zaman bu sırayla)

1. Metni `contenido-organico` Skill'iyle, kartın tonuyla hazırla ve `trabajos/instagram/texto.txt` içine kaydet.
2. Fotoğraflar: önce kendisininkiler. 1080 × 1350 dikey ya da 1080 × 1080 kare. Bir görsel ya da video yapay zekâyla yapıldıysa `--ia` ekle: Instagram bunu gönderide gösterir.
3. `python instagram/publicar.py preparar <fotoğraf, fotoğraflar ya da video> --texto trabajos/instagram/texto.txt`. Önizleme açılır.
4. Sor: “Böyle yayınlayayım mı?”. Bir şey değişirse düzeltir ve yeniden hazırlarsın.
5. **Yalnızca o önizlemeye evet denince:** `python instagram/publicar.py publicar "<klasör>" --ok <kod>`. Bir evet, o gönderi için geçerlidir. Sonradan bir şey değiştiyse program yeniden bakılmasını ister.
6. Bağlantıyı ver. İlk seferde profilini başka bir telefondan açıp yayınlandığını görsün.

İlk sefer için `ensayar "<klasör>"` her şeyi Instagram'a gönderir ve yayınlamadan hemen önce durur.

## Haftanın takvimi

“Haftanın içeriğini hazırla”: `contenido-organico` Skill'i `plantillas/contenido-semanal.md` şablonunu `trabajos/contenido/` içinde doldurur. Her gün sabah bildirimi günün gönderisini getirebilir: gösterirsin, evet deyince yayınlanır. Yayınlananlar `trabajos/instagram/registro.csv` içinde kalır.

## Mesajlar ve yorumlar

Cevapları `comentarios-y-dms` Skill'i hazırlar. Instagram ve Messenger ilk mesaja kendiliğinden cevap versin diye: **Meta Business Suite > Gelen Kutusu > Otomasyonlar** (resmî rehber: https://www.facebook.com/business/help/318238182723007).

Resmî yayınlama rehberi: https://developers.facebook.com/documentation/instagram-platform/content-publishing
