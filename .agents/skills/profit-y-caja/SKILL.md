---
name: profit-y-caja
description: Günün, haftanın ya da ayın gerçekte ne kadar para bıraktığı: tahsil edilen gerçek gelir eksi ödenen gerçek giderler, ürün ya da hizmete ve kanala göre, işletmenin Kasa Defteri güncel tutularak. Biri “nasıl gidiyoruz?”, “bu ay ne kadar kazandık?”, “dünün kârı”, “Kasa Defterini güncelle”, “bu rakam tutmuyor”, “her hizmet bana ne bıraktı?”, “ne kadar para var?” dediğinde kullan. Asla tahmin yürütmez: bir rakam eksikse bunu söyler.
---

# Kâr ve Kasa Defteri

**Kâr = gerçekten giren eksi gerçekten çıkan.** Asla ortalamayla, asla sabit bir kurla, asla “aşağı yukarı” değil. Bir kaynak cevap vermezse rakam, sıfır ya da uydurma bir sayıyla değil, o kaynak bekliyor olarak işaretlenmiş şekilde çıkar.

## Rakamlar nerede durur

- **Kasa Defteri:** `clientes-privado/caja.csv` (fecha, tipo, concepto, canal, producto_o_servicio, cliente, monto, moneda, forma_de_pago, comprobante, nota). `tipo` alanı `ingreso` (gelir) ya da `egreso` (gider) olur. Google E-Tablolar kullanıyorsanız aynı yapı; asistan onu bağlayıcıyla okur.
- **Kaynaklar:** ödeme sistemi (Stripe, PayPal, iyzico, mağazanız), banka, nakit, küçük kasa. Ödeme sisteminin size “net” olarak gösterdiği (komisyonundan sonra) girendir. İadeler yapıldıkları gün düşülür.
- **Giderler:** reklam (reklam platformunun paneli, gün gün), malzeme, tedarikçiler, komisyonlar, kargo. **Ayın sabit giderleri** (kira, maaşlar, abonelikler) günden düşülmez: ayın sonucuna gider.

## Bir rakam vermeden önce

1. **Hangi gün ve hangi kesim saati.** “Nasıl gidiyoruz?” bugünün şu ana kadarki hâlidir; “dününki” kapanmış gündür. Söylemezlerse bugün.
2. **Asla önceden verilmiş bir rakam yok.** Her sorduklarında kaynağa yeniden bak. Sohbettekine de, Kasa Defterindekine de değil.
3. **Döviz varsa,** hep kullandığınız aynı kaynaktan günün gerçek kuru (satıra not edilmiş olarak). Kur yoksa rakam orijinal para biriminde çıkar ve bu belirtilir.

## P1 · Günün kârı

```
💰 [gün] [tarih] · kesim [saat]

Tahsil edilen gelir: [tutar] ([N] satış · kanala göre: …)
İadeler: −[tutar]
Günün giderleri: −[tutar] (reklam [x] · malzeme [y] · komisyonlar [z])
GÜNÜN KÂRI: [tutar] 🟢/🔴

Ürün ya da hizmete göre: [her biri satış, gelir, doğrudan gider ve kârla, 0 olsa bile]
Bekleyen: [cevap vermeyen kaynak, varsa]
```

- **Bütün ürünler ya da hizmetler, 0'da olsalar bile.** Eksik olan bir kalem sıfır değil, giriş hatasıdır.
- İki devrede satıyorsanız (yurt içi ve yurt dışı, iki mağaza, iki para birimi), **her biri ayrı ve asla karıştırılmadan**; toplam en altta, kuru belirtilmiş tek bir para biriminde.
- Bir reklamdan gelen satışlar, “öyle görünüyor” diye değil, ödeme sisteminin ya da mağazanın söylediğine (siparişin kaynağı) göre atfedilir.

## P2 · Kasa Defterini güncellemek

- Her gerçek hareket için bir satır. Asistan onları kaynaklardan önerir; siz onaylarsınız, o yazar. Asla “göz kararı” bir şey girmez.
- Belgesiz bir gider yine de `comprobante` = “sin” (yok) ile girilir ve muhasebeci listesine gider.
- Kapanmış bir gün yeniden yazılmaz: bir iade ya da gider geç gelirse **bugünün tarihiyle, “[gün] gününe ait” notuyla bir satır olarak girer**. Böylece iz kalır.

## P3 · Hafta ve ay

```
📊 [ay]
Tahsil edilen gelir · İadeler · Doğrudan giderler · FAALİYET KÂRI
Ayın sabit giderleri (kategoriye göre) · AYIN SONUCU
Ürün ya da hizmete göre: tablo
Kanala göre: tablo
En çok bırakan · En az bırakan · Geçen aya göre ne değişti
```

- Bir ayı kapatmadan önce: bütün giderlerin orada olduğundan emin olun (abonelikler, banka masrafları, ödenen vergiler). Abonelik listesi `contexto/ficha-del-negocio.md` ya da `clientes-privado/suscripciones.md` içinde durur.
- Cebinizden para koyduysanız gelir olarak değil, ayrıca “sermaye katkısı” olarak girer.

## P4 · “Ne kadar para var?” (sabit biçim)

```
TOPLAM: [her şeyin toplamı]
Kullanılabilir (bugün): banka [x] · ödeme sisteminin serbest bıraktığı [y] · nakit [z]
Tahsil edilecek: ödeme sisteminde serbest bırakılmayı bekleyen [a] · borçlu müşteriler [b] (clientes-privado/cobros.csv dosyasından)
Bu hafta ödenecek: [c]
```

## P5 · Tutmayan bir rakam

1. Her sürümün nereden geldiği (hangi kaynak, hangi kesim saati).
2. Canlı kaynağa yeniden bak.
3. Olağan sebepler: brüt ile net (ödeme sistemi komisyonunu alır), reklam hesabının günü ile sizin gününüz (saat dilimleri), iki kez sayılmış bir satış (mağaza ile ödeme sistemi aynı ödemedir), zaten düşülmüş bir iade.
4. Üç satırda cevap ver: rakam, nereden geldiği ve neden farklı olduğu.

## P6 · Denetim (ayda bir, 20 dakika)

Her kaynak Kasa Defterine karşı: ödeme sistemi, banka, nakit, reklam paneli. Kaynak kaynak fark ve sebebini gösteren bir tablo. Açıklanamayan şey öyle söylenir.

## Kurallar

- Kâr = gerçek gelir eksi gerçek giderler. Tahmini hiçbir şey yok.
- Aynı ödemeyi asla iki kez sayma (mağaza ve ödeme sistemi).
- Devreler ve para birimleri ayrı; toplam kuru belirtilmiş olarak.
- Bütün ürünler, 0'da olsalar bile.
- Kaynak yoksa “veri yok”, asla sıfır değil.
- Bu Skill Kasa Defterini okur ve günceller. Ödeme sistemlerine dokunmaz, para taşımaz ya da ödeme yapmaz.
- Müşteri bilgileri yalnızca `clientes-privado/` içinde. İşletmenin rakamları siz istemedikçe Telegram'dan ya da e-postayla gönderilmez.
