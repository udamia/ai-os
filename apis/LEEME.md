# API'ler: asistanınızın bir programdan Claude, ChatGPT ya da Gemini kullanması

Bu klasör, **kendi programlarınızdan biri** siz sohbette olmadan yapay zekâya ihtiyaç duyduğunda içindir (kitabın 17. bölümü). Sohbet etmek, Claude Code kullanmak ya da görev zamanlamak için **buna ihtiyacınız yok**: aboneliğiniz yeter.

## İçinde neler var

| Dosya | Ne yapar |
|---|---|
| `probar_api.py` | Anahtarınızı göstermeden `.env` içine kaydeder ve çok küçük bir istekle dener. Claude, OpenAI ve Gemini için çalışır |
| `resumir_y_avisar.py` | Baştan sona alıştırma: `trabajos/` içindeki bir dosyayı API üzerinden Claude ile özetler ve size Telegram'dan gönderir |

İkisi de yalnızca Python ile gelenleri kullanır: hiçbir şey kurmanız gerekmez. Mac'te `python` yerine `python3` yazın.

## Kısa adım adım

1. **Yalnızca bir şirket seçin,** zaten kullandığınızı.
2. **Anahtarı oluşturun**, ne işe yaradığını söyleyen bir adla ve bir son kullanma tarihiyle:
   - Claude: **platform.claude.com > API keys > Create key** ve anahtar için bir **Workspace** seçin: programınızınkini ya da **Default**. Workspace'i olmayan bir anahtar tek başına çalışmaz (öyle bir anahtarınız zaten varsa `.env` içinde `ANTHROPIC_WORKSPACE_ID` alanını doldurun).
   - OpenAI: **platform.openai.com > API keys > Create new secret key** (neyi kullandığını biliyorsanız **Restricted** izinler).
   - Gemini: **aistudio.google.com > API keys > Create API key**, ardından **Add restrictions > Restrict to Gemini API only**.
   **Yalnızca bir kez** gösterilir: o anda kopyalayın.
3. **Kullanmadan önce bir harcama limiti koyun:**
   - Claude: **Spend limits > Monthly spend limit > Set limit** (daha iyisi: kendi limiti olan ayrı bir **Workspace** ve anahtarın o workspace içinde oluşturulması).
   - OpenAI: **Limits > Spend > Edit spend limit** ve **Enforce a hard limit** seçeneğini açın. İlk satın almada **Use auto-reload** seçeneğini kapatın.
   - Gemini: **Spend > Monthly spend cap > Edit spend cap**.
   En düşük krediyi yükleyin ve başlangıçta otomatik yüklemeyi kapalı bırakın.
4. **Ana klasörden kaydedin:**
   ```
   python apis/probar_api.py --configurar claude
   ```
   (ya da `openai` veya `gemini`). Anahtarı göstermeden ister ve `.env` içine kaydeder.
5. **Deneyin:**
   ```
   python apis/probar_api.py --ver claude
   python apis/probar_api.py claude "API'nin ne olduğunu bana tek cümleyle anlat"
   ```
6. **Harcamayı** o şirketin konsolundaki **Usage** sayfasından **kontrol edin**.
7. **Baştan sona alıştırma** (bildirim botu da gerekir: `python telegram/avisar.py --configurar`):
   ```
   python apis/resumir_y_avisar.py --ver trabajos/lunes.md
   python apis/resumir_y_avisar.py trabajos/lunes.md
   ```
8. **Her push'tan önce:** `python herramientas/revisar_repo.py` HER ŞEY YOLUNDA demelidir.

## Bir anahtarın kuralları

- **Asla** bir sohbette (Claude Code'unkinde bile), GitHub'da, AGENTS.md, CLAUDE.md içinde ya da bir mesajda olmaz.
- **Yalnızca bu klasörün `.env` dosyasında** durur; o da yüklenmez. Bütün bilgisayar için bir değişken olarak değil: böylece Claude Code aboneliğinizi kullanmaya devam eder.
- **Her kullanım için bir anahtar,** harcama limiti ve son kullanma tarihiyle.
- **3 ayda bir yenileyin:** yenisini oluşturun, `.env` içinde değiştirin, deneyin ve ancak ondan sonra eskisini silin.

## Bir anahtar sızdıysa

1. Konsoldan hemen kapatın ya da silin (Claude: **Disable** ya da **Delete**; OpenAI: çöp kutusu simgesi; Google: Google Cloud konsolundan devre dışı bırakın).
2. Yenisini oluşturun ve `--configurar` ile kaydedin.
3. Son birkaç günün harcamasını kontrol edin.
4. Nereye gittiğini bulun. GitHub'daysa dosyayı silmek yetmez: geçmişte kalır. Önce anahtar.
5. Bunu `decisiones/registro.md` dosyasına yazın.

## Yeni bir API bağlamak

Asistanınızdan şöyle isteyin:

```
Beynimi [uygulamanın adı] API'sine bağlamak istiyorum, amacım [ne yapmasını istediğiniz]. Önce resmi belgeleri oku ve bana basit kelimelerle hangi izinlere ihtiyaç duyduğunu, ne kadara mal olduğunu, hangi limitleri olduğunu ve nasıl kapatılacağını anlat. Sonra planı öner ve onayımı bekle. Kurallar: program apis/ içine gider, anahtarı .env dosyasından senin bana söyleyeceğin adla okur (onu benden isteme ve .env dosyasını okuma), yetiyorsa yalnızca okuma izniyle, yapmadan ne yapacağını gösteren bir --ver seçeneğiyle çalışır ve onayım olmadan hiçbir şey gönderilmez, silinmez ya da ödenmez. Commit'ten önce herramientas/revisar_repo.py dosyasını çalıştır.
```

**Google (Gmail, Takvim, Drive):** neredeyse her zaman yapay zekânızın **bağlayıcısı** daha iyi seçimdir. Kendi programlarınızdan biri Google API'sine ihtiyaç duyuyorsa `credentials.json` ve `token.json` dosyaları anahtardır: `.gitignore` onları zaten GitHub'ın dışında tutar.
