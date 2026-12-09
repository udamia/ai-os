---
name: landing-de-venta
description: İşletmenin satış sayfasını karttan ve landing/ içindeki şablondan bir öğleden sonrada kurar, düzeltir ya da çevirir. Biri “satış sayfamı kur”, “landing sayfamı yap”, “X'i satmak için bir sayfa istiyorum”, “satış sayfasında [bir şeyi] değiştir”, “satış sayfasını [dile] çevir”, “sayfayı baştan yap” dediğinde kullan. trabajos/landing/index.html dosyasını yazar, herramientas/revisar_landing.py ve revisor-de-landing ile kontrol eder ve nasıl yayımlanacağını anlatır (landing/publicar.md). Kendi başına yayımlamaz.
---

# Satış sayfası

`landing/LEEME.md`, `landing/plantilla.html`, `contexto/ficha-del-negocio.md`, `contexto/voz.md` ve `contexto/negocio.md` dosyalarını oku. Kartta fiyatlarda ya da saatlerde [köşeli parantez] varsa yazmadan önce o bilgiyi iste.

## Pazarlığı olmayan 3 kural

1. **Uydurma hiçbir şey yok:** müşteri yorumu, rakam (“500+ müşteri”), logo ya da aciliyet yok. Gerçek bir bilgi yoksa bölüm uyarlanır ya da gizlenir (`clase_testimonios` = `oculto`).
2. **Fiyatlar yalnızca karttan.** “Yaklaşık” fiyatlar “… itibaren” ya da “ücretsiz teklif” diye yazılır.
3. **Tek bir harekete geçirici çağrı,** tekrarlanmış: WhatsApp düğmesi (`https://wa.me/<numara>?text=<önceden doldurulmuş mesaj>`), en üstte, ortada, teklifte, kapanışta ve sabit (yüzen) olarak. Düğme metni dokununca ne olduğunu söyler: “Gönder” değil, “WhatsApp'tan teklif alın”.

## Adım 1 · 5 soru (her seferinde bir tane)

