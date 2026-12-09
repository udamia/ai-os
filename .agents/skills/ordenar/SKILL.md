---
name: ordenar
description: Bir oturumun kapanışı. Bu sohbetten yalnızca yeni olanı (dersler, kararlar, bağlam, uzun bir işin durumu) yerine kaydeder, kopya oluşturmak yerine güncellemek için önce arar, depo kontrolünü çalıştırır ve tek bir commit ile GitHub'a yedekler. Biri “toparla”, “bugünün işini kaydet”, “oturumu kapat”, “hiçbir şey kaybolmasın”, “yedek al” dediğinde ve uzun bir işi kapatırken kullan. Yeni bir şey yoksa bunu söyler ve hiçbir şeye dokunmaz.
---

# Toparlamak: yeni olan sohbette kalmaz

Kapanışta, karar verilen, öğrenilen ya da ilerletilen şey kendi dosyasına gider ve yedeklenir. Beynin üç mekanizmasının ilkidir (toparlamak, öğrenmek, budamak).

## O1 · Yeni olan neydi

Sohbeti gözden geçir ve yalnızca yeni bir bilgi bırakanları listele:

| Ne olduğu | Nereye gider |
|---|---|
| İşletme sahibinden bir düzeltme, kural ya da tercih | `memoria/lecciones.md` (`aprender` Skill'iyle) ya da kalıcıysa `AGENTS.md` içinde bir satır (onayıyla) |
| İşletmeyle ilgili bir bilgi (fiyat, saat, kural, yeni araç) | `contexto/ficha-del-negocio.md` ya da ilgili `contexto/` sayfası |
| Bir karar | `decisiones/registro.md`, sonunda bir satır: tarih · ne · neden |
| Yarısı yapılmış uzun bir iş | kendi `trabajos/<trabajo>/estado.md` dosyası (aşama tablosu, güncel kararlar, kayıt) |
| Sonra devam edecek açık bir şey | `clientes-privado/tareas.md` |
| Birkaç deneme gerektiren bir hata | ders (`aprender`) |

**Gitmeyenler:** dosyalarda zaten olanlar ya da yalnızca bu sohbet için önemli olanlar.

**Liste boş çıkarsa ve `git status` değişiklik göstermiyorsa:** “kaydedilecek yeni bir şey yok” de ve bitir. Boş commit yok.

## O2 · Yazmadan önce ara

Her madde için hedef dosyada konudan iki üç kelimeyle ara (grep). Dördünden biri:

- **EKLE:** yok. Eklenir.
- **GÜNCELLE:** zaten var. Gerekçe kaybolmadan o yer düzenlenir (“15.03 tarihinde güncellendi: …”). Aynı konudaki her düzeltme için asla yeni bir kayıt açılmaz.
- **YERİNE GEÇ:** yeni olan eskiyi geçersiz kılar. Eskisi “<tarih> tarihinde YERİNE GEÇİLDİ: artık …” diye işaretlenir. **Hiçbir şey silinmez.**
- **HİÇBİR ŞEY:** zaten aynı şekilde söylenmiş.

Bu oturumun malzemesinden fazlasını taşıyan, birleştiren ya da arşivleyen her şey önerilir ve onay bekler.

## O3 · Yaz

- Kesin tarihler (15.03.2026), asla “bugün” ya da “dün” değil.
- Önemliyse kimin söylediği (işletme sahibi, muhasebeci, adı olmadan bir müşteri).
- `clientes-privado/` dışında müşteri bilgisi yok. Asla şifre yok.
- Bir dosyayı düzenlemeden önce yeniden oku: başka bir oturum ona dokunmuş olabilir.

## O4 · Kontrol et ve yedekle

1. `python herramientas/revisar_repo.py` (Mac'te `python3`). **Yanlış yerde bir şifre ya da kişisel veri işaretlerse commit yok:** önce düzelt.
2. Bir Skill'i değiştirdiysen: Codex kopyası tutsun diye `python herramientas/sincronizar_skills.py`.
3. Dokunulanlar için **yola göre** `git add` (asla `git add -A`: böylece girmemesi gereken hiçbir dosya araya karışmaz).
4. “Ordenar <tarih> <saat>: <kaydedilenler>” mesajıyla **tek bir commit**.
5. `git push`. Dalların ayrıştığını söylerse (“diverged”, “non-fast-forward”): dur ve uyar. Asla otomatik birleştirme ya da zorla push. İnternet yoksa: yerel commit zaten kayıttır; “yerelde kaydedildi, yüklenmesi gerekiyor” de.

İşletme sahibi GitHub kullanmıyorsa O4 1. adımda biter: dosyalar zaten klasöründe (ve kurduğu yedek neyse orada).

## O5 · Cevap

```
🗂️ Toparlandı <tarih> <saat>
Dersler: <n> yeni · <n> güncellendi
Kararlar: <n> (ya da “yok”)
Bağlam: <hangi dosya değişti ya da “değişiklik yok”>
İşler: <dokunulan estado.md ya da “yok”>
Yedek: 🟢 GitHub'a yüklendi · 🟡 yalnızca yerelde: <neden> · ⚪ GitHub yok
Budama için: <birleştirmek ya da arşivlemek için gördükleri ya da “hiçbir şey”>
```

## Kurallar

- Commit istek üzerine yapılır: “toparla” bir istek sayılır. Bunun dışında kimse kendi başına commit yapmaz.
- Asla `git add -A`, asla otomatik birleştirme, asla zorla push.
- Hiçbir şey silinmez: eski olan işaretlenir ya da `archivo/` içine taşınır.
- `ordenar` budamaz: birleştirilecek ya da arşivlenecek bir şey görürse budama için not eder (`memoria-y-skills`).
- Birlikte gidiyorlarsa önce `aprender`, sonra `ordenar`.
