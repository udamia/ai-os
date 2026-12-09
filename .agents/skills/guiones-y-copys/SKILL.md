---
name: guiones-y-copys
description: Kanıtlanmış bir açıdan ve müşterinin sesiyle, en fazla 10 saniyelik bölümlerde kısa video senaryoları (reklamlar, reels) ve reklam metinleri (ana metin, başlık, açıklama) yazar. Biri “senaryoyu yaz”, “metni yaz”, “reklam metni”, “X için 5 metin”, “yeni kancalar”, “bu senaryoyu [hitap biçimine ya da dile] çevir”, “bu senaryoyu kontrol et” dediğinde kullan. Her şeyi trabajos/ içine bırakır ve fiyatı asla videoya koymaz.
---

# Senaryolar ve metinler

Satan bir video kısadır, insanlar gibi konuşur ve dönüşümü anlatır. Bu Skill senaryoyu bölümler halinde, ekran metnini ve reklam metnini yazar. Açı burada uydurulmaz: `brief-angulo-oferta` Skill'inden (ya da sizin için zaten satan reklamdan) gelir.

## Neler gelir

| Kod | İstek | Çıktı |
|---|---|---|
| G1 | Bir seri için senaryolar (3 ila 5 video) | `trabajos/<producto>/guiones.md`, her video için bir tablo |
| G2 | Yeni parçalar için reklam metni | yapıştırmaya hazır metin, başlık ve açıklama |
| G3 | Bir senaryoyu ya da metni başka bir hitap biçimine ya da dile çevirmek | `traductor-nativo` tarafından incelenmiş yeni sürüm |
| G4 | Başkasının yazdığı bir senaryoyu incelemek | kalanlarla birlikte kontrol listesi |

## Pazarlığı olmayanlar

1. **Her ürün kendi kazananını kopyalar.** Size satış getirmiş bir videonuz varsa şablon onun yapısıdır; genel bir şablon değil. “Beni dinlemeyin: satanı dinleyin.”
2. **Kanıtlanmış açı ve biçim**, bir serinin videoları arasında tekrarlanmadan. Yalnızca kancayı değiştirmek yeni bir video değildir.
3. Seste, ekran metninde ya da reklam metninde **fiyat yok**. Fiyat sayfada yaşar.
4. **Sonda tam harekete geçirici çağrı ve ondan sonra hiçbir şey:** “[ne olacağı] için aşağıdaki düğmeye dokunun”. Süre artarsa video yapay zekâsı onu kendi cümleleriyle doldurur: senaryo orada biter.
5. **Parça başına tek bir hitap biçimi** (Türkçede “siz” ya da “sen”). Asla karışık değil.
6. **Uydurma hiçbir şey yok:** kazanç rakamları, geri sayım sayaçları, doğru değilse “binlerce kişi” yok. Senaryonun andığı her şey (bir özellik, bir sayfa, bir sonuç) üründe var olmalı.
7. **İzleyicinin durumu hakkında iddiada bulunma** (“borç içindeki siz”): platformlar bunu reddeder. Acı genel olarak, üçüncü şahısla ya da karakterin birinci şahsıyla anlatılır.
8. **Olumlu ton:** “her kuruşun hakkını vermek”, asla hakaret ya da aşağılama değil.

## G1 · Bölümler halinde senaryo

### Adım 1 · Şablonu oku

- Ürünün kazanan videosu (`transcribir-video` ile döküm, kilit kareler) ya da yoksa en uzun süredir reklam veren 3 rakip kazanan.
- Brief ve müşterinin sesi (`brief-angulo-oferta`): kanca ve itiraz neredeyse kelimesi kelimesine bir [D] cümleden gelir.
- Ürün: adı geçen her şey doğrulanır.

### Adım 2 · Ölçüler

