---
name: viralidad
description: Bir konudaki viral videoları bulur, çözümler (0-2 saniyelik kanca, yapı, tempo, ekran metni, ses, son ve neden patladığı) ve para ödemeden yayımlamak için kendi malzemenizle çekim çekim kopyasını kurar. Biri “viral yap”, “X hakkında viral videolar bul”, “hangi biçim işe yarıyor”, “bu neden patladı”, “bu videoyu çözümle”, “bu viral videoyu tekrarla” dediğinde ve sosyal medya için herhangi bir videodan önce kullan. Sonrasında yayımlananı ölçer ve öğrenilen kalıplar listesine geri döner.
---

# Viralite: radar, çözümleme ve kopya

**Bir video konusu yüzünden viral olmaz: insanlara bir şey yaptırdığı için viral olur** (sonuna kadar izlemek, yeniden izlemek, kaydetmek, birine göndermek, yorum yapmak). Bu Skill konunuzda bunu başaranları bulur, nedenini anlamak için çözümler ve sizinkini aynı şablonla ve sizin malzemenizle kurar. Başkasının videosu asla kopyalanmaz: yapısı kopyalanır.

## 1 · İstek

| İstenen | Yaptığın |
|---|---|
| “X hakkında viral videolar bul”, “hangi biçim işe yarıyor” | Radar (§2), kartlar (§3) ve kalıplar (§4) |
| bir link ve “neden patladı”, “çözümle” | O videonun çözümlemesi (§3) |
| “viral yap”, “bunu tekrarla” | Çekim çekim kopya (§5) |
| “paylaştığımız nasıl gitti” | Ölçüm (§6) |
| sosyal medya için herhangi bir yeni video | Önce şablon: kartıyla bir viral video. Şablon yoksa üretim yok |

Başlamadan önce `trabajos/virales/<fecha>-<tema>/00-pedido.md` içine: paylaşılacağı hesap, konu ve diller (sizinki artı İngilizce; sessiz biçimler dil engelini aşar), ne için (organik, reklam), dönem (son 12 ay; daha eskisi “klasik”tir: şablon olur, trend değil).

## 2 · Radar: viral videoları bulmak

**Altın kural: izlenmeye göre değil, hesabın medyanının kaç katı olduğuna göre sırala.** Genelde 20.000 izlenme alan bir hesapta 400.000 izlenmeli bir video (20 kat), her zaman 2 milyon alan bir hesapta 2 milyonluk bir videodan daha çok şey söyler. Genel sıralamada gömülen, kameraya ders anlatanların viral videoları böyle bulunur.

**Ne viral sayılır:** son 12 ayda hesabın medyanının 10 katı ya da fazlası (5 ila 10 kat: “yükselişte”). Çok büyük nişlerde taban 1 milyona çıkar; küçük nişlerde 10 kat kuralı geçerlidir.

