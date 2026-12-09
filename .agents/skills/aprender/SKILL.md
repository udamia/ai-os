---
name: aprender
description: Oturumun dersleri. Sohbeti hatalar, ancak birkaç denemeden sonra işe yarayan şeyler ve işletme sahibinin düzeltmeleri için tarar; her birini işaretiyle (“X yapmak üzeresin → dur”) bir ders olarak yazar, numaralandırır ve memoria/lecciones.md dosyasına ekleyerek, var olanı güçlendirerek ya da yerine geçirerek kaydeder. Biri “öğren”, “ne öğrendik?”, “dersleri çıkar”, “bu bir daha olmasın”, “hatayı not et” dediğinde, bir şey ters gittikten sonra ve “toparla” (ordenar) öncesinde kullan. lecciones-del-dia'nın tam sürümüdür.
---

# Öğrenmek: her hatanın bedeli yalnızca bir kez ödenir

Her hata uyarısıyla birlikte bir derse dönüşür: “bunu yapmak üzereyken önce bunu oku”. Beyni canlı tutan üç mekanizmadan biridir (toparlamak, öğrenmek, budamak: `memoria-y-skills`).

## AP1 · Adayları bul

Sohbeti gözden geçir ve şunları not et:

- Asistanın bir hatası: yanlış bir bilgi, uygulanmamış bir kural, önlenebilir bir nedenle başarısız olan bir komut.
- İşletme sahibinin bir düzeltmesi (“hayır, öyle değil”, “sana söylemiştim…”).
- Ancak birkaç denemeden sonra işe yarayan bir şey.
- İşletme sahibinin, asistanın uyararak ya da durdurarak önleyebileceği bir hatası.

**Yalnızca, onu okuduktan sonra gelecekteki bir asistan bir şeyi farklı yapacaksa sayılır.** Yazılı bir kuralın zaten söylediği ve yalnızca okunmamış bir şey yeni bir ders değildir: var olanın tekrarıdır (AP3).

## AP2 · Yaz ve göster

Her aday bir numara ve dört satırla:

```
L<n> · <birkaç kelimeyle konu>
Ne oldu: <olgu, tarihiyle>
Neden: <belirti değil, sebep>
Nasıl önlenir: <kural>
İşaret: <X yapmak üzeresin → dur ve Y yap>
Nereye gider: <yeni ders | L<m>'yi güçlendirir | L<m>'nin yerine geçer | AGENTS.md içinde kural | bir Skill>
```

**Neyin kendiliğinden kaydedileceği, neyin sorulacağı:**
- Sistemi hızlandıran dersler (işletme sahibi için daha az adım, daha az tekrar eden soru, daha az takılma) **sormadan kaydedilir** ve sonunda gösterilir: “bunlardan biri yanlışsa hangisi olduğunu söyleyin, çıkarayım”.
- İşletme sahibine bir adım ekleyen ya da `AGENTS.md` içindeki katı bir kurala dokunan dersler **önce gösterilir** ve yalnızca işletme sahibi onaylarsa yazılır: “Hangilerini kaydedeyim? Hiçbiri de olur.” Onaylanmayan yazılmaz.

## AP3 · Yazmadan önce ara

`memoria/lecciones.md` içinde konuyu ara (grep).

- **Benzeri yok → EKLE:** aşağıdaki biçimde ders.
- **Aynısını söyleyen var → GÜÇLENDİR:** vakayı tarihiyle ekle ve kez sayacını artır.
- **Tersini söyleyen var → YERİNE GEÇ:** eskisi “<tarih> tarihinde L<n> YERİNE GEÇTİ” diye işaretlenir. Hiçbir şey silinmez.
- Bir sürecin kuralıysa, o sürecin Skill'ine de, kullanıldığı adıma eklenir.

`memoria/lecciones.md` içindeki biçim:

```
### L<n> · <konu> · <tarih> · kez: 1
İşaret: <X> yapmak üzereysen dur ve <Y> yap.
Neden: <ne oldu ve ne zaman>.
Nasıl: <somut eylem>.
```

## AP4 · Merdiven

| Kaç kez söylenmesi gerekti | Ne yapılır |
|---|---|
| 1 | `memoria/lecciones.md` içinde ders |
| 2 | `kez: 2` ve **`AGENTS.md` için bir satır önerilir** (işletme sahibinin onayıyla düzenlenir) |
| 3 | `kez: 3` ve **bir koruma önerilir**: bir betikte kontrol, Skill'de zorunlu bir adım ya da otomatik bir hatırlatma. Üç kez tekrarlanması gereken bir kural daha iyi yazılarak düzelmez |

## AP5 · Tavan

`memoria/lecciones.md` yaklaşık 60 canlı dersi geçmez. Bu sayıya yaklaşınca eklemeden önce: bir betiğin zaten uyguladığı dersler “Artık otomatik olanlar” bölümüne taşınır; aynı sebebe sahip iki ders birleştirilir; 90 gündür tekrarlanmayanlar “Geçmiş” bölümüne taşınır. Bunu budama yapar (`memoria-y-skills`), işletme sahibinin onayıyla.

## AP6 · Kapanış

```
🧠 Dersler <tarih>
Kaydedildi: L<n> yeni · L<m>, L<k>'yi güçlendiriyor (2. kez)
Kaydedilmedi: L<j>
Karar verilecek: <AGENTS.md için önerilen satır ya da koruma, varsa>
```

Bu Skill yedeklemeyi (commit) yapmaz: onu `ordenar` yapar. Birlikte gidiyorlarsa önce `aprender`, sonra `ordenar`.

## Kurallar

- Kimse suçlanmaz: ders, sistem onu tekrarlamasın diyedir.
- Bir derste müşteri bilgisi ya da şifre olmaz.
- Kesin tarihler (15.03.2026), asla “dün” değil.
- Bir ders bir işarettir, paragraf değil: 4 satıra sığmıyorsa daha fazla metin değil, bir koruma ister.
