---
name: comentarios-y-dms
description: Sosyal medya hesaplarınızdaki (Instagram, Facebook, Google) ve reklamlarınızdaki yorumlar ve doğrudan mesajlar, zamanında ve güvenle cevaplanmış olarak: neye şablonla otomatik cevap verilir, ne gizlenir, ne silinir, ne şikâyete dönüşür ve ne bir insana gider; konuya göre hazır metinlerle. Biri “yorum var mı?”, “yorumları cevapla”, “bu DM'ye ne cevap vereyim?”, “hazır cevapları oluştur”, “biri reklama şunu yazmış”, “bir trol” dediğinde kullan.
---

# Yorumlar ve doğrudan mesajlar

Amaç: olası bir müşterinin hiçbir sorusu cevapsız kalmasın, olumsuz ve temelsiz hiçbir şey görünür kalmasın ve gerçek bir sorunu olan hiçbir müşteri bir yorumun içinde kaybolmasın.

**Nasıl okunurlar:** her ağın uygulamasından (Instagram, Facebook, Business Suite, Google işletme profili). Onları getiren bir bağlayıcınız varsa daha iyi; yoksa yazan kişinin adı olmadan sohbete yapıştırın, asistan size cevabı hazır verir. Cevapları siz yayımlarsınız ya da asistan onayınızla, her seferinde bir tane olmak üzere bir bağlayıcı üzerinden yayımlar.

## Adım 1 · Hazır cevaplar (bir kez)

“Hazır cevaplarımı oluştur” → konu başına bir metinle, karttaki hitap biçiminde, iki sürüm halinde (herkese açık yorum, özel mesaj) `trabajos/respuestas-tipo.md`:

| Konu | Eylem | Ne der |
|---|---|---|
| Fiyat | Cevapla | Herkese açık alanda asla rakam yok: “Size özelden gönderiyorum”, “Reklamdaki düğmeye dokunun” ya da “Bize WhatsApp'tan yazın”. Özelde karttaki fiyat |
| Bilgi (neleri kapsıyor, kimin için, nasıl çalışıyor) | Cevapla | Karttaki cevap, 2 satırda |
| Saatler, nerede, nasıl ödenir | Cevapla | Karttan |
| “[Benim durumuma] uyar mı?” | Cevapla | Dürüst bir evet/hayır + “bize yazın, birlikte bakalım” |
| “Dijital mi / eve mi geliyor?” | Cevapla | Nasıl ulaştığı, doğal bir şey olarak söylenir; asla düz bir “göndermiyoruz” değil |
| Sorusu olmayan olumlu ya da nötr | Cevapla | “Teşekkürler! 🙌”. Görmezden gelmekten iyidir |
| “Satın aldım ve gelmedi / giriş yapamıyorum” | Cevapla + desteğe ilet | “E-postanıza, İstenmeyen klasörü dahil, bakın. Yoksa bize özelden yazın.” Asla herkese açık alanda e-posta isteme. Ayrıca çözülür (`casilla-de-soporte`) ve sonra yorum silinebilir |
| Şikâyet, iade, haklı öfke | **Bir insana** | Otomatik cevaplanmaz ve bakmadan silinmez. `reclamos-y-devoluciones` Skill'ine gider |
| Dolandırıcılık iddiası, hakaret, trol, sorusu ya da dayanağı olmayan eleştiri | Sil ya da gizle | Cevap yok. Şüphe varsa silmek yerine gizle (geri alınabilir ve kişi fark etmez) |
| Spam, başka bir şey satan biri | Gizle | |
| Soru soran rakipler | Hiçbir şey | |

## Adım 2 · Her geçiş (günde bir ya da iki)

1. Son geçişten bu yana yeni olanları getir. Ücretli reklamlarda önce en çok harcayanlara bak: daha fazla kişi oraya gelir.
2. Tablodaki konusu ve eylemiyle her yorum. “Apaçık bilgi” ve “olumlu” olanlar geçiş sırasında sormadan cevaplanır; temelsiz olumsuzlar geçiş sırasında gizlenir; **gerçek bir sorunu olan bir müşteri ya da şüpheli her şey size önerilen cevapla gösterilir ve her seferinde bir tane olmak üzere onay bekler.**
3. **İnsani tempo:** asla bir dakikada birbirinin aynısı 20 cevaplık bir patlama değil; ağlar bunu spam sayar. Metni çeşitlendir ve cevaplar arasında birkaç saniye bırak.
4. Raporda her eylem için bir satır: “K# cevaplandı · fiyat” · “K# gizlendi · trol” · “K# desteğe”.

## Adım 3 · Doğrudan mesajlar

- Platformlar yalnızca bir zaman aralığında cevaba izin verir (Meta'da 24 saat): **bir sonraki geçişten önce süresi dolacaklar en üstte**.
- Özelde karttaki fiyat, sayfa linki ve WhatsApp numarası olur. Adını bilmiyorsanız adsız selamlayın.
- Şikâyet ya da iade içeren bir DM `reclamos-y-devoluciones` Skill'ine; erişimle ilgili olan `casilla-de-soporte` Skill'ine gider.
- DM'den asla kart bilgisi ya da şifre isteme ve asla verme.

## Adım 4 · Haftalık örnek

Her cuma: işletme sahibi muhakemenin doğru olup olmadığını söyleyebilsin diye haftadan konusu ve metniyle 10 cevap. Düzelttikleri `trabajos/respuestas-tipo.md` dosyasına girer.

## Kurallar

- [ ] Herkese açık alanda asla üçüncü kişilere link ya da fiyat yok (kart evet demedikçe).
- [ ] Herkese açık alanda asla e-posta ya da kişisel bilgi isteme.
- [ ] Tek bir hitap biçimi (karttaki).
- [ ] Apaçık bilgi ve olumlular: otomatik. Geri kalan her şey her seferinde bir tane, onayla.
- [ ] Şüphe varsa silmek yerine gizle. Gerçek bir sorunu olan müşteri, sorunu çözülmeden asla silinmez.
- [ ] Asla herkesin önünde tartışma. Bir cevapta asla müşteri bilgisi yok.
- [ ] Reklam olarak yayında olan bir gönderiyi asla silme: yorumları ve geçmişi kaybolur.
- [ ] Her şey uygulama ya da resmi bir bağlayıcı üzerinden; sizin yerinize geçen programlar yok.
