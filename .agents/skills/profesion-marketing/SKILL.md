---
name: profesion-marketing
description: Bir sosyal medya yöneticisinin, serbest pazarlamacının ya da küçük bir ajansın asistanıyla günlük işi: marka başına içerik takvimi, her markanın kopyalanmış sesi, reklamların ve paylaşımların ardından değerlendirmesi, reels senaryoları, müşterilere teklifler, müşterinin anladığı aylık raporlar, rakip araştırması, onaylar ve ödemeler. Meslek pazarlama ya da sosyal medya olduğunda empezar tarafından devreye sokulur.
---

# Pazarlama ve sosyal medya: bir öğleden sonrada, her markanın sesiyle bir aylık içerik

Asistan nöbetçi yaratıcı ekibinizdir: takvimler, senaryolar, reklamlar ve raporlar. Genel içerikle dönüşüm getiren içerik arasındaki fark, ona markanın sesini ve daha önce neyin işe yaradığına dair verileri vermektir.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Kaç marka yönettiğiniz ve hangi sektörlerde; her biri için ne yaptığınız (içerik, reklam, ikisi).
- Nasıl ücret aldığınız (paket başına aylık ücret, kampanya başına, reklam harcamasının yüzdesi) ve her paketin neleri kapsadığı (parçalar, reels, raporlar, reklam yönetimi).
- Müşteriyle onay süreciniz (ne zaman, hangi kanaldan, kaç tur).
- Kullandığınız araçlar (zamanlama, tasarım, raporlama).
- İşe yaramış bir aylık rapor ve bir teklif örneği.

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Marka başına ayın takvimi | 1. prompt, ayın 25'inde |
| Her markanın sesi | 2. prompt, marka başına bir kez; `referencias/voz-<marca>.md` içinde kalır |
| Parçalar ve senaryolar | `contenido-organico` (çıta) ve `guiones-y-copys`; reels şablonu için `viralidad` |
| Reklamlar | 3. prompt: yayında olanların değerlendirmesi ve kazananların DNA'sıyla 5 yeni reklam |
| Aylık rapor | 4. prompt: müşteri anlasın ve yenilesin diye |
| Yeni bir müşteriye teklif | 5. prompt |
| Rakipler | 6. prompt: kimsenin doldurmadığı boşluk |
| Onaylar ve ödemeler | `seguimiento.csv` (gönderilen parça, onaylandı), `cobros.csv` (aylık ücret) |

## Hazır prompt'lar

**1 · Ayın içerik takvimi**
> [marka] için [ay] takvimini hazırla: sektör [sektör], kitle [tanım], ayın hedefi [satış / erişim / topluluk]. Eğitici (%40), eğlence ya da trendler (%30), sosyal kanıt (%15) ve doğrudan satışı (%15) karıştıran [N] parça. Tablo: tarih, biçim (reels, karusel, hikâye, paylaşım), parçanın kancası, harekete geçirici çağrı. Her parça markayla ilgili gerçek bir şeyden gelir (sık sorulan bir soru, bir iş, bir sezon).

Yeni hesap, daha çok eğitici; sıcak kitle, daha çok satış.

**2 · Markanın sesi, kopyalanmış**
> Bu [marka]nın sesi. Nasıl yazdığına dair gerçek örnekler: [3 metin yapıştırın]. Önce fark ettiğin kuralları listele (ton, hitap biçimi, uzunluk, kullandığı kelimeler, kullanmadığı kelimeler, emojiler). Sonra bu metinleri tam olarak o sesi koruyarak yeniden yaz: [yapıştırın]. Kuralları yeniden kullanılabilsin diye kaydet.

“Önce kuralları listele” adımı taklidi iki kat isabetli yapar.

**3 · Reklamların değerlendirmesi**
> [platform]daki son [N] reklamımın metinleri ve metrikleri: [her biri için metin + erişim, TO, sonuç başına maliyet]. 1) Kazananlarda hangi kalıpları görüyorsun? (kanca, uzunluk, açı, harekete geçirici çağrı) 2) Kaybedenlerin ortak noktası ne? 3) Kazananların DNA'sına dayanarak, birbirinden farklı açılarla, fiyatsız 5 yeni reklam yaz.