- **En fazla 10 saniyelik bölümler** (video yapay zekâlarının çekim başına ürettiği): doğal konuşma Türkçesinde **bölüm başına yaklaşık 18 ila 22 kelime** (Türkçe kelimeler uzundur); İngilizcede yaklaşık 25 ila 28; İspanyolcada 28 ila 31; Portekizcede en fazla 23. Daha azıyla yapay zekâ boşluğu doldurur; daha fazlasıyla kesik kesik konuşur.
- Toplam: 25 ila 35 saniyede 60 ila 80 kelime. 10 saniyelik bir video da satabilir.
- **Konuşulan kısımda sayılar yazıyla** (“altmış iki yaşında”), ekran metninde rakamla.
- **Bölüm başına tam cümleler:** her 5 kelimede bir değil, bir insanın duraklayacağı yerden kesin.

### Adım 3 · Yapı (kendi şablonunuz yoksa)

Satan videolarda en çok tekrar eden beş yapı, serinin satırını adlandırmak için:

| Şablon | Yapı |
|---|---|
| **Meslekli tanıklık** | “Ben X, [meslek]” → tavsiye → çözdüğü 2 ya da 3 somut iş → itiraz (“benim gibi bilgisayardan anlamayanlar”) → kolaylık → harekete geçirici çağrı |
| **Haksız karşıtlık** | İki kişi, aynı sorun, biri bütün öğleden sonrasını harcıyor, diğeri 10 dakika → ikincinin kullandığı → çağrı |
| **Geri tutan inanç** | “Bunun bana göre olmadığını sanıyordum” → denediği gün → sonuç → çağrı |
| **Pahalıya patlayan hata** | Yanlış yapılınca ne oluyor (genel olarak) → senin suçun değildi → nasıl önlenir → çağrı |
| **Önce değer** | 15 sn'de eksiksiz, işe yarar bir ipucu → “bu, … içinde gelen 40 şeyden biri” → çağrı |

Satan videolarda genellikle üç şey görülür: beceri itirazının ortadan kaldırılması (“hiçbir şey bilmeden, sadece adımları izleyerek”), dönüşüm ve yöntem (özellik listesi değil) ve birinci şahıs ya da doğrudan ikinci şahıs bir ses; asla kurumsal değil (“şirketimiz olarak şunları sunuyoruz…” işe yaramaz).

### Adım 4 · Yaz

Her video için tablo:

```
## <ÜRÜN · açı · biçim · hitap>
Açı: <tek satır> · Nereden geliyor: <kendi kazananı / rakip / müşterinin sesi> · Ses: <yaş, cinsiyet, ton, aksan>

| Bölüm | Süre | Söylenen (tam metin) | Kelime | Ekran metni | Ne görülüyor |
|---|---|---|---|---|---|
| T1 kanca | 10 sn | ... | 20 | ... | kişi, selfie |
| T2 | 10 sn | ... | 21 | ... | ürün + küçük kişi |
| T3 kapanış | 10 sn | ... İndirmek için aşağıdaki düğmeye dokunun. | 19 | AŞAĞIDAKİ DÜĞMEYE DOKUNUN 👇 | kişi |

Üründen anılanlar: <ne> → <nerede>
```

- **Kanca (0 ila 3 sn)** parmağı durdurur: müşterinin sesinden bir [D] cümle, somut bir iddia, görünür bir karşıtlık. İlk 3 saniyede logo ya da tanıtım yok.
- **“Ekran metni” sütunu yalnızca görünecek birebir metni içerir.** Boyut ya da vurgu “Ne görülüyor” sütununa gider (boyutu belirtmek için “KOCAMAN” yazarsanız yapay zekâ onu çizer).
- Kitlesi öyle konuşmayan bir üründe “girişimci”, “ölçeklenmek”, “finansal özgürlük” gibi kelimeler çıkıyorsa **pazarınızın dışına çıkmışsınızdır**.
- Aynı videonun her bölümünde aynı ses ve kişi tarifi.

### Adım 5 · Teslim etmeden önce kontrol et

