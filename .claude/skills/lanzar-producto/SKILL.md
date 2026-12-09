---
name: lanzar-producto
description: Yeni bir ürün ya da hizmeti brief'ten tekrarlanabilir ilk satışa kadar piyasaya sürmek için ana Skill: 14 parçalık kontrol listesini bir estado.md içinde kurar ve her alt Skill'i sırayla çağırır; kendine ait üç durağı vardır (başlangıç, satışa çıkış, tekrar eden ilk satış). Biri “X'i piyasaya sür”, “yeni bir ürüne başlıyoruz”, “X'in çıkmadan önce neyi eksik?”, “X'in kontrol listesi”, “lansman nasıl gidiyor?” dediğinde kullan.
---

# Bir ürün ya da hizmeti piyasaya sürmek

Bu bir ana Skill'dir: **parçaları yapmaz, sıraya koyar.** Her parçayı kendi durakları olan alt Skill'i yapar. Bu Skill kontrol listesini tutar, sırada ne olduğunu ve kimin için olduğunu bilir ve kendine ait üç durağı vardır: LP0 (başlangıç), GO (satışa çıkış) ve W (tekrar eden ilk satış).

## Adım 0 · Var olanı oku

`trabajos/<producto>/` (daha önce başlamış bir lansman olabilir), `contexto/`, `decisiones/registro.md`, daha önce sattığınız benzer ürünler. Tek satır: ne var ve hangi parçadan başlıyor.

## Adım 1 · 🛑 LP0 · Başlangıç (seçenekli en fazla 3 soru)

- **Ne olduğu:** bir hizmet, fiziksel bir ürün, dijital bir ürün (rehber, kurs), bir abonelik.
- **Marka:** her zamanki ya da yeni bir marka.
- **Başlanacak pazar:** yalnızca bir tane (şehriniz, ülkeniz, başka bir dil). Asla “hepsi” değil.
- **Mod:** denemek için en küçük sürüm (ucuz, hızlı) ya da tam sürüm. Önerilen: önce ucuza denemek.
- **Giriş maliyeti** gün ve para olarak, baştan söylenmiş.

## Adım 2 · `estado.md` içindeki kontrol listesi

| # | Parça | Alt Skill | Ne zaman biter |
|---|---|---|---|
| LP1 | Brief, potansiyel ve biçim | `brief-angulo-oferta` (P0 ve 10 soruluk kontrol) | brief onaylandı; karar DEVAM |
| LP2 | Araştırma ve şablon | `investigacion-y-contenido` Adım 1, video olacaksa `viralidad` | neyin, hangi biçimle ve hangi açıyla sattığına dair 3 ila 5 referans |
| LP3 | Ad ve açı | `brief-angulo-oferta` P1 | karar not edildi |
| LP4 | Teklif ve fiyat | `brief-angulo-oferta` P2 ve 💲 | toplamıyla teklif; fiyat kartta |
| LP5 | Marka ve sosyal medya (yeniyse) | `contenido-organico` (biyografi, en az 3 paylaşım) | insanlar geldiğinde boş olmayan bir profil |
| LP6 | İçerik ya da hizmetin kapsamı | `investigacion-y-contenido` (megaprompt) ya da yazılı kapsam | neyi kapsadığı ve neyi kapsamadığı, yazılı olarak |
| LP7 | Görünüm ve kapak ya da ana görsel | `tapas-y-mockups` | onaylanmış stil ve ana parça |
| LP8 | Ürün | dijitalse `ebook-de-cero`; hizmet için prosedür ve malzemeler | teslim etmeye ya da sunmaya hazır |
| LP9 | Bonuslar, mockup'lar, “elinize geçen her şey” | `tapas-y-mockups` | paketin görselleri |
| LP10 | Sosyal kanıt ve satış biçimi | varsayılan olarak basit bir sayfa; alan gerektiriyorsa `quiz-funnel` ya da `video-de-venta-y-testimonios` | gerçek müşteri yorumları ya da onlar olmadan dürüst bölüm |
| LP11 | Satış sayfası | `landing-de-venta` + `evaluar-landing` (GEÇTİ) | yayımlandı ve telefonda kontrol edildi |
| LP12 | Ödeme ve teslim | ödeme sisteminiz ya da mağazanız, gerçek bir satın alımla denenmiş ödeme ekranı | baştan sona: ödemek, almak, gelen e-posta |
| LP13 | Trafik kanalı | WhatsApp (`whatsapp`), sosyal medya (`contenido-organico`), reklamlar (parçalar için `guiones-y-copys`; platforma işletme sahibi yükler) | GO gününde çalışan en az bir kanal |
| LP14 | Okuma ve tekrarlanabilir ilk satış | `profit-y-caja`, `comentarios-y-dms`, `casilla-de-soporte` | W çıkışı ya da “doğrulanmadı” |

