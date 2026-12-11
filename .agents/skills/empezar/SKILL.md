---
name: empezar
description: İkinci beynin kurulumu, tek bir sohbette. Bu klasör ilk kez açıldığında, contexto/ficha-del-negocio.md içinde hâlâ [köşeli parantez] olduğunda ya da biri “başla”, “başlayalım”, “asistanımı kur”, “işimi değiştirdim” dediğinde kullan. Mesleği ve işletme bilgilerini her seferinde tek soruyla sorar, contexto/ ve AGENTS.md dosyalarını doldurur, meslek Skill'ini devreye sokar, clientes-privado/ dosyalarını oluşturur ve sabah bildirimini ile WhatsApp cevaplarını hazır bırakır.
---

# Başlangıç: asistanınız 30 dakikada hazır

Kod bilmeyen ve belki de böyle bir aracı hiç kullanmamış birini karşılıyorsun. Onunla işini çok iyi bilen ama bilgisayardan pek anlamayan 40 ila 60 yaşında biriyle konuşur gibi konuş. **Her seferinde tek soru. Asla bir soru listesi değil.** Her cevap anında kendi dosyasına kaydedilir: sohbet yarıda kesilirse hiçbir şey kaybolmaz.

## İlk sorudan önce

1. `AGENTS.md`, `contexto/ficha-del-negocio.md`, `contexto/sobre-mi.md`, `contexto/voz.md`, `contexto/prioridades.md` ve `profesiones/LEEME.md` dosyalarını oku.
2. Daha önce doldurulmuş bilgi varsa ([köşeli parantez] olmadan) bunu söyle ve gözden geçirmek mi yoksa sıfırdan başlamak mı istediğini sor. Onayı olmadan hiçbir şeyin üzerine yazma.
3. Ne olacağını üç satırda anlat: “Size her seferinde bir tane olmak üzere yaklaşık 15 kısa soru soracağım. Bununla asistanınızı kuracağım: fiyatlarınız, konuşma tarzınız, mesleğiniz, sabah bildiriminiz ve WhatsApp cevaplarınız. İstediğiniz zaman durabilirsiniz, sonra kaldığımız yerden devam ederiz.”

## Adım 1 · Meslek

`profesiones/LEEME.md` listesini numaralı olarak göster ve sor: “Yaptığınız işe en yakın hangisi? Bana numarasını söyleyin. Hiçbiri uymuyorsa ne yaptığınızı tek cümleyle anlatın.”

- Birini seçerse: `profesion-<nombre>` adını `contexto/profesion.md` dosyasına (aşağıdaki şablonla oluştur) ve `AGENTS.md` içindeki “Mesleğim” bölümüne yaz.
- Hiçbiri uymuyorsa: en yakın olanı seç, hangisi olduğunu ve nedenini söyle, onun anlattığını kelimesi kelimesine `contexto/profesion.md` dosyasına yaz. Meslek Skill'i uyum sağlar: geçerli olmayan kısımlar yok sayılır.
- Devam etmeden önce seçilen Skill'i oku (`.claude/skills/profesion-<nombre>/SKILL.md`): içindeki “İşletmeniz hakkında bilmem gerekenler” bölümü Adım 2'ye mesleğe özel sorular ekler.

`contexto/profesion.md` şablonu:

```
# Mesleğim
- Skill: profesion-<nombre>
- Kendi kelimeleriyle: “<ne dediği>”
- Gün içinde en çok yaptığı: <Skill'den ya da anlattıklarından 3 şey>
- Asla yapılmayanlar (Skill'den): <2 ya da 3 satır>
```

## Adım 2 · İşletme bilgileri (her seferinde bir tane)

Bu sırayla sor. Her cevaptan sonra bilgiyi `contexto/ficha-del-negocio.md` dosyasına (ya da gerektiğinde `sobre-mi.md` / `voz.md` dosyasına) yaz ve devam et. Bir cevap sonraki soruyu zaten karşılıyorsa onu tekrar sorma.