Son bölümdeki kontrol listesi, her video için bir tane. Yazılamayan şey nedeniyle birlikte söylenir; sessizce kaybolmaz.

## G2 · Reklam metni

- **Önce o ürün için bugün hangi metnin sattığına bak.** Varsa ondan başla (bugünkü teklife göre yeniden oku). Yoksa formül:
  - İlk satır: emir kipinde ürün adı + bir fayda, “devamını gör”den önce. Ilık hiçbir şey ve “… ister misiniz?” gibi sorular yok.
  - Genel olarak anlatılan sorun (elden kaçan öğleden sonra, başkasının aldığı para), asla kişi hakkında iddiada bulunmadan.
  - Gerçekten kapsadıklarıyla çözüm: ✅ liste, hediyeler, toplam.
  - Güven satırı: “💳 Tek seferlik ödeme · ⚡ Anında erişim · 🛡️ 7 gün garanti” (gerçek teklifinize göre uyarlanır).
  - Kapanış: “👉 … için aşağıdaki düğmeye dokunun”.
- Başlık: en fazla 40 karakter. Ana metin: kanca ilk 125 karakterin içinde.
- **Dikkat:** fiyat yok; `**` yok (platformlar biçimlendirmez); aciliyet yalnızca gerçekse; sosyal kanıt yalnızca gerçek bir sayıyla; yapay zekâ tikleri yok (“Bu X değil, Y”, “Sonuç mu?”, “bir üst seviyeye”); bir serinin varyantları aynı şekilde başlamaz.
- **Reklam linki** indirme değil, satış sayfasıdır.

## G3 · Başka bir hitap biçimine ya da dile

- Türkçede “sen”den “siz”e: dokun → dokunun, bak → bakın, indir → indirin, senin → sizin. Bir parça içinde ikisi karışmaz.
- O hitap biçiminde zaten bir sürüm varsa kelimesi kelimesine o kullanılır.
- Metin olmayan şeyler de uyarlanır: para birimleri, adlar, şehirler, oradaki insanların kullandığı araçlar.
- `traductor-nativo` inceler; dilde dilbilgisel cinsiyet varsa “rehber” ya da “kurs” gibi kelimelerin cinsiyeti video boyunca tutarlı kalır.

| Dil | Hitap | Konuşulan çağrı |
|---|---|---|
| Türkçe (siz) | siz | İndirmek için aşağıdaki düğmeye dokunun. |
| Türkçe (sen) | sen | İndirmek için aşağıdaki düğmeye dokun. |
| İngilizce | you | Tap the button below to download it. |
| Tarafsız İspanyolca | tú | Toca el botón de abajo para descargarla. |
| Portekizce (BR) | você | Toque no botão abaixo para baixar. |

## Kontrol listesi (her video için işaretlenir)

- [ ] Kaynağıyla açı; hiçbiri serideki bir diğerini tekrarlamıyor.
- [ ] Ürünün kazananının yapısı (ya da hangisi olduğu söylenerek 5 şablondan biri).
- [ ] Türkçede 10 sn'lik bölüm başına 18 ila 22 kelime; sayılar yazıyla.
- [ ] Gerçek bir müşteri cümlesinden 3 sn'de kanca; başta logo yok.
- [ ] Beceri itirazı kaldırılmış; dönüşüm ve yöntem; ses asla kurumsal değil.
- [ ] Her vaat üründe var. Uydurma hiçbir şey yok.
- [ ] Ekran metninde birebir metin; sonda tam çağrı ve ondan sonra hiçbir şey.
- [ ] Videoda fiyat, “tek seferlik ödeme” ya da “anında erişim” yok (reklam metninde evet).
- [ ] Tek bir hitap biçimi. İzleyicinin durumu hakkında iddiada bulunan hiçbir şey yok.
- [ ] Metin: ilk satırda ad + fayda, fiyat yok, `**` yok, sayfaya link.
