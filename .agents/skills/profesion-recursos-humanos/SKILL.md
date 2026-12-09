---
name: profesion-recursos-humanos
description: İşe alım ya da insan kaynakları işi yapan birinin (danışmanlık firması, İK ekibi, bağımsız işe alım uzmanı) asistanıyla günlük işi: pozisyon tanımı ve iş ilanı, anonimleştirilmiş özgeçmişlerin ilk sıralaması, yetkinlik bazlı mülakat rehberleri, zor duyuru, 30-60-90 işe alıştırma, temalara dönüştürülmüş çalışan anketleri, şirketlere teklifler, ücretler. Meslek insan kaynakları olduğunda empezar tarafından devreye sokulur. İnsanlarla ilgili kararları bir insan verir.
---

# İnsan kaynakları ve işe alım: insanlara daha çok, evraka daha az zaman

Asistan mekanik kısımla ilgilenir: iş ilanları, ilk eleme, mülakat rehberleri, duyurular. **Pazarlığı olmayan kural: adayların ve çalışanların kişisel verileri anonimleştirilir ve insanlarla ilgili kararları siz verirsiniz.**

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Kimin için çalıştığınız (müşteri şirketler, kendi şirketiniz), en sık hangi profilleri aradığınız.
- Nasıl ücret aldığınız (arama başına, maaşın yüzdesi, aylık sabit ücret, saat başına) ve bir aramanın neleri kapsadığı.
- Süreciniz (ilan, eleme, mülakatlar, kısa liste, referanslar) ve ne kadar sürdüğü.
- Hangi araçları kullandığınız (kariyer siteleri, ATS, tablolar).
- Ülkenizin iş ve veri yasalarının işe alımda sizden ne istediği (neyin sorulamayacağı, veriler için açık rıza; Türkiye'de KVKK).

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Bir arama açmak | 1. prompt: pozisyon tanımı ve doğru profili çeken bir ilan |
| 80 özgeçmiş geliyor | 2. prompt: anonimleştirilmiş özgeçmişler üzerinde ağırlıklı ölçütlerle ve önyargı uyarısıyla ilk sıralama |
| Mülakat yapmak | 3. prompt: yetkinlik bazlı rehber, neye kulak verilecek, uyarı işaretleri, neyin sorulmayacağı |
| Zor bir şeyi duyurmak | 4. prompt |
| Biri yeni katılıyor | 5. prompt: 30-60-90 işe alıştırma |
| Çalışan anketi | 6. prompt: 200 açık uçlu cevap temalara ve eylemlere dönüşür |
| Aday takibi | Arama başına `clientes-privado/seguimiento.csv`: aşama, sonraki adım, tarih |
| Ücretler | Aramanın kilometre taşlarına göre `cobros.csv` |

## Hazır prompt'lar

**1 · Pozisyon tanımı + iş ilanı**
> [şirket: sektör, büyüklük, 2 satırda kültür] şirketinde [pozisyon] araması için iki parça yaz: 1) pozisyon tanımı: misyon, sorumluluklar, olmazsa olmaz ve tercih sebebi nitelikler (gerçekten ayrılmış), 2) [kariyer sitesi / LinkedIn] için ilan: bir talep listesi değil, meydan okumayı ve kültürü satmalı. Ton [resmi / samimi]. Yasanın yasakladığı şartlar yok (yaş, cinsiyet, medeni durum…).

Olmazsa olmazları tercih sebeplerinden dürüstçe ayırmak başvuruların kalitesini ikiye katlar.

**2 · Özgeçmişlerin ilk sıralaması**
> [N] anonimleştirilmiş özgeçmiş (ad, yaş, fotoğraf ya da kişisel veri olmadan) ve aradığımız profili yüklüyorum: [ağırlıklı ölçütler]. Bana şunları ver: 1) aday (koduyla), ölçüte göre puan, toplam puan ve mülakatta neyin kontrol edileceğiyle bir tablo, 2) ilk 5 hakkında mini bir rapor. Önemli: yalnızca kanıtlanmış deneyimi ve becerileri değerlendir. Ölçütlerimden herhangi biri önyargı yaratabiliyorsa işaretle.

Anonimleştirmek yalnızca hukuki bir mesele değildir: değerlendirmeyi iyileştirir. İnsanlarla ilgili son söz her zaman insanındır.

