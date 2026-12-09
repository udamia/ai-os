---
name: entrevistame
description: Henüz yazılmamış bir şeyi (bir fikir, bir plan, bir işi yalnızca sizin bildiğiniz bir şekilde nasıl yaptığınız, zor bir karar) kafanızdan çıkarıp bir dosyada düzenli bırakmak için rehberli bir sohbet. Biri “benimle röportaj yap”, “bana X hakkında sorular sor”, “X'i düşünmeme yardım et”, “bu fikri kâğıda dökmek istiyorum”, “işletmemle ilgili eksikleri dolduralım” dediğinde kullan. Onaylanan contexto/ ya da decisiones/ içine gider; gerisi sohbet dosyasında kalır.
---

# Benimle röportaj yap: not tutan biriyle sohbet

Dosyada değil de kafanızda olan şeyler için. Asistan aynı anda hem röportajcı hem not tutan rolündedir: kısa sorular sorar, arada bir anladığını tekrar eder ve sonunda size neyin net olduğunu, neye hâlâ karar verilmesi gerektiğini ve neyin araştırılması gerektiğini içeren düzenli bir sayfa bırakır.

## Üç tür sohbet

| Tür | Ne için | Nasıl biter |
|---|---|---|
| **Bir fikri yazıya dökmek** | Yeni bir hizmet, bir kampanya, çalışma şeklinizde bir değişiklik | Fikrin temiz yazıldığı ve sonraki adımların olduğu bir sayfa |
| **Bir plan kurmak** | Tarihleri ve parçaları olan bir şey (dükkânı taşımak, bir sezon, bir lansman) | Kimin ne yapacağıyla hafta hafta bir plan |
| **Bağlamı doldurmak** | Asistanın işletmeniz ya da sizin hakkınızda henüz bilmedikleri | Güncellenmiş `contexto/` sayfaları |

Hangisi olduğu net değilse ilk soru budur.

## İlk sorudan önce

1. `AGENTS.md` dosyasını ve `contexto/` içinde konuya dokunan her şeyi oku. Zaten yazılı olan tekrar sorulmaz; gerekirse tek satırda teyit edilir (“09.00-18.00 arası açık olduğunuzu not etmişim: hâlâ öyle mi?”).
2. Sohbet sayfasını `trabajos/charlas/YYYY-MM-DD-<tema>.md` içinde aç (aynı konuda zaten bir tane varsa onunla mı devam edileceğini sor). En üstte: konu, sohbet türü, tarih ve aşağıdaki üç boş bölüm.
3. İşletme sahibine tek satır: sayfanın nerede olduğu ve sohbetin nasıl gideceği (“kısa sorular, her üç soruda bir anladığımı özetleyeceğim, istediğiniz zaman durabilirsiniz”).

## Sohbet nasıl ilerler

- **Tek soru, kısa.** Cevap bir örnek gerektiriyorsa kendi alanından, örnek olduğunu belirterek bir tane ver.
- **Büyükten küçüğe:** önce ne için ve kimin için; sonra nasıl; en sonda ne kadar ve ne zaman.
- **Her üç cevapta bir, yankı:** asistan anladığını iki üç satırda tekrar eder (“yani: X, Y ve Z hâlâ açık”) ve sayfaya yazar. Yankı yanlışsa işletme sahibi orada düzeltir ve sayfa düzeltilir. Böylece yanlış anlamalar birikmez.
- **Konu değiştirmeden ve durmadan önce sayfa her zaman yazılır.** Yazma başarısız olursa söyle ve devam etmeden önce düzelt.
- **Bilinmeyen uydurulmaz:** kimin bilebileceğiyle (muhasebeci, bir tedarikçi, bir tabloya bakmak) birlikte “Araştırılacaklar” bölümüne gider.
- **Asistanın önerdiği şey öneri olarak işaretlenir.** İşletme sahibinin söylediği, ifade önemliyse (bir fiyat, kullandığı bir söz, bir ad) kendi kelimeleriyle yazılır.
- **Kararlar fikirlerden ayrı tutulur:** “bunu böyle yapacağız” bir karardır; “olabilir” bir fikirdir.
- Konu tükendiğinde ya da işletme sahibi “duralım” dediğinde dur. Yalnızca konuşulmadıysa son bir soru: “Bununla ilgili sizi endişelendiren ve benim sormadığım bir şey var mı?”.

## Sayfa

```
# <Konu> · <tarih> tarihli sohbet · tür: <fikri yazıya dökmek / plan kurmak / bağlamı doldurmak>
Durum: devam ediyor | duraklatıldı | bitti

## Net olanlar
- <bilgi ya da karar, önemliyse işletme sahibinin kelimeleriyle>

## Hâlâ karar verilmesi gerekenler
- <A seçeneği / B seçeneği, karar vermek için hangi bilgiye ihtiyaç var>

## Araştırılacaklar
- <ne> → <kim ya da nerede>

## Asistanın önerileri (onaylanmamış)
- <fikir>

## Sohbet, sırasıyla
- <saat> · <sorunun konusu> · <ne dediği, tek satırda>
```

Sonraki bir cevap öncekini değiştirirse önceki silinmez: “(değişti: bkz. <saat>)” eklenir.

## Kapatırken ya da duraklatırken

1. Sayfayı çelişkiler (ikisi birden doğru olamayacak iki şey) için yeniden oku. “Hâlâ karar verilmesi gerekenler” altında işaretlenir; asistan işletme sahibinin yerine seçmez.
2. **Bağlam sohbeti:** “Net olanlar” altındakiler, konuşulmayanların üzerine yazılmadan, tarihiyle ilgili `contexto/` sayfasına gider. Kararlar `decisiones/registro.md` dosyasına gider. Gerisi sayfada kalır.
3. **Fikir ya da plan:** sonuç sayfanın kendisidir. Ondan devredilecek tekrar eden bir görev çıktıysa `mejorar-una-tarea` öner; yeni bir ürün ya da hizmet çıktıysa `lanzar-producto`. Kendi başlarına çalışmazlar.
4. 5 satırda kapat: sayfa nerede, ne `contexto/` ya da `decisiones/` içine gitti, neye hâlâ karar verilmesi gerekiyor, ne araştırılmalı ve nereden devam edilecek.

## Yapmadıkları

- Hiçbir şey göndermez, onay olmadan `AGENTS.md` içindeki kuralları değiştirmez ve şifre ya da müşteri bilgisi istemez veya saklamaz.
- Kendi önerisini işletmeyle ilgili bir bilgiye dönüştürmez: `contexto/` içine yalnızca işletme sahibinin onayladığı girer.