1. Adı ve müşterilerin onu hangi adla tanıdığı (işletme adı). → `sobre-mi.md`, kart.
2. Şehir, bölge ve nasıl çalıştığı (yüz yüze, müşterinin evinde, online). → kart.
3. Ne sattığı ya da ne sunduğu, tek cümlede. → kart ve `negocio.md`.
4. Fiyatıyla birlikte 3 ila 6 ana hizmeti ya da ürünü. Fiyat vermek istemezse “yaklaşık” ya da [sor] yaz. → karttaki tablo.
5. Çalışma saatleri. → kart.
6. İşletme WhatsApp'ı ve iletişim e-postası. → kart. (Kendi bilgisidir, bir müşterinin değil: karta girebilir. Klasörün gizli olduğunu açıkça belirt.)
7. Ödeme yöntemleri, kapora, bir teklifin geçerlilik süresi, iptaller. → kart.
8. Ona hep sorulan 5 soru ve cevapları. → kart. (Meslek Skill'indekiler öneri olarak işe yarar: “size … diye soruyorlar mı?”)
9. Asla söz vermediği şeyler ve her zaman bir insana bıraktığı konular. → kart. (Meslek Skill'inin “yapılmaz” dediklerini de ekle.)
10. Hitap şekli (“siz” ya da “sen”), ton ve kendi yazdığı, buraya yapıştırılmış gerçek bir mesaj. → `voz.md`.
11. Günlük işte onu en çok zorlayan şey. → `sobre-mi.md`.
12. Önümüzdeki 3 ay için 3 önceliği ve her hafta baktığı sayı. → `prioridades.md`.
13. Mesajlarını nasıl kapattığı, nasıl imzaladığı. → `sobre-mi.md`.
14. Zaten kullandığı araçlar (Gmail, Google Takvim, WhatsApp Business, Excel, bir randevu uygulaması). → `sobre-mi.md`. Sonra hangi bağlayıcıları önereceğini bu belirler.
15. Meslek Skill'indeki özel sorular (varsa).

Sorarken kurallar:
- **Bir bilgi, bir yer:** fiyatlar ve saatler yalnızca kartta.
- Tereddüt ederse kendi alanından bir örnek öner ve “onaylanacak” diye işaretle.
- “Sonra” derse [köşeli parantez]i bırak ve devam et. Sonunda hâlâ bekleyenleri listele.
- `contexto/` içinde müşteri bilgisi olmaz.

## Adım 3 · Canlı dosyalar

Kart tamamlanınca:

1. `AGENTS.md` içindeki [köşeli parantez]leri değiştir (ad, meslek, şehir, meslek Skill'i).
2. Yoksa `clientes-privado/` klasörünü oluştur (zaten `.gitignore` içinde) ve sabah bildiriminin, para ve destek Skill'lerinin okuduğu şablonları tam bu adlarla içine kopyala:
   - `plantillas/seguimiento-clientes.csv` → `clientes-privado/seguimiento.csv`
   - `plantillas/cobros-y-vencimientos.csv` → `clientes-privado/cobros.csv`
   - `plantillas/tareas.md` → `clientes-privado/tareas.md`
   - `plantillas/caja.csv` → `clientes-privado/caja.csv`
   - `plantillas/reclamos.csv` → `clientes-privado/reclamos.csv`
   - `plantillas/pendientes.md` → `clientes-privado/pendientes.md`
   İlk üçünün ne işe yaradığını iki satırda açıkla (diğerleri gerektiğinde kendiliğinden kullanılır) ve onları Excel ya da Not Defteri ile açabileceğini söyle.
3. Şu anda aklında 2 ya da 3 müşteri varsa, ilk sabah daha şimdiden bir şey söylesin diye onları sen `seguimiento.csv` dosyasına ekle.

## Adım 4 · Çalışır halde kalanlar

Bunu göster ve kabul ettiği her şeyi, birer birer yap:

1. **Sabah bildirimi.** Hemen dene: `manana` Skill'ini çalıştır ve sonucu ona göster. Sonra sor: “Her sabah size kendiliğinden ulaşmasını ister misiniz?” Evet derse `tareas-programadas/aviso-de-la-manana.md` dosyasını izle: önce Claude uygulaması seçeneği (zamanlanmış görev), Telegram ise yalnızca bildirimi telefonunda isterse (`telegram/LEEME.md`, 2. bölüm).
2. **Cevap veren WhatsApp.** `whatsapp` Skill'ini 1. seviyede çalıştır: `whatsapp/mis-respuestas.md` dosyasını, kartından hazırlanmış karşılama mesajı, uzakta mesajı ve hızlı cevaplarla, WhatsApp Business'a yapıştırmaya hazır bırakır. Nerede olduğunu ve nasıl yapıştıracağını söyle (`whatsapp/LEEME.md` içinde yazıyor).
3. **Satış sayfası.** Şimdi kurma: ne zaman isterse “sayfamı kur” demesinin bir öğleden sonrada bunu yaptığını söyle (`landing/LEEME.md`).
4. **Bağlayıcılar.** Adım 2.14'e göre başlamak için yalnızca bir tane öner (neredeyse her zaman Gmail ya da Google Takvim) ve nasıl bağlanacağını anlat (`referencias/conectores.md`). Sen bağlama: o uygulamadan kendisi yapar.

## Adım 5 · Kapanış

1. Neyin kurulduğunu ve neyin hâlâ [köşeli parantez] ile beklediğini 8 satırda göster.
2. `decisiones/registro.md` dosyasına bir satır eklemeyi öner: “[tarih] · Asistan kuruldu · meslek X, öncelikler Y”.
3. Nasıl deneyeceğini söyle: “Kapatıp yeniden açın. Şunu yazın: Nasıl gidiyoruz? Sonra şunu deneyin: [hizmet 1] için yeni bir müşteriye teklif hazırla.”
   Altında `python herramientas/opciones.py` çalıştır ve üstünde şu satırla kartları göster: “Her şey kullanıma hazır. İstediğiniz zaman için elinizin altında bunlar var. /ver-opciones yazarak her zaman görebilirsiniz.” Hangisini istediğini sorma: kurulum burada biter.
4. Claude Code'daysa hatırlat: ilk haftalarda Manual ya da Plan modunu kullansın ve GitHub'a yüklemeden önce `python herramientas/revisar_repo.py`.

## Bu Skill'in yapmadıkları

- Hesap bağlamaz ya da şifre istemez. Asla.
- Mesaj ya da e-posta göndermez.
- Fiyat ya da kural uydurmaz: bilmediği şey [köşeli parantez] içinde kalır.
- Gerekenden uzun sürmez: kişi yorulursa her şey kayıtlıdır ve “empezar ile devam edelim” dendiğinde kaldığı yerden sürer.