**3 · Yetkinlik bazlı mülakat rehberi**
> [pozisyon] için şunları değerlendiren bir mülakat rehberi ver: [yetkinlikler]. Her biri için: geçmiş davranışa dair 2 soru (durum, görev, eylem, sonuç), iyi bir cevapta neye kulak verilecek ve neyin uyarı işareti olduğu. Pozisyon için 3 teknik soru ve [ülke]de yasal olarak soramayacağım soruların listesini ekle.

**4 · Zor duyuru**
> [durum, örneğin: ekip yapısında bir değişiklik] hakkında bir iç duyuru yaz. Gerçek bağlam: [ne oluyor ve neden]. İnsanların muhtemelen korktuğu şey: [endişeler]. Boş kurumsal söylem olmadan dürüst, empatik ton. Yapı: ne değişiyor, neden, ne DEĞİŞMİYOR, sonraki adımlar ve sorular için bir kanal. Örtmeceli dil yok: kötü haberse saygıyla söylenir.

“Ne DEĞİŞMİYOR” bölümü kaygıyı en çok azaltan bölümdür.

**5 · 30-60-90 işe alıştırma**
> [üst pozisyon]a bağlı çalışacak [pozisyon] için 30-60-90 günlük işe alıştırma planını ver. Pozisyonun ilk yıl hedefleri: [hedefler]. Her aşama için: neyi öğrenmesi gerekiyor, kiminle tanışmalı, bunu hangi küçük teslim kanıtlar ve yöneticisi iyi gittiğini nasıl anlar.

**6 · Çalışan anketi: açık uçlu cevaplardan temalara**
> Çalışan anketinden [N] açık uçlu cevap (anonimleştirilmiş): [yapıştırın]. 1) Sıklıklarıyla temalara grupla, 2) tema başına temsili 2 yorumu alıntıla (kelimesi kelimesine), 3) acil olanı önemli olandan ayır, 4) tema başına somut bir eylem öner.

**7 · Bir şirkete teklif**
> [şirket] ile toplantı notlarıyla [yapıştırın] [pozisyon] araması için teklifi hazırla: profilin ve bağlamın anlaşılması, süreleriyle adım adım süreç, neyi garanti ettiğim ([N] ay içinde yenisini bulma), onlardan neye ihtiyacım var, ücretler [karttan] ve ödeme koşulları.

## Tipik mesajlar

- **İlerleyen bir adaya:** “Merhaba [ad], ayırdığınız zaman için teşekkürler. Bir sonraki aşamaya geçmek istiyoruz: [ne olduğu]. [seçenekler] size uyar mı?”
- **İlerlemeyen bir adaya (her zaman cevap verilir):** “Merhaba [ad], katıldığınız için teşekkürler. Bu arama için [ölçüt]e daha yakın profillerle ilerliyoruz. Sizin için uygunsa özgeçmişinizi gelecekteki aramalar için saklayacağız.”
- **Şirkete haftalık güncelleme:** “[pozisyon] aramasının durumu: [N] başvuru, [N] mülakat, kısa listede [N]. Bu hafta: [sırada ne var]. Sizden ihtiyacım olan: [mülakatlar için uygunluk].”
- **Ücretler:** “[pozisyon] işe alımı kesinleştiğine göre, [tarih] vadeli [tutar] tutarındaki fatura ekte.”

## Asla yapılmayanlar

- Asistanda **asla ad, yaş, fotoğraf ya da kimlik numarası içeren özgeçmiş ya da çalışan verisi yok**. Her zaman önce anonimleştirin. KVKK bunu gerektirir ve üstelik değerlendirmeyi iyileştirir.
- **Asistan düzenler ve önerir; insanlarla ilgili kararı bir insan verir.** İşe alım, değerlendirme ve işten çıkarma insan muhakemesi ve hukuki dayanak gerektirir.
- İlanlarda ve mülakatlarda ayrımcı soru ya da şart yok.
- Hassas duyurular: taslak olarak, yayımlanmadan önce sorumlu kişi (hukuk, yönetim) tarafından incelenmiş.
- İlerlemeyenler dahil her adaya cevap verilir.

## Bu hafta

Eksiksiz bir süreç seçin (bir arama ya da bir duyuru) ve yazılı kısmın tamamını asistanla yapın. Zamanınız belgelere değil, konuşmalara gider.
