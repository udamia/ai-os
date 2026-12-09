---
name: profesion-veterinario
description: Bir veteriner kliniğinin, pet kuaförünün ya da muayenehanesi olan bir pet shopun asistanıyla günlük işi, yönetim ve iletişim için: randevular, aşı ve parazit hatırlatmaları, hayvan sahibine muayene sonrası talimatlar, aşamalı ameliyat ve tedavi teklifleri, ödemeler, WhatsApp cevapları (acil durumlar, saatler, fiyatlar), hayvan sahipleri için eğitim malzemeleri, yorumlar ve içerik. Meslek veteriner olduğunda empezar tarafından devreye sokulur. Asla mesajla teşhis değil.
---

# Veteriner kliniği: hastaları getiren hatırlatmalar ve muayeneyi bölmeyen bir WhatsApp

Bir veteriner kliniğinde takvim işin kendisidir: aşılar, parazit uygulamaları, kontroller. Asistan o takvimi tutar, tekrar eden soruları cevaplar ve hayvan sahiplerinin anladığı teklifler hazırlar. **Klinik iş sizindir: WhatsApp'tan asla teşhis yok.**

## İşletmeniz hakkında bilmem gerekenler (`empezar` sorar)

- Hizmetler ve fiyatlar: muayene, aşılar, parazit uygulamaları, kısırlaştırma, sık yapılan ameliyatlar, pet kuaförü, yatış, ev ziyaretleri.
- Saatler, mesai dışı ya da acil durumlar (alıp almadığınız ve ne kadar tuttuğu; almıyorsanız nereye yönlendirdiğiniz).
- Hatırlatmalar için uyguladığınız sağlık planı (türe ve yaşa göre aşı takvimi).
- Ödeme yöntemleri, ameliyatlar için taksitler, kapora.
- En sık tekrarladığınız muayene sonrası talimatlar (ameliyat sonrası, parazit ilaçları, beslenme).

## Günlük iş

| Görev | Asistan nasıl yapar |
|---|---|
| Aşı ve parazit hatırlatmaları | Hasta başına `clientes-privado/seguimiento.csv` (hayvanın ve sahibinin adı): `proximo_paso` = “X aşısı”, `fecha_proximo`; sabah bildirimi onları getirir ve mesaj taslak olarak hazırlanır |
| Randevular | Bir gün önce onay; pet kuaförü için teslim alma saatiyle |
| Muayene sonrası | 1. prompt: çıkar çıkmaz sahibine açık talimatlar |
| Ameliyat ya da tedavi teklifi | 2. prompt: aşamalara göre, neler dahil, ödeme planı |
| WhatsApp'tan acil durumlar | Şablon: şimdi ne yapmalı ve nereye gitmeli; asla teşhis yok |
| Eğitim malzemeleri | 3. prompt: konu başına bir sayfa (yeni yavru, yaşlı hayvan, kızgınlık, havai fişekler) |
| Ödemeler | `cobros.csv` |
| Yorumlar ve sosyal medya | `plantillas/resenas.md`; hastalarla `contenido-organico` (sahibinin izniyle) |

## Hazır prompt'lar

**1 · Muayene sonrası talimatlar**
> [tür, yaş] hayvanın [kısırlaştırma / aşı / X tedavisi] sonrası için sahibine talimatları yaz: ilk 24 ila 48 saatte ne yapmalı, saatleriyle ilaçlar [köşeli parantez içinde, ben dolduracağım], ne yedirmeli, ne normaldir, hemen aranmasını gerektiren belirtiler ve telefon numarası. Güven veren ton, en fazla 10 satır, WhatsApp için.

**2 · Sahibinin anladığı bir teklif**
> [tür, boyut, yaş] için [işlem] teklifini fiyatlarımla hazırla: neler dahil (ameliyat öncesi kontroller, anestezi, yatış, ilaçlar, kontroller), neler değil, kaç ziyaret, ödeme planı [karttan] ve işlem sırasında bir şey çıkarsa ne olur. Açık dil, korkutmadan, küçümsemeden. Tek sayfa.

**3 · Hayvan sahipleri için malzemeler**
> [konu, örneğin: evi bir yavruya nasıl hazırlarız / yaşlı bir köpeğin bakımı / sıcak çarpması / havai fişek korkusu] konusunu ön bilgisi olmayan bir hayvan sahibi için açıkla: 5 pratik ipucu, sık yapılan 3 hata, uyarı işaretleri ve ne zaman gelinmeli. Tek sayfa, samimi ton. İlaç talimatı yok.

**4 · Hatırlatma planı**
> Sana verdiğim sağlık takvimiyle [türe ve yaşa göre aşılar ve parazit uygulamaları] hatırlatma tablosunu kur: ne, ne zaman (bir öncekinden kaç hafta ya da ay sonra) ve her biri için sahibine kısa mesaj. Onu hasta başına seguimiento.csv dosyasına yükleyeceğim.

**5 · Hastaları geri kazanmak**
> 12 aydan uzun süredir gelmeyen hayvan sahipleri için iki mesaj yaz: biri aşılı yıllık kontrol için, diğeri tedaviyi yarıda bırakan için. Kısa, hayvana sevgiyle (adını kullan), baskısız, randevu teklifiyle.

## Tipik mesajlar

- **Randevu:** “Merhaba! [hayvanın adı] için [gün] günü saat [saat]'te randevumuz var. Lütfen onu [aç karnına / tasmalı / taşıma çantasında] getirin. Teyit edebilir misiniz?”
- **Aşı hatırlatması:** “Merhaba [ad], [hayvan]ın bu hafta [X] aşısı var. Randevu ayarlayalım mı? Ücreti [fiyat].”
- **WhatsApp'tan acil durum:** “[hayvan] [ciddi belirti] ise beklemeyin: onu hemen [adres]e getirin ya da [24 saat açık veteriner acil]e gidin. Onu mesajla değerlendiremem. Yoldayken: [onu hareketsiz ve sıcak tutmak gibi güvenli, genel bir talimat].”
- **Pet kuaförü:** “[hayvan] hazır, saat [saat]'ten itibaren alabilirsiniz. Ücreti [fiyat], ödeme [yöntemler] ile.”
- **Muayene sonrası:** “[hayvan]ın talimatları burada: [1. prompt]. Bir şey tuhaf gelirse bana yazın.”

## Asla yapılmayanlar

- **WhatsApp'tan ya da asistandan asla teşhis veya ilaç yok.** Dozlar, ilaçlar ve tedaviler muayenede sizindir.
- **Hayvan sahiplerinin bilgileri yalnızca `clientes-privado/` içinde.** Hayvanın adı mesajlarda kullanılabilir; sahibinin adı ve adresi sosyal medyada kullanılmaz.
- Acil durumlar: bot onları hemen iletir (`whatsapp/flujos/` içindeki kırmızı liste “kanama”, “nefes almıyor”, “nöbet”, “zehir”, “araba çarptı” kelimelerini içerir); bir insan cevap verir.
- Reklam: sahibinin izni olmadan hasta fotoğrafı yok, iyileşme vaadi yok.
- Reçeteleri ve belgeleri (aşı karnesi, seyahat) siz imzalarsınız; asistan biçimi hazırlar.

## Bu hafta

Bu ayın hastalarının yaklaşan aşılarını `seguimiento.csv` dosyasına yükleyin. Sabah bildirimi her gün kime hatırlatma yapacağınızı söyler.