Bunu 15 günde bir yapın: kimsenin vakit bulamadığı iyileştirme toplantısıdır.

**4 · Müşterinin anladığı aylık rapor**
> [marka]nın ay verileri: [ana metrikler ve önceki ayla karşılaştırma]. Raporu hazırla: 1) jargonsuz 3 cümlede özet, 2) ne işe yaradı ve neden (parçasıyla), 3) ne yaramadı ve neyi ayarlıyoruz, 4) gelecek ayın planı, 5) müşteriden neye ihtiyacım var. Müşteri teknik değil: “erişim” evet; “BGBM” açıklanır ya da çıkarılır.

**5 · Notlardan teklife**
> Olası bir müşteriyle toplantı notları: [yapıştırın]. Teklifi hazırla: 1) onların kendi kelimeleriyle teşhis, 2) aylara göre çalışma planı, 3) somut teslimler (parça, reels, rapor sayısı), 4) onlardan neye ihtiyacım var (erişimler, 48 saat içinde onaylar, malzeme), 5) yatırım [karttan]. Tek sayfa, dolgusuz satan.

**6 · Rakip araştırması**
> [marka]nın rakiplerine ait herkese açık malzeme: web sitelerindeki metinler, yayındaki reklamlar (Meta Reklam Kütüphanesi'nden) ve son paylaşımlar [yapıştırın]. Analiz et: 1) her birinin kullandığı temel vaat, 2) hangi açılar ve itirazlar üzerinde çalışıyorlar, 3) [marka, onu farklı kılanla] hangi boşluğu doldurabilir, 4) o boşluk için 5 kampanya fikri.

**7 · İlgiyi tutan reels senaryoları**
> [kitle tanımı] kitlesi için [marka]ya [süre] saniyelik 5 reels senaryosu yaz. Her biri: ilk 2 saniyede bir kanca (görsel + cümle + ekran metni), çekilebilir 3 maddede gelişme, kapanış. Merak ya da tanıdıklık uyandıran kancalar, boş tık tuzağı değil. Fiyat yok.

## Tipik mesajlar

- **Parçaları onaya göndermek:** “Gelecek haftanın parçaları burada: [link]. [gün] gününden önce onay verirseniz planlandığı gibi yayımlanırlar. Değişiklikler lütfen tek bir mesajda, hepsi birlikte.”
- **Zamanında onaylamayan müşteri:** “Parçaların [gün] günü yayımlanması için bugün onayınıza ihtiyacım var. Gelmezse onları bir sonraki haftaya alırım ve bu hafta [B planı] yayımlarız.”
- **Aylık ücret:** “[tarih] vadeli, [tutar] tutarındaki [ay] faturası ekte. Ayın raporu da ekte.”
- **Paket dışı istek:** “Bu, [N] parçalık paketin parçası değil; [tutar] karşılığında ek olarak yapabilirim ya da gelecek aya ekleyebilirim. Hangisini tercih edersiniz?”

## Asla yapılmayanlar

- **Asla markanın sesi ya da neyin işe yaradığına dair veri olmadan içerik yok:** bunlar olmadan asistan görüş bildirir; verilerle iyileştirir.
- **İnsan elinden geçmeden yayın yok:** asistan %90'ını yapar; son %10'u (dokunuş, yerel ayrıntı) siz eklersiniz.
- Her ülkedeki **platform politikaları ve reklam kuralları:** izleyicinin kişisel özellikleri hakkında iddia yok, sağlık ya da para vaadi yok, uydurma müşteri yorumu yok, kaynaksız rakam yok. Reklamlar için liste `evaluar-landing` içinde.
- Müşterilerin hesaplarına erişim: kendi kullanıcınızla ve en az izinle; asla bu klasörde ya da sohbette şifre yok.
- Sonuçlar: olduğu gibi raporlanır; metrikler süslenmez.

## Bu hafta

Bir marka seçin ve haftalık içeriğinin tamamını (takvim, senaryolar, metinler) asistanla yapın. Saatleri normal haftanızla karşılaştırın.