1. Kime sesleniyorsunuz? (somut bir kişi: “evrak işlerinde geri kalan küçük dükkân sahipleri”)
2. Onların hangi sorununu, o kişinin sizi aradığında kullandığı kelimelerle çözüyorsunuz?
3. Bu sayfayla satmak istediğiniz ana hizmet ne? (tek bir tane; diğerleri SSS'ye gider)
4. Elinizde hangi kanıtlar var? (yıllar, gerçek müşteri ya da iş sayısı, izinli müşteri yorumları, iş fotoğrafları)
5. Hangi garantiyi ya da taahhüdü veriyorsunuz? (karttan: iade, ücretsiz düzeltme, “memnun kalmazsanız…”)

Gerisi karttan gelir: ad, şehir, saatler, fiyatlar, ödeme yöntemleri, SSS, WhatsApp, e-posta, ton.

## Adım 2 · Sayfayı yaz

`landing/plantilla.html` dosyasını `trabajos/landing/index.html` olarak kopyala ve `{{campos}}` alanlarının **tamamını** değiştir. Blok başına rehber:

| Blok | Ne girer | Kural |
|---|---|---|
| B1 Vaat | `titulo_promesa`: somut sonuç + kimin için + nasıl ya da ne kadar hızlı (“Defterleriniz güncel, siz düşünmek zorunda kalmadan”). `subtitulo`: açıklayıcı tek cümle. `etiqueta_arriba`: meslek ve bölge | Boş sıfatlar yok (“en iyisi”). 3 saniyede anlaşılmalı |
| B2 Sorun | 2. sorudaki kelimeleri kullanan 2 kısa paragraf. Genel olarak anlatılır, asla okur hakkında bir iddiada bulunmaz | Korkutmak yok: tarif et, tehdit etme |
| B3 Çözüm | 3 adım: müşterinin yaptığı, sizin yaptığınız, onun elde ettiği | Basit fiiller |
| B4 Kanıt | 3 **gerçek** sayı (yıllar, işler, bölge) ve ilk adı ve alanıyla, **izinli** en fazla 3 müşteri yorumu. Yoksa `clase_testimonios` = `oculto` ve `nota_prueba` = “İlk müşteri yorumlarımız çok yakında” | Asla uydurma |
| B5 Teklif | Kapsadığı 4 şeyle ana hizmet; karttan `precio_texto` (“X TL'den başlayan”, “Ücretsiz teklif”); `condiciones_precio` (kapora, geçerlilik) | Kapsamadıkları SSS'ye gider |
| B6 Garanti | 5. sorudaki, 2 satırda | Yalnızca gerçekten yerine getiriliyorsa |
| B7 Hakkında | Kim olduğunuz, yıllar, bunu neden yaptığınız, birinci tekil şahısla, 4 satır | Uydurma diploma yok |
| B8 Sorular | Karttaki 5 soru | Tam sizin cevapladığınız gibi |
| B9 Kapanış | Vaadi başka kelimelerle tekrarlar + düğme + saatler ve bölge | |
| Renkler | `color_marca` ve `color_marca_oscuro`: marka yoksa ölçülü bir mavi ya da yeşil (`#1f5fbf` / `#174a94`) | Profesyonel bir hizmet için asla bağıran bir kırmızı değil |
| `link_whatsapp` | `https://wa.me/XXXXXXXXXXXX?text=Merhaba%2C%20sayfanizi%20gordum%2C%20[hizmet]%20hakkinda%20bilgi%20almak%20istiyorum` (karttaki numara, ülke koduyla yalnızca rakamlar; metin URL kodlu) | Önceden doldurulmuş metin sayfadan geldiklerini söyler |
| `pie_legal` | Ad, şehir ve ülke gerektiriyorsa ruhsat ya da vergi bilgileri | Çerez yoksa bildirim gerekmez |

Hitap: karttaki, **bütün sayfada yalnızca bir tane.** Türkçede “siz” ya da “sen” hitabından birini seçin ve sonuna kadar koruyun.

## Adım 3 · Bak ve düzelt

1. `python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md` komutunu çalıştır. GEÇTİ diyene kadar düzelt.
2. İşletme sahibine her bloğun metnini, B1'den B9'a numaralı olarak göster (HTML'yi değil). Sayfayı telefon genişliğinde (390 px) yakalayabiliyorsan daha iyi: blok başına bir görsel.
3. Geri bildirim numarayla gelir (“B2 daha kısa”). Uygula, denetçiyi yeniden çalıştır ve yalnızca değişeni göster.

## Adım 4 · Onu yazmamış denetçi

Yayımlamadan önce `revisor-de-landing` alt ajanını HTML, kart ve `evaluar-landing` içindeki ölçüt listesiyle başlat. Yalnızca **GEÇTİ** ile yayımlanır. KALDI derse düzelt ve incelemenin tamamını yeniden çalıştır.

## Adım 5 · Yayımlamak

`landing/publicar.md` içindeki 1. seçeneği (Netlify Drop) 4 satırda ya da zaten GitHub kullanıyorsa 2. seçeneği anlat. **Yayımlamak işletme sahibinin işidir** (klasörü o sürükler), açık onayıyla GitHub Pages deposunda commit yapmanı istemedikçe.

## Değişiklikler ve çeviriler

- “X'i değiştir” → yalnızca onu düzenle, denetçiyi çalıştır ve klasörü yeniden sürüklemesini söyle. Önceki sürümü `archivo/landing-YYYY-MM-DD.html` içine kaydet.
- “[dile] çevir” → `trabajos/landing/<idioma>/index.html` olarak kopyala, **her şeyi** çevir (`<title>`, önceden doldurulmuş WhatsApp metni ve sorular da), para birimini ve ifadeleri uyarla ve sonucu `traductor-nativo` kontrolünden geçir. Orijinal dilden görünür hiçbir kelime kalmaz.
- “Neden kimse bana yazmıyor?” → sayfayı baştan yapmadan önce darboğazın başka bir yerde olup olmadığını kontrol et: insanlar geliyor mu (ziyaretler)? Teklif net mi? Fiyat piyasayla uyumlu mu? Veri olmadan sayfayı değiştirmek boşa harcanmış zamandır. Her seferinde denenecek tek bir şey öner.

## Yapmadıkları

- Sosyal kanıt ya da aciliyet uydurmaz. Kart dışı fiyat kullanmaz. Kendi başına yayımlamaz. İstenmedikçe piksel ya da analiz kodu eklemez.
