---
name: evaluar-landing
description: Bir satış sayfasını onu yazmamış biri gibi, sabit bir kontrol listesiyle inceler ve düzeltmelerle birlikte GEÇTİ ya da KALDI sonucunu verir. Biri “satış sayfasını değerlendir”, “sayfamı kontrol et”, “yayımlamaya hazır mı?”, “satış sayfasını reklam için kontrol et”, “denetçiyi çalıştır” dediğinde, yeni ya da değişmiş her sayfayı yayımlamadan önce ve ona trafik gönderen reklamlara para ödemeden önce kullan. Onu revisor-de-landing alt ajanı ya da yeni bir sohbet çalıştırır; asla sayfayı yazan değil.
---

# Satış sayfası değerlendiricisi

**Yazan, yazdığını değerlendiremez.** Bu Skill'i başka biri çalıştırır: `revisor-de-landing` alt ajanı ya da başka bir sohbet. Yalnızca üç şey alır: HTML (ya da yayımlanmış adres), işletme kartı ve bu kontrol listesi. Sayfanın kurulduğu sohbeti almaz.

Değerlendirici **düzeltmez:** ölçer, bakar ve raporu verir. Düzeltmeleri yazan yapar ve yeni sürümün tamamı yeniden değerlendirilir.

## Adım 1 · Makine kapıları

```
python herramientas/revisar_landing.py <archivo.html> --ficha contexto/ficha-del-negocio.md
```

KALDI derse karar zaten KALDI'dır: maddelerini listeleyin ve her şey birlikte verilsin diye yine de Adım 2 ile devam edin.

## Adım 2 · Kesin kapılar (biri kalırsa KALDI)

| Kod | Neyi kontrol eder |
|---|---|
| E1 | **Başlıkta somut bir vaat:** müşterinin neye ulaştığını, kimin için olduğunu ve (mümkünse) ne kadar sürede olduğunu söyler. “Kapsamlı çözümler” geçmez |
| E2 | **Kontrol edilebilecek hiçbir şey uydurulmamış:** müşteri yorumları, müşteri sayıları, yıllar, logolar, ödüller, “… gördüğünüz gibi”. Gerçek bir kaynak yoksa çıkar |
| E3 | **Yalnızca karttaki fiyatlar** ve sayfanın kapsadığını vaat ettiği şey hizmetin kapsadığı şeydir |
| E4 | **Baştan sona tek bir hitap biçimi** (“siz” ya da “sen”), `<title>` ve önceden doldurulmuş WhatsApp metni dahil |
| E5 | **Uydurma aciliyet ya da kıtlık yok:** geri sayım sayaçları, “sadece 3 kaldı”, “sadece bugün” |
| E6 | **Tek bir harekete geçirici çağrı,** tekrarlanmış, WhatsApp'a (ya da randevu takvimine) giden ve çalışan |
| E7 | **Garanti gerçekten yerine getirilir** ve kartta nasıl yazıyorsa öyle yazılmıştır |
| E8 | **Yasanın ya da reklam platformlarının reddettiği vaat yok:** sağlıkta, parada, bedende garantili sonuçlar; okurun kişisel durumu hakkında iddialar (“borcunuz”, “ağrınız”); rakiplerle adı geçen karşılaştırmalar |
| E9 | **Üçüncü kişilere ait veri yok:** izinsiz tam müşteri adları, izinsiz kişi fotoğrafları |
| E10 | **Telefonda iyi okunur:** tuhaf yerlerden kırılmayan başlıklar, sığan düğmeler, 16 px ve üstü metin (ekran görüntüsü alabiliyorsanız 390 px genişlikte kontrol edin) |

## Adım 3 · Esnek ölçütler (bildirilir, durdurmaz)

- B1 İlk ekran, aşağı kaydırmadan 3 saniyede anlaşılır.
- B2 Sorun uzmanın değil müşterinin kelimeleriyle anlatılır.
- B3 3 adım sıfat değil, eylemdir.
- B4 Sosyal kanıt ya da onun yerini dürüstçe tutan bir taahhüt vardır.
- B5 Sık sorulan sorular gerçek itirazlara cevap verir (fiyat, süre, ya işe yaramazsa, nerede).
- B6 Her blokta tek bir fikir vardır ve hiçbir blok 120 kelimeyi geçmez.
- B7 Altbilgide ad, şehir ve iletişim vardır.

## Adım 4 · Karar

```
Satış sayfası · [ad] · [tarih]
KARAR: GEÇTİ / KALDI
Makine: GEÇTİ / KALDI (N madde)
Kesin: 10/10 (ya da kalanlar, kodları ve tek satırla)
Esnek: B1-B7 yeşil (ya da hangisi ve neden)
Yayımlamadan önce düzeltin:
1. E3: B5'teki “1.800 TL'den başlayan” kartta yok
2. ...
Öneriler (durdurmaz):
1. B2: ...
```

Yalnızca GEÇTİ ile yayımlanır (ya da reklamı yapılır). Kalan şey işletme sahibinin açıkça söylediği bir kararsa (“fiyatı yine de istiyorum”), `decisiones/registro.md` dosyasına onun kararı olarak not edilir ve yayımlanır.

## Reklam için (biri “reklam için kontrol et” dediğinde)

Şunları ekleyin: E8 yakından kontrol edilir (platformlar sağlık, para ve kişisel özelliklerle ilgili vaatleri reddeder); sayfa hızlı açılır (300 KB'ı geçen görsel yok); reklamın söylediğini sayfa da ilk ekranda söyler; ve WhatsApp düğmesinde reklamdan geldiklerini bilmeniz için önceden doldurulmuş bir metin vardır.