**Kod yazmadan nasıl aranır:**
- **YouTube Shorts:** arama çubuğuna konu + “yeni başlayanlar için”, “hatalar”, “neden”, “öncesi ve sonrası”, “pov”; bu yılın “en çok izlenenleri” ile filtreleyin. Sonra iki kez çıkan her kanala girin ve Shorts sekmesine bakın: orada medyanı gözle ve onu çok geçenleri görürsünüz.
- **Instagram Reels:** YouTube'da ya da TikTok'ta zaten çıkmış konuyla ilgili hesaplar (neredeyse herkes üçünde de paylaşım yapar). Profilde en çok izlenme simgesi olan reels'ler.
- **TikTok:** konuyu arayın ve son ayın “en çok beğenilenleri” ile filtreleyin; profillere bakın.
- **Teknik hashtag'ler** ülke hashtag'lerinden daha iyi çalışır (“#budama”, “#bahceciliktürkiye”den daha iyi). Başka dilleri deneyin: sessiz biçimler dil engelini aşar.
- **Araçlarınız varsa:** `yt-dlp` meta verileri ve herkese açık videoları indirir (asistanınızdan kurup kullanmasını isteyin); asla kişisel hesabınızla ya da giriş yaparak değil.

Radar sırasında kendi hesabınızdan asla yorum yapılmaz, paylaşılmaz ya da indirilmez. İndirilen `ref/` içine gider ve **yalnızca analiz içindir: asla yeniden yüklenmez**.

## 3 · Çözümleme: her viral videonun kartı

1. Üç kez izleyin: bir kez baştan sona, bir kez sessiz, bir kez ilk 3 saniyeyi kare kare.
2. Sesi varsa dökümünü çıkarın (`transcribir-video`); yoksa metin karelerden okunur.
3. Biçime göre gruplanmış kart, `informe.md` içinde:

```
### <n> · <hesap> · “<başlık>”
- Link · platform · tarih · dil · takipçi
- İzlenme · medyanın kaç katı · beğeni · yorum (görünüyorsa kaydetme ve paylaşım)
- Süre · çekim sayısı (her X sn'de bir)
- Biçim: <aşağıdaki listeden>
- 0-2 sn kanca: ne görülüyor · ekran metni “…” · söylenen “…”
- Yapı: 1 … (0-2 sn) · 2 … · 3 … (saniyeleriyle)
- Ekran metni: sabit başlık, altyazılar (her seferinde kaç kelime, renk, konum)
- Ses: konuşma (kim, ton), müzik, gerçek ses
- Son: karşılık ve çağrı (soru, “X yaz”, takip et)
- Neden patladı: tek satır
- Eksenler: hangi önyargıya dokunuyor · hangi duyguya · ne söylüyor ve nasıl · ne aktarıyor · hangi davranışı tetikliyor (izlemeyi sürdürme, yeniden izleme, kaydetme, paylaşma, yorum)
- Tekrarlanacak: yapı, tempo, kanca türü, ses
- Tekrarlanmayacak: onların malzemesi, müziği, metni, doğru olmayan her şey
```

**Sınıflandırılacak biçimler:** kameraya ders anlatan kişi · hikâyesi ve dersi olan öğretmen · görüş bildiren selfie · bir yoruma cevap · ilginç bilgi anlatıcısı · dedektif ya da kurtarma · öncesi ve sonrası · sonunda ortaya çıkan süreç · etiketli adım adım · sessiz eller (ASMR) · kısa döngü · POV · hızlandırılmış · turlar (“acemi ve usta”) · liste ya da ilk N · ipuçları karuseli · tek bilgi içeren tek slayt · mikro drama · bölünmüş ekran · ekran eğitimi · ilginç haber.

**Elenenler (ve nedenini söyleyin):** imkânsız bir şeyi gerçekmiş gibi gösteren yapay zekâ içeriği, alanınızın önermediği bir şeyi öğreten içerik, konu dışı içerik, mizahi görseller (memler).

## 4 · Kalıplar (yaşayan liste)

Neredeyse her konudaki viral videolarda tekrar edenler. Sizin bir videonuz doğrulayana kadar her biri “başka yerde görüldü” diye işaretlenir.

- **0. karede sonuç:** bir şey açıklanmadan önce bitmiş hâli gösterilir; video “oraya nasıl varıldığı”dır.
- **Herkesin gördüğü bir şeyin ardındaki gerçek neden:** “Japon bahçıvanlar bunu neden yapar?”.
- **%90'ı yanlış yapıyor:** hata görünür, kimseyle alay etmeden.
- **Turlar:** acemi ve uzman, 3 seviye, 3 aşamada öncesi ve sonrası.
- **İlk saniyede kırmızı ok:** insanların bakması gereken ayrıntıyı gösterir.
- **Kimse bakmasa bile iyi yapılan zanaat:** eller, alet, sessizlik, tatmin.
- **Çözümlü dedektif:** bir şey yanlış, sebebi bulunur, kamera önünde düzeltilir.
- **Videonun erken cevapladığı bir soru** (sonda değil: insanlar gider).
- **Paylaşılmak için yapılmış bir cümle:** birinin başkasına göndereceği bir şeyle biter (“bunu fazla sulayan arkadaşına gönder”).
- **Gerçek bir hikâye ya da zanaatla duygusal içerik işe yarar; dağınık bir kavram yaramaz.**
- **Yapay zekâyla yapılan içerik:** bir karakterse bunu söyleyin (platformun yapay zekâ etiketi); kusurlu ayrıntılarla gerçekçilik; doğal ses, asla robotik değil.

Neredeyse hiç işe yaramayanlar: logo ya da tanıtımla başlamak, “kaydırmayı bırak”, bir şey göstermeden önce 10 saniye konuşmak, uzun metnin üstünde yüksek müzik.

## 5 · Çekim çekim kopya

1. **Kartı olan şablonu seçin**, aynı biçimde ve tercihen aynı konuda. Hangisi olduğunu ve nedenini söyleyin.
2. **Çekim çekim tablo:** saniye · şablonda ne görülüyor · sizinkinde ne görülüyor (sizin malzemenizle) · ekran metni · ne söyleniyor · ses. Her çekim için aynı süre, aynı kesme temposu.
3. **Malzemeniz:** işinizin, mekânınızın kendi fotoğrafları ve videoları; ekranda bir şey öğretiyorsanız gerçek ekran görüntüleri; üretilmiş görseller yalnızca açıkça temsiliyse ve bunu söylüyorsanız. Genel stok görsel yok: belli olur.
4. **`guiones-y-copys` ile senaryo** (tek bir hitap biçimi, fiyat yok, uydurma hiçbir şey yok).
5. **Altyazılar** her zaman (çoğu kişi sessiz izler), alt üçte birin üstünde, her seferinde 3 ila 5 kelime.
6. **Yayımlamadan önce:** `auditor-de-contenido` onu `contenido-organico` çıtasıyla puanlar. Yalnızca çıtaya ulaşırsa yayımlanır.
7. Yayımlayan işletme sahibidir (ya da kullandığı zamanlama aracı), asla bu Skill değil.

## 6 · Ölçmek

- 24 ve 72 saatte: izlenmeler, **sizin** hesabınızın medyanının kaç katı, sonuna kadar izleyenlerin yüzdesi, kaydetmeler, paylaşımlar, yorumlar. Karar veren 72 saatlik olandır.
- **Çıta, şablonun rakamları değil, önceki ayın kendi medyanınızdır.**
- Medyanın 3 katına ulaşan sizin kendi şablonunuz olur; 0,5'in altında kalan muhtemel nedeniyle not edilir ve aynı şekilde tekrarlanmaz.
- Her ölçüm §4'e geri döner: doğrulanmış bir kalıp veriyle birlikte ✅ diye işaretlenir.

## Kurallar

- Başkasının videosunu asla yeniden yükleme ya da kesme. Biçim kopyalanır, asla malzeme, telifli müzik ya da metin değil.
- Mesleğinizin önermediği bir şeyi öğreten hiçbir şey ve sağlık ya da para vaatleri yok.
- İzinsiz müşteri adları ya da yüzleri yok.
- Yapay zekâyla üretilen her şey belirtilir.
