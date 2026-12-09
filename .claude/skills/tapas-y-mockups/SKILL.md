---
name: tapas-y-mockups
description: Rehberler, bonuslar ve dijital ürünler için kapaklar, ürünün ya da paketin kare mockup'ı, “içinde elinize geçen her şey” infografiği ve başka dilde kapak; onaylanmış bir stilden, bir yapay zekâ görsel aracıyla, önce bir örnek ve onay için numaralı bir sayfayla yapılır. Biri “kapağı yap”, “paket mockup'ı”, “mockup'ları aynı görünümle yeniden yap”, “içindeki her şey görseli”, “kapağı [dile] çevir” dediğinde kullan.
---

# Kapaklar ve mockup'lar

Bir kapak, kimse tek bir satır okumadan satar. Bu Skill onaylanmış bir stilden başlar ve ondan bütün aileyi kurar (bonuslar, paket, infografik, diller); önce bir örnek ve her şeyi birlikte onaylamak için numaralı bir sayfa.

## Adım 0 · Var olanı oku

- Onaylanmış stil: `trabajos/<producto>/marca/estilo.txt` (palet, yazı tipleri, mockup, logo, yasak olanlar). Yoksa önce onu kur (aşağıda, “Stil dosyası”).
- Ana kapak, gerçek logo ve zaten satan bir mağazaysa referans olarak yayındaki mockup'lar.
- Görsel zaten kurulmuş bir yere girecekse **sormadan önce ölçün:** hangi boyutta gösteriliyor, etrafında hangi palet var, telefonda kaydırırken nereye düşüyor. Bu olmadan bir tahmine dayanarak sorarsınız.

## Stil dosyası (ürün başına bir kez)

`marca/estilo.txt`: mockup biçimi (kitap dik, bütün ve etrafında boşlukla kare 1:1), palet (kodlarıyla 3 renk), yazı tipleri (biri başlıklar, biri metin için), logo kullanımı (gerçek görsel ekli ve kelimelerle tarif edilmiş, çünkü yapay zekâ yalnızca görseli görürse harf uydurur), tekrar eden görsel öğe ve yasaklar: simgeli küçük beyaz kartlar (“yapay zekâyla yapılmış gibi duruyor”), “çok satan”, sayılar, fiyatlar, başka markaların logoları, tanınabilir yüzler, filigranlar, konu paraysa banknotlar ve para işaretleri.

`ebook-de-cero` içindeki P3 durağında kurulur: A, B, C olmak üzere 3 seçenekli bir görsel ve seçenek başına bir satır. Biri seçilir. **Sonraki her görsel o dosyadan başlar**, başka bir sohbette ya da başka bir günde olsa bile.

## Adım 1 · Her parça için istek

Görsel aracına giden her istek bu sırayla şunları içerir:

1. **Biçim:** “TEK bir kare 1:1 görsel”, dikdörtgen kitap dik (A4), bütün ve etrafında boşlukla. Asla kolaj değil. “Soru sorma.”
2. **Aile:** referans görsel = ana kapak. “AYNI koleksiyondan BAŞKA bir kitap yap”: aynı mockup, yazı tipleri, hiyerarşi, logo ve sırt; büyük kelimeyi, alt başlığı, paleti ve görsel öğeyi değiştir; ana kapaktan **açıkça farklı**.
3. **Harfi harfine tam metinler,** pazarın dilinde ve hitap biçiminde. Konu ya da varış yeri en büyük öğedir ve telefondaki küçük resimde okunabilir.
4. Görsel olarak ve kelimelerle tarif edilmiş **gerçek logo**.
5. Stil dosyasındaki **yasaklar**.

**Her seçenek gerçek bir referansa dayanır** (alanınızda satan bir kapak): yapısını ve mekaniğini alın, asla markasını, logosunu ya da görsellerini değil.

## Adım 2 · Önce bir örnek (🛑)

- **Bir** kapak yapın, kontrol edin ve tek başına gönderin. Onayla geri kalanı durmadan.
- Beğenilmezse tasarımı **onaylanmış stilin içinde** yeniden yapın, stil değiştirmeyin.
- Tasarım şüpheleri varsa tek bir sayfada 3 seçenek. Bir karşılaştırma istendiğinde asla 3'ten az değil.

## Adım 3 · Paket mockup'ları ve infografik

