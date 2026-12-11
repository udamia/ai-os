# Telegram: telefonunuzdan beyninizle konuşun

Bunu asistanınız yanınızdayken, adım adım yapmak için `/configurar-telegram` yazın.

İki yol var. Birincisiyle başlayın.

| | Ne için | Neye ihtiyaç duyar |
|---|---|---|
| **1 · Claude Code kanalı** | Bota yazarsınız, beyniniz dosyalarınız ve kurallarınızla cevap verir | Ücretli bir Claude aboneliği, kanalla açılmış Claude Code ve açık bir bilgisayar |
| **2 · Bildirim** (`avisar.py`) | Zamanlanmış bir görev bitince size mesaj gönderir: “Özet hazır” | Bilgisayarınızda Python ve yalnızca bildirimler için **başka bir bot**, token'ı `.env` dosyanızda |

---

## 1 · Claude Code kanalı (deneme aşamasında)

**Adım 1 · Botu oluşturun.** Telegram'da **@BotFather** hesabını arayın (mavi onay işaretli olan), `/newbot` yazın, bir ad ve sonu `bot` ile biten bir kullanıcı adı seçin. Size bir **token** verir: ona sahip olan herkes botunuzu yönetir. Hiçbir sohbete ve bu depoya yapıştırmayın.

**Adım 2 · Kanalı kurun.** Bun yüklü olmalı (Claude Code'a sorun: “Bilgisayarıma Bun kur ve ne olduğunu anlat”). Sonra Claude Code içinde:

```
/plugin install telegram@claude-plugins-official
```

“Run /reload-plugins to apply” derse `/reload-plugins` yazın.

**Adım 3 · Token'ı verin.**

```
/telegram:configure <token'ınız>
```

Token bu klasörün dışında, bilgisayarınızda saklanır.

**Adım 4 · Claude Code'u kanalla açın.** `/exit` ile çıkın ve terminalde, klasörünüzün içinde şunu yazın:

```
claude --channels plugin:telegram@claude-plugins-official
```

**Adım 5 · Telegram'ınızı eşleştirin.** Botunuza herhangi bir şey yazın. Bir kodla cevap verir. Claude Code'da:

```
/telegram:access pair <kod>
```

**Adım 6 · Kapıyı kapatın.** Yalnızca size cevap versin diye:

```
/telegram:access policy allowlist
```

**Aklınızda bulunsun:**

- Mesajlar yalnızca **o oturum açıkken** ve bilgisayar açıkken gelir.
- İzin listesindeki (allowlist) herkes izinleri onaylayabilir ya da reddedebilir: yalnızca siz (ya da çok güvendiğiniz biri).
- Bot cevap vermiyorsa `--channels` ile açmayı unutmuşsunuzdur.
- Token sızdıysa: @BotFather'da `/token` size yenisini verir ve eskisi çalışmaz olur.

---

## 2 · Telefonunuza bildirim (`avisar.py`)

Bilgisayarınızda çalışan bir görevin bittiğinde size haber vermesini sağlar.

1. @BotFather ile **yalnızca bildirimler için yeni bir bot oluşturun** (yukarıdaki 1. adımdaki gibi). Kanal için kullandığınız botu kullanırsanız Telegram ikisinin aynı anda okumasına izin vermez.
2. **Terminali kendiniz açın** (Claude Code'dan yapmasını istemeyin: böylece token hiçbir sohbetten geçmez), `cd` ile klasörünüze girin ve şunu yazın:

```
python telegram/avisar.py --configurar
```

   (Mac'te `python3`.) İstediğinde token'ı yapıştırın (yapıştırırken gizlenir), Telegram'dan yeni bota “merhaba” yazın ve Enter'a basın. Program token'ı ve sohbet numaranızı GitHub'a yüklenmeyen `.env` dosyasına kaydeder.
3. Hiçbir şey göndermeden deneyin: `python telegram/avisar.py --ver "Merhaba, ben beyniniz"`.
4. Gerçekten gönderin: `python telegram/avisar.py "Merhaba, ben beyniniz"`.

Python'u bulamadığını söylerse python.org'dan kurun (Windows'ta “Add python.exe to PATH” kutusunu işaretleyin).

**Sabah bildirimi** bunu zaten kullanıyor: bu bot kurulduktan sonra `python herramientas/aviso_manana.py --telegram` günün sayılarını (müşteri adları olmadan) gönderir.

Zamanlanmış bir görevde talimatın sonuna şunu ekleyin: “Bitirdiğinde `python telegram/avisar.py "<tek satırlık özet>"` komutunu çalıştır”.

**Telegram'dan asla geçmeyenler:** anahtarlar, şifreler, müşteri bilgileri. Bildirim içeriği değil, “tamam, trabajos/ içinde” der.
