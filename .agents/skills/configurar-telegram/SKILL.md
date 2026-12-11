---
name: configurar-telegram
description: Telefondan konuşmak ve bildirim almak için Telegram'ı bu İkinci Beyin'e bağlar. Kurulumu kişiyle birlikte, adım adım yapar. Yalnızca /configurar-telegram komutu yazıldığında kullanılır (Codex'te $configurar-telegram). Sohbette Telegram'dan söz etmek onu başlatmaz.
disable-model-invocation: true
---

# Asistanınız Telegram'da

Sonunda kişi nerede olursa olsun botuna yazar (“bana kimin borcu var?”, “Merve'ye bir teklif hazırla”) ve ona aynı beyin, kendi dosyaları ve kurallarıyla cevap verir.

**Nasıl çalıştığı, ona anlatman için:** bilgisayarda Telegram'a cevap veren bir pencere açık kalır. Bilgisayarınızı açık bırakın: asistanınız oradan çalışır. Claude Code'un “kanallar” adlı bir özelliğidir ve aboneliğine dahildir; Anthropic bunu önizleme olarak sunuyor ve geliştirmeyi sürdürüyor. Resmî rehber: https://code.claude.com/docs/en/channels

**Nasıl çalışırsın:** her mesajda bir adım. Bilgisayardakileri sen, telefondakileri o yapar. Bir şey kurmadan önce ne olduğunu tek satırda söyle ve onayını bekle. Her zaman `python telegram/conectar.py --revisar` ile başla (Mac'te `python3`): neyin hazır olduğunu ve sıradaki adımı söyler. Yapılmış adımlar varsa oradan devam et.

## Adım 1 · Bot (telefonda)

1. Telegram'ı açıp **@BotFather**'ı bulsun (mavi tikli olan).
2. Ona `/newbot` yazsın. Bir ad (“Merve'nin asistanı”) ve `bot` ile biten bir kullanıcı adı ister (`merve_asistan_bot`; alınmışsa başka bir ad).
3. BotFather bir **anahtar** ile cevap verir: rakamlar, iki nokta üst üste ve harfler. Yalnızca ona aittir. Orada bıraksın: Adım 3'te kullanacak.

## Adım 2 · Programlar (bunu sen yaparsın)

`--revisar` içinde neyin eksik olduğuna göre:

| | Windows (PowerShell) | Mac |
|---|---|---|
| Terminalde Claude Code | `irm https://claude.ai/install.ps1 \| iex` | `curl -fsSL https://claude.ai/install.sh \| bash` |
| Bun (Telegram ile Claude'u birleştirir) | `irm bun.sh/install.ps1 \| iex` | `curl -fsSL https://bun.com/install \| bash` |

Sonra Telegram'ın resmî eklentisi (birkaç dakika sürebilir):

```
claude plugin marketplace add anthropics/claude-plugins-official
claude plugin install telegram@claude-plugins-official
```

Yeni açılmış bir pencere `claude` komutunu bulamadığını söylerse tam yolu kullan: `~/.local/bin/claude`.

## Adım 3 · Anahtarı kaydetmek

`python telegram/conectar.py --abrir-llave` çalıştır. Bir pencere açılır: anahtarı oraya yapıştırıp Enter'a basar. Yapıştırırken görünmez. Program anahtarın geçerli olduğunu kontrol eder ve bilgisayarına kaydeder.

Sohbete yapıştırırsa yenisini istemesine eşlik et (BotFather'da `/revoke`): böylece geçerli olan yalnızca onda olur.

## Adım 4 · Eşleştirmek

1. `python telegram/conectar.py --abrir` çalıştır. Asistanının penceresi açılır. İlk seferde Claude hesabıyla giriş yapmasını ve klasöre güvendiğini onaylamasını isteyebilir: evet desin.
2. Telefondan botuna “merhaba” yazsın. Bot bir kodla cevap verir.
3. **O pencereye** `/telegram:access pair` ve kodu yazsın.
4. Ardından: `/telegram:access policy allowlist`. Bununla bot yalnızca ona cevap verir.

## Adım 5 · Bildirimler ve kısayol

1. `python telegram/conectar.py --vincular`: bildirimler (sabahki, biten görevlerinki) aynı bottan gelir.
2. `python telegram/avisar.py "Merhaba, ben beyninizim"`: ona ulaşmalı.
3. `python telegram/conectar.py --acceso`: Masaüstüne “Telegram'daki asistanım” kısayolunu koyar. Çift tıkla cevap vermeye başlar.
4. Bütün gün cevap versin diye: bilgisayar prize takılıyken uyku moduna geçmesin (Windows: **Ayarlar > Sistem > Güç**; Mac: **Sistem Ayarları > Pil** ya da **Enerji**).

## Adım 6 · İlk konuşma

Telefondan şu sırayla denesin: “Nasıl gidiyoruz?” · “Buradan senden ne isteyebilirim?” · gerçek bir teklif. Asistanın bir şey için izne ihtiyacı olduğunda, Telegram'a evet ya da hayır demek için düğmeler gelir.

Tek bir şey sor: “Telegram'da müşterilerinizin adını söylememi ister misiniz, yoksa yalnızca sayıları mı söyleyeyim?”. Cevabı `contexto/telegram.md` içine kaydet (`Müşteri adları: evet` ya da `hayır`). Evet derse onayıyla `AGENTS.md` kurallarının sonuna şu satırı ekle: “Telegram'da, botla özel sohbetimde müşterilerimin adını söyleyebilirsin; telefonları, belgeleri ve sağlık bilgilerini söyleme”.

Telefondan nasıl cevap verdiği: Skill `atender-telegram`.

`python telegram/conectar.py --revisar` ile bitir: hepsi ✅. `decisiones/registro.md` içine not et: “[tarih] · Telegram bağlandı”.

## Bir şey cevap vermezse

- Bot cevap vermiyor: pencere açık olmalı. Kısayola çift tıklayın.
- Botu başka bir programın okuduğunu söylüyor (409): başka bir pencere açık kalmış. Hepsini kapatıp birini açın.
- Anahtar değişti: yeniden `--abrir-llave`.
- Hepsi ✅ ama hâlâ sessiz: pencereyi kapatıp açın ve yazdığı ilk satıra bakın.