- **Paket:** referans görseller olarak gerçek kapaklar. Araç kapakları bozuyor ya da uyduruyorsa güvenli yol ondan yalnızca boş sahneyi (stüdyo, masa) istemek ve gerçek kapakları bir görsel betiğiyle (PIL/Pillow) yapıştırmaktır. Sade arka plan; neon yok.
- **“İçinde elinize geçen her şey”:** kare, açık renk arka plan; en üstte “İÇİNDE ELİNİZE GEÇEN HER ŞEY” (İÇİNDE kocaman); ana ürün bir kaide üstünde; mini önizlemeli numaralı bonus kartları; en altta bir simge şeridi. **Öndeki sayı, bonuslar dahil paketin toplamıdır.** “2.500+ müşteri” gibi uydurma rakamlar yok. Müşteri yorumları yalnızca gerçekse ya da etiketliyse.

## Adım 4 · Başka dilde kapak

- Önce zaten yapılıp yapılmadığını kontrol edin.
- **Kapağın tamamını o dildeki tam metinlerle araca verin ve öteki dilde yapmasını isteyin.** Görselin üstüne metin yaması yok.
- Gerçek hatalar için yeniden yapılır (yanlış yazılmış kelime, tekrarlanmış harfler, yanlış logo), **bir şapka işareti için değil**. Çözüm: üretilmiş kapak referans olarak ve yalnızca o kelimenin düzeltilmesi isteği.
- Yerel ayrıntılar uyarlanır (orada olmayan bir araç, orada olanla değiştirilir).

## Adım 5 · İnceleme, harf harf

- Her parça tam boyutta: başlık, alt başlık, sırt, logo, yansımalar (hayalet metin orada çıkar).
- **384 px genişlikte küçük resim kontrolü:** önce konu okunur; bütün metin monitörde değil, orada değerlendirilir.
- **Çözünürlük:** gösterileceği genişliğin en az iki katı (telefonlar retina). 300 px'te gösterilen bir ürün kartı 600 px ya da daha fazlasına ihtiyaç duyar.
- Palet stilin renk aileleri içinde; ciddi alanlarda düşük doygunluklu vurgular.
- Tipik hatalar: fazla parmaklar, bozuk metin, logoda uydurma harfler, mockup'ta uydurma kapaklar, tanınabilir yüzler.
- **Kapaklar asla elle yamanmaz:** biri kalırsa tamamını yeniden isteyin. Tek istisna: aracın bazen eklediği altbilgiyi, o köşeyi arka plan rengiyle boyayarak kaldırmak.
- Eksik hiçbir şey gönderilmez.

## Adım 6 · Sayfa ve onay (🛑)

Bütün parçaları içeren numaralı bir sayfa (bir görsel betiği bir dakikada hazırlar), aynı aileden ise yanında referansla. İşletme sahibi numarayla cevap verir: “Tamam”, “3 ve 5'i yeniden yap”.

## Adım 7 · Kaydetmek ve yüklemek

- Onaylananlar: `trabajos/<producto>/productos/` içine **açıklayıcı bir adla** (“mockup paket.png”, “bonus 2 - şablonlar.png”), asla aracın verdiği adla değil (neyle yapıldığını ele verir). Reddedilenler `descartados/` içine gider.
- Zaten satan bir mağazaya yükleme: açık bir talimatla, her seferinde bir tane, yalnızca görsel (başlığa, fiyata ve dosyaya dokunulmaz) ve yenisinin göründüğünü dışarıdan kontrol edin.

## Kontrol listesi

- [ ] Onaylanmış stilden başlıyor; aynı aile ve aynı zamanda farklı.
- [ ] Kitap dik, bütün ve etrafında boşlukla 1:1.
- [ ] Pazarın dilinde ve hitap biçiminde tam metinler.
- [ ] Konu ya da varış yeri en büyük öğe, 384 px'te okunur.
- [ ] Gösterim genişliğinin 2 katı çözünürlük.
- [ ] Bitti demeden önce her görsel açıldı ve bakıldı.
- [ ] Gerçek logo, uydurma harf yok.
- [ ] Fiyat, “çok satan”, uydurma rakam, simgeli küçük kart, başka markaların logosu ya da tanınabilir yüz yok.
- [ ] Elle yamanmış kapak yok.
- [ ] Paket toplamıyla infografik.
- [ ] Kaydederken açıklayıcı ad.