**Sıra ve paralel çalışma:** LP1'den LP4'e art arda (açı ve teklif olmadan üretilecek bir şey yoktur). LP13 bir açı ve ana görsel olduğunda başlar: trafik parçaları ürün ve sayfa yapılırken üretilir. LP5, LP11'den önce. LP11 ve LP12 birlikte, ikisi de GO'dan önce.

Her parça: 🟢 yapıldı ve doğrulandı · 🟡 işletme sahibini bekliyor · 🔴 takıldı · ⚪ başlamadı · ⏸️ bilerek durduruldu.

## Adım 3 · 🛑 GO · Satışa çıkış (talimatla)

İnsan getirmek için tek kuruş harcamadan önce bunların hepsi 🟢:

- [ ] LP11: sayfa değerlendirildi (GEÇTİ) ve yayımlandı.
- [ ] LP12: baştan sona gerçek bir deneme satın alımı ya da siparişi yapıldı; onay e-postası ya da mesajı doğru geliyor.
- [ ] LP13: kanal hazır (WhatsApp cevapları, 3 paylaşım ya da yazılmış ve incelenmiş reklamlar).
- [ ] Sayfanın, reklamın ve ödeme ekranının vaat ettiği şey üründe var.
- [ ] Takip ve tahsilat dosyaları hazır `clientes-privado/`.

GO ile kanal açılır. `decisiones/registro.md` içinde bir satır.

## Adım 4 · Okuma

Her gün 10 dakika (`manana` Skill'i + `profit-y-caja`): kaç kişi geldi, kaç kişi sordu, kaç kişi satın aldı, onları getirmek ne kadara mal oldu. Kanala göre ve reklam varsa reklama göre (harcama, satış, satış başına maliyet). **Rakamlar kaynaktan, asla hafızadan değil.**

- İnsanlar geliyor ve sormuyorsa: sayfa.
- Soruyorlar ve satın almıyorlarsa: teklif ya da fiyat.
- Satın alıp şikâyet ediyorlarsa: ürün ya da sayfanın yarattığı beklenti.
- Kimse gelmiyorsa: kanal.

Her seferinde tek bir şey değiştirilir.

## Adım 5 · 🛑 W · Tekrar eden ilk satış

Ölçüt: **aynı kanaldan ya da reklamdan, her satışın bıraktığı marjdan düşük satış başına maliyetle 4 ya da daha fazla satış** (`brief-angulo-oferta`, gerçek ekonomi). Bu, bir şeyin işe yaradığı anlamına gelir.

W ile:
1. Şablon kaydedilir: hangi reklam ya da mesaj, hangi açı, hangi kitle, hangi sayfa. O sizin kazananınızdır ve yinelenen odur.
2. Azar azar ölçekleyin: işe yarayana daha fazla bütçe (kazanmaya devam ettiği sürece 2 ya da 3 günde bir %20), asla aynı anda üç şeyi değiştirmeden.
3. Ancak ondan sonra ikinci pazar ya da ikinci kanal.

## Adım 6 · Henüz doğrulanmadıysa

Kanala göre tablo ve öğrenilenlerle kapatın. **Sonraki adım, üçünden biri, işletme sahibi karar verir:** başka bir açı (`brief-angulo-oferta` Adım 3, açık açılar) · başka bir satış biçimi · duraklatmak. Duraklatılan duraklatılmış kalır. Ne zaman “doğrulanmadı” denir: satış olmadan toplam harcama bir satışın marjının 2 katını geçtiğinde ya da 7 gün boyunca hiçbir işaret olmadığında.

## Kart (“X nasıl gidiyor?”)

```
📦 [ürün] · lansman ([tarih])
🟢 LP1 - LP4 · brief, şablon, açı ve teklif
🟡 LP7 kapak · B seçeneği için onayınızı bekliyor
⚪ LP8 ürün · kapakla başlıyor
🟡 LP13 kanal · WhatsApp cevapları hazır, 3 paylaşımdan 2'si
Sıradaki: kapak için onayınız
```
