---
name: profesion-disenador
description: Bağımsız bir tasarımcının, fotoğrafçının, videografın ya da yaratıcı meslek sahibinin asistanıyla günlük işi: müşteri brief'i (teklif vermeden önceki sorular), revizyon turlarıyla kapsama göre teklifler, “bu teklifte yoktu” e-postası, önerileri sunmak, parçalar için metin, taslak olarak sözleşmeler ve kullanım hakları, portfolyo ve kendi içeriğiniz, aşamalara göre ödemeler. Meslek tasarım ya da yaratıcı iş olduğunda empezar tarafından devreye sokulur.
---

# Tasarım ve yaratıcı iş: değerini isteyin ve bitmeyen revizyonları durdurun

Bağımsız bir yaratıcı için en zor şey iş değildir: hiç gelmeyen brief, sürekli uzayan kapsam ve geciken ödemedir. Asistan üçünü de düzene sokar.

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Ne yaptığınız (marka kimliği, sosyal medya parçaları, web, fotoğraf, video, illüstrasyon) ve ne tür müşteriler için.
- Nasıl ücret aldığınız (proje başına, saat başına, aylık paket), neleri kapsadığı ve kaç revizyon turu olduğu.
- Kapora, teslimler, son dosyalar ve kullanım hakları politikanız.
- Teklif vermeden önce cevabına ihtiyacınız olan 5 soru.
- Araçlarınız ve teslim ettiğiniz biçim.

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Yeni müşteri | 1. prompt: teklif vermeden önce gönderilecek brief anketi |
| Teklif | 2. prompt: kapsama göre, revizyon turları, süreler, neler dahil değil, kapora |
| Kapsam dışı “Bunu değiştirebilir misin?” | 3. prompt: ek ücretle samimi ve kararlı e-posta |
| Bir öneri sunmak | 4. prompt: sunumun anlatısı (sorun, konsept, uygulamalar) |
| Parçalar için metin | Reklamlar için `guiones-y-copys`; parçalar için müşterinin tonunda metin |
| Sözleşme ve kullanım hakları | 5. prompt: genelde neleri kapsadığıyla taslak; tutar gerektiriyorsa bir avukat inceler |
| Aşamalara göre ödemeler | `cobros.csv` (kapora, onay, teslim) |
| Portfolyo ve sosyal medya | `contenido-organico`: biten her iş, süreç ve sonuç |

## Hazır prompt'lar

**1 · Brief anketi**
> [iş türü] için teklif vermeden önce müşteriye gönderdiğim anketi hazırla: sırasıyla 8 ila 12 soru (ne, kimin için, ne için, bugün elinde ne var, örnekleriyle neyi sevip neyi sevmediği, süre, tahmini bütçe, kim onaylıyor, hangi dosyaları var). Samimi ton; boş kalmasın diye her soru örnek bir cevapla. Bir form için bir sürüm ve WhatsApp için bir sürüm.

**2 · Kapsama göre teklif**
> Bu brief'le [yapıştırın] fiyat listemi kullanarak [iş] için teklifi hazırla: 1) neye ihtiyaçları olduğunu anladığım (kendi kelimeleriyle), 2) somut teslimlerle aşamalara göre kapsam, 3) kaç revizyon turunun dahil olduğu ve ek bir turun ne kadar tuttuğu, 4) her aşamanın onayından itibaren süreler, 5) neler dahil değil (metin, fotoğraflar, baskı, hosting…), 6) kapora, ödeme koşulları ve kullanım hakları. [karttan] geçerli. Tek sayfa.

**3 · “Bu teklifte yoktu”**
> Müşteri [aşama]yı onayladıktan sonra [değişiklik] istiyor. Samimi ve kararlı bir mesaj yaz: isteği anlıyorum, kararlaştırılan kapsamın dışında (tekliften satırı alıntıla), bunu [tutar ve gün] karşılığında ek iş olarak memnuniyetle yaparım ya da bir sonraki aşamaya ekleyebiliriz. Özür dilemeden, kapıyı kapatmadan. E-posta sürümü ve WhatsApp sürümü.

**4 · Bir öneri sunmak**
> [müşteri, sektör]ye [marka kimliği önerisi / kampanya / web sitesi] sunmak için sunum akışını hazırla: 1) onların kelimeleriyle sorun, 2) tek cümlede konsept, 3) sorunu neden çözdüğü, 4) uygulamalar (nerede görüldüğü), 5) sırada ne var ve onlardan neye ihtiyacım var. Ve cevaplarıyla en olası 5 itiraz.

**5 · Sözleşme ve kullanım hakları (taslak)**
> [iş türü] için bir hizmet sözleşmesi taslağı hazırla: taraflar [köşeli parantez içinde], kapsam (tekliften), süreler, ödemeler, revizyon turları, kullanım haklarının devri (müşterinin işle neler yapıp yapamayacağı), portfolyomda kullanım, iptal edilirse ne olacağı, kaynak dosyaların mülkiyeti. Ülkeye göre hangi maddelerin bir avukat tarafından incelenmesi gerektiğini söyle (Türkiye'de Fikir ve Sanat Eserleri Kanunu'nu akılda tutun).

**6 · Bir parça için metin**
> [müşteri, sektör] için [parça: paylaşım, el ilanı, banner], şu tonda [müşterinin örneklerini yapıştırın]: 3 başlık seçeneği (en fazla 6 kelime), tek satırlık bir alt başlık, bir harekete geçirici çağrı. Boş sıfatlar yok, fazladan ünlem işareti yok.

## Tipik mesajlar

- **Yeni soru:** “Yazdığınız için teşekkürler! Size doğru bir teklif verebilmem için 8 kısa soru: [link ya da liste]. Bununla teklifi size [süre] içinde gönderirim.”
- **Kapora:** “Başlamak için [yöntemler] ile [%50] kaporaya ([tutar]) ihtiyacım var. Elime geçer geçmez [tarih]te başlıyorum ve ilk teslim [tarih]te.”
- **Teslim:** “İşte [aşama]: [link]. Dahil [N] revizyon turunuz var; hızlı ilerleyebilmemiz için bütün yorumlarınızı tek bir mesajda birlikte gönderin.”
- **Son ödeme:** “Son dosyalar hazır, kalan [tutar] için bilgiler burada. Elime geçer geçmez kaynak dosyaları ve imzalı kullanım haklarını gönderiyorum.”

## Asla yapılmayanlar

- **Son dosyalar son ödemeden önce teslim edilmez.** Asistan teslim linki göndermez: siz gönderirsiniz.
- Fiyatlar yalnızca karttan; asistandan “size daha ucuza yaparım” yok.
- Haklar: bir müşteri işinde asla lisanssız görsel, yazı tipi ya da müzik kullanmayın; lisans ya da sözleşme gerektiriyorsa yapay zekâyla üretilen her şey müşteriye belirtilir.
- Müşteri yayına almadan, izin vermedikçe bir iş portfolyoda paylaşılmaz.
- Sözleşme bir taslaktır: tutar büyükse bir avukat inceler.

## Bu hafta

Teklif vermeden önce her yeni soruya brief anketini gönderin. Kaç gidip gelmeden kurtulduğunuzu sayın.
