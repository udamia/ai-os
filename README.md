# Yapay Zekâlı İkinci Beyniniz

Claude Code (ya da Codex) **ilk günden itibaren işletme asistanınız** olarak çalışsın diye her şeyi hazır bir klasör: kim olduğunuzu, ne sattığınızı, ne kadar aldığınızı ve nasıl konuştuğunuzu bilir; mesleğinizi bilir; her sabah ne yapmanız gerektiğini söyler; WhatsApp'ınızın sizin fiyatlarınızla cevap vermesini sağlar ve satış sayfanızı bir öğleden sonrada kurar.

Kod bilmenize gerek yok. İlk seferde 4 adım ve yaklaşık 40 dakika.

---

## Adım 0 · Neye ihtiyacınız var (5 dakika)

- **Ücretli bir Claude hesabı** (Pro plan ya da üstü). Claude Code ücretsiz hesapla çalışmaz.
- **Bilgisayarınızda Claude uygulaması** (Windows veya Mac); içinde **Code** sekmesi vardır. Codex'i (ChatGPT) tercih ederseniz o da olur: aşağıdaki “Codex ile” bölümüne bakın.
- **Python:** şimdilik gerekmez. Bir Skill'in ihtiyacı olduğunda (sabah bildirimi, yüklemeden önceki kontrol) Claude size söyler ve python.org'dan 3 dakikada kurmanız için yol gösterir.
- **GitHub:** isteğe bağlı. Depo herkese açıktır ve hesapsız indirebilirsiniz; hesap yalnızca beyninizin yedeğini almak isterseniz işe yarar (bu sayfanın sonunda).

Her adımın süresi: Adım 1, 5 ila 10 dakika · Adım 2, 1 dakika · Adım 3, 15 ila 20 dakika · Adım 4, 5 dakika.


---

## 4 adımda kurulum

### 1 · Klasörü indirin ve açın (5 ila 10 dakika)

Claude Code **bir klasörün içinde** çalışır: önce klasörü seçersiniz, sohbet ondan sonra gelir. Bu yüzden bu adımın üç parçası var.

**1a · Claude Code'u Belgeler klasörünüzde açın.** Claude uygulamasında, **Code** sekmesinde **open folder** (klasör aç) ya da **choose project** (proje seç) düğmesine dokunun ve **Belgeler** (Documents) klasörünü seçin.

**1b · Şu mesajı yapıştırın:**

```
https://github.com/udamia/ai-os deposunun “tr” dalını (Türkçe sürüm) burada, Belgeler içinde mi-cerebro adlı yeni bir klasöre indir. git yüklü değilse “tr” dalının zip dosyasını (https://github.com/udamia/ai-os/archive/refs/heads/tr.zip) indir ve bu adla bir klasöre aç. Bitirdiğinde bana “tamam: şimdi Claude Code'u kapat ve mi-cerebro içinde yeniden aç” de ve başka hiçbir şey yapma.
```

**1c · Kapatın ve `mi-cerebro` içinde yeniden açın.** Önemli kısım burası: Skill'ler (`/empezar` ve diğer 52'si) yalnızca Claude Code o klasörün **içinde** açıkken vardır. Code sekmesine dönün, **open folder** düğmesine dokunun ve `Belgeler > mi-cerebro` klasörünü seçin. Şunu yazın:

```
/empezar
```

`/empezar` görünmüyorsa bir üst klasördesiniz: kapatın ve `mi-cerebro` içinde yeniden açın.

**git olmadan ve hiçbir şey yapıştırmadan:** tarayıcınızda depoya gidin, yeşil **Code > Download ZIP** düğmesine basın, dosyayı `Belgeler` içine açın ve klasörün adını `mi-cerebro` olarak değiştirin. Sonra 1c.

📹 **Video 1 · “Klasörü indirin ve açın” (60 sn).** Metin: *“Claude'u açıyorsunuz, Code sekmesi, Belgeler'i seçiyorsunuz. Mesajı yapıştırıyorsunuz. Claude klasörü indiriyor ve size “tamam” diyor. Şimdi önemli kısım: kapatıyorsunuz, yeniden açıyorsunuz ve mi-cerebro'yu seçiyorsunuz. /empezar yazıyorsunuz. Görünmüyorsa bir üst klasördesiniz: kapatıp mi-cerebro'ya yeniden girin.”*

### 2 · Mesleğinizi seçin (1 dakika)

Claude size numaralı bir liste gösterir (muhasebeci, avukat, doktor, mimar, esnaf, usta ve zanaatkâr, girişimci… toplam 18) ve sizinkine en yakın olanı sorar. Numarayı söylersiniz. Bununla meslek Skill'iniz devreye girer: her gün ne yaptığınız, tipik mesajlar, belgeler ve yasa gereği yapılmayan şeyler.

📹 **Video 2 · “Mesleğiniz” (30 sn).** Metin: *“Listeyi gösteriyor. “8 numara, esnaf” diyorsunuz. Claude esnaf Skill'ini okuyor ve o andan itibaren bir dükkânın asistanı gibi düşünüyor: fiyatlar, stok, kargo, kampanyalar.”*

### 3 · İşletmenizi bir kez anlatın (15 ila 20 dakika)

Yaklaşık 15 kısa soru, **her seferinde bir tane**: adınız, ne sattığınız, fiyatlarınız, çalışma saatleriniz, nasıl ödeme aldığınız, size hep sorulan sorular, nasıl yazdığınız. Her cevap anında `contexto/` içine kaydedilir. Yorulursanız durun ve daha sonra “empezar ile devam edelim” diyerek sürdürün.

📹 **Video 3 · “İşletmeniz” (60 sn).** Metin: *“Her seferinde bir soru. Sizinle çalışmaya yeni başlayan biriyle konuşur gibi cevap veriyorsunuz. Sonunda size kartın tamamını gösteriyor: fiyatlar, saatler, kurallar, sık sorulan sorular. Hepsi tek bir dosyada; sonra her şey için onu kullanıyor.”*

### 4 · Hazır: çalışıyor (5 dakika)

Bitince Claude size **sabah bildirimini** gösterir (tahsil etmeniz gerekenler, kime yazmanız gerektiği, vadesi gelenler; bunun için Python yoksa size yol göstererek kurar), **WhatsApp cevaplarını** fiyatlarınızla WhatsApp Business'a yapıştırmaya hazır bırakır ve **satış sayfanızı** ne zaman isterseniz nasıl isteyeceğinizi söyler. Kapatın, `mi-cerebro` içinde yeniden açın ve şunu yazın: **Nasıl gidiyoruz?**

📹 **Video 4 · “Çalışıyor” (60 sn).** Metin: *“Kapatıp açıyorsunuz. “Nasıl gidiyoruz?” diyorsunuz ve bugün ne yapmanız gerektiğini söylüyor. “Ayşe Hanım'a su deposu temizliği için teklif hazırla” diyorsunuz ve fiyatlarınızla hazırlıyor. “WhatsApp cevaplarımı hazırla” diyorsunuz ve hazır bırakıyor. Onayınız olmadan hiçbir şey gönderilmiyor: her zaman önce siz bakıyorsunuz.”*

**Codex ile (ChatGPT):** bilgisayarınızda ChatGPT uygulamasını açın, menüden **Codex**'i seçin ve `mi-cerebro` klasörünü açın. Skill'ler `.agents/skills/` içinde: “empezar skill'ini kullan” deyin (ya da terminalde `$empezar`).

---

## İçinde neler var

| Klasör ya da dosya | Ne işe yarar | Ne zaman dokunursunuz… |
|---|---|---|
| `AGENTS.md` | **Asistanınızın kılavuzu.** Kim olduğunuz, sizinle nasıl konuştuğu, asla yapmadıkları, her şeyin nerede olduğu. Codex ve Claude Code okur | `empezar` doldurur; sonra bir kural değiştiğinde |
| `CLAUDE.md` | Claude Code'a “AGENTS.md'yi oku” der, ayrıca Claude'a özel olanlar | Neredeyse hiç |
| `contexto/` | Bilgileriniz: **işletme kartı** (fiyatlar, saatler, kurallar, sık sorulan sorular), kim olduğunuz, sesiniz, öncelikleriniz | `empezar` doldurur; siz de bir fiyat değiştiğinde |
| `profesiones/` | **18 meslek Skill'inin** dizini | `empezar` sırasında birini seçersiniz |
| `.claude/skills/` | **52 Skill** (adım adım yöntemler): kurulum, sabah bildirimi, WhatsApp, satış sayfası, işletme için 30 ve mesleğe göre 18 | `/` ve adını yazın ya da kendi kelimelerinizle isteyin |
| `.agents/skills/` | Aynı Skill'ler, Codex için | Aynı şekilde: birlikte giderler |
| `.claude/agents/` | **7 alt ajan**: taslak denetçisi, araştırmacı, fatura düzenleyici, kural denetçisi, satış sayfası denetçisi, içerik denetçisi, ana dili Türkçe olan çevirmen | “revisor-de-landing ile şunu incele…” |
| `asistentes/` | **20 hazır asistan** (e-postalar, müşteriler, fiyat teklifleri, resmi işler, menü, seyahatler…): burada kullanmak ya da bir ChatGPT veya Claude Projesine ya da bir Gemini Gem'ine kopyalamak için | Birini seçip kullanın |
| `agentes/` | Profilleri ve talimatlarıyla **16 ajan**, zamanlamak için (cevapsız teklifler, yarının randevuları, yorumlar, vadeler, her sabahki bildirim…) | Birini seçip zamanlayın |
| `tareas-programadas/` | Claude, ChatGPT veya Gemini için zamanlanmış şablonlar ve sabah bildirimi | Bir şeyin kendi kendine çalışmasını istediğinizde |
| `plantillas/` | **İşletmenin kendi kendine yürümesi için tablolar:** fiyat teklifi, müşteri takibi, tahsilatlar ve vadeler, görevler, kasa, şikâyetler, bekleyen işler, muhasebeciye faturalar, yorumlar, haftalık içerik, toplantı notları, haftalık plan | `clientes-privado/` ya da `trabajos/` içine kopyalanırlar |
| `whatsapp/` | Fiyatlarınızla ve konuşma tarzınızla **cevap veren WhatsApp**, 3 seviyede: hazır cevaplar (bugün), Make/Zapier/n8n ve resmi API ile otomasyon (bir öğleden sonra) ve Claude ile yazan bot | `whatsapp/LEEME.md` |
| `landing/` | **Bir öğleden sonrada satış sayfanız:** şablon, nasıl doldurulacağı, nasıl inceleneceği ve ücretsiz nasıl yayımlanacağı | `landing/LEEME.md` |
| `telegram/` | Telefonunuzdan beyninizle konuşun ve bildirim alın | Bildirimi telefonunuzda istediğinizde |
| `apis/` | Bir API anahtarını deneyin (yalnızca kendi programlarınızdan biri isterse) | Neredeyse hiç |
| `herramientas/` | `revisar_repo.py` (yüklemeden önce kontrol: anahtar yok, yanlış yerde kişisel veri yok), `aviso_manana.py`, `revisar_landing.py`, `sincronizar_skills.py` ve PDF hazırlama ile dosya teslim etme rehberleri | Asistanınız çalıştırır |
| `referencias/` | Başvuru listeleriniz ve belgeleriniz, ayrıca `conectores.md`: neyi bağlamalı (Gmail, Takvim, Drive, Notion) ve her şeyi telefonunuzdan nasıl kullanırsınız | Bir şey eklediğinizde |
| `decisiones/registro.md` | Neye ve neden karar verildi. Yalnızca sonuna eklenir | Her önemli kararda |
| `memoria/lecciones.md` | Düzeltmelerinizden çıkan kurallar | Asistanınız onayınızla doldurur |
| `trabajos/` · `archivo/` | Asistanınızın ürettikleri · Eski şeyler (hiçbir şey silinmez: taşınır) | Siz okursunuz |
| `clientes-privado/` | **Müşteri bilgileriniz** (takip, tahsilatlar, kasa, şikâyetler, bekleyen işler, görevler). `empezar` oluşturur. **GitHub'a yüklenmez** | Asistanınız, onayınızla |
| `.gitignore` · `.claude/settings.json` | Asla yüklenmeyenler · Claude Code'un okuyamadığı ya da gösteremediği şeyler (anahtarlarınız) | Asla silmeyin |

---

## Ne işe yaradıklarına göre Skill'ler

**Başlamak ve sürdürmek:** `empezar` · `manana` (her sabahki bildirim) · `aprender` (dersler; `lecciones-del-dia` onun kısayolu) · `ordenar` (kaydet ve yedekle) · `entrevistame` · `mejorar-una-tarea` (haftanın görevi) · `revisar-mi-cerebro` · `memoria-y-skills` · `resumen-semanal` · `cierre-del-mes`.

**Müşteriler ve para:** `whatsapp` · `casilla-de-soporte` · `reclamos-y-devoluciones` · `comentarios-y-dms` · `profit-y-caja` · `presupuesto-rapido` · `responder-con-mi-voz` · `resumen-de-reunion`.

**Satış:** `brief-angulo-oferta` · `landing-de-venta` · `evaluar-landing` · `guiones-y-copys` · `quiz-funnel` · `video-de-venta-y-testimonios` · `lanzar-producto`.

**İçerik ve sosyal medya:** `contenido-organico` · `viralidad` · `formatos-de-video` · `transcribir-video`.

**Dijital ürünler:** `ebook-de-cero` · `investigacion-y-contenido` · `tapas-y-mockups` · `traducir-libro`.

**Mesleğe göre:** `profesion-contador`, `-abogado`, `-medico`, `-psicologo`, `-odontologo`, `-nutricionista`, `-arquitecto`, `-comerciante`, `-inmobiliaria`, `-gastronomia`, `-docente`, `-disenador`, `-consultor`, `-marketing`, `-recursos-humanos`, `-oficios`, `-emprendedor`, `-veterinario`.

Claude Code'da: `/` ve adı. Codex'te: “X skill'ini kullan” ya da `$X`. Ya da kendi kelimelerinizle isteyin: uygunsa Skill'i kendisi kullanır.

---

## Pazarlığı olmayan kurallar (AGENTS.md içinde zaten var)

1. Gönderdiği, sildiği, yayımladığı ya da ödediği her şeyi siz onaylarsınız. Bir onay yalnızca o iş ve o sefer için geçerlidir.
2. Müşterilere giden e-postalar ve mesajlar taslak olarak kalır.
3. Bu klasörde **asla** anahtar, şifre ya da token olmaz. Bunlar yüklenmeyen bir `.env` dosyasına gider (`.env.ejemplo` dosyasına bakın).
4. Gerçek müşteri bilgileri `clientes-privado/` içine gider; o da yüklenmez.
5. Fiyatlar işletme kartından gelir. Orada olmayan: [sor]. Asla uydurulmaz.
6. Eski şeyler silinmez: `archivo/` içine taşınır.
7. Tıbbi, hukuki, muhasebe ya da mali tavsiye: taslak ve malzeme; karar ve imza sizindir.

---

## Telefonunuzdan

Üç yol (ayrıntılar `referencias/conectores.md` içinde):

- **Claude uygulaması** (iOS ve Android), **Code** sekmesi: oturumlarınızı görür ve yönetirsiniz. **Remote Control** ile (bilgisayarınızda `/remote-control`) bilgisayarınızda dosyalarınızla çalışan oturumu telefonunuzdan yönetirsiniz.
- **Telegram:** bilgisayar açıkken size beyninizle cevap veren bir bot (`telegram/LEEME.md`) ve onunla konuşmasanız bile size ulaşan sabah bildirimi.
- **WhatsApp:** beyninizle konuşmaz; müşterilerinize cevap veren sizin WhatsApp'ınızdır (`whatsapp/`).

---

## GitHub'da yedek (isteğe bağlı)

Beyninizin yedeğini istiyorsanız: bir GitHub hesabı açın, **GitHub Desktop**'ı kurun ve içinde `mi-cerebro` klasörüyle **File > Add local repository** seçeneğini kullanın; ardından **Private** işaretli olarak **Publish repository**. O andan itibaren her kaydetmek istediğinizde `ordenar` Skill'i bunu yapar (ve önce kontrolü çalıştırır):

```
python herramientas/revisar_repo.py
```

(Mac'te `python3`.) **HER ŞEY YOLUNDA** demelidir. Bir şey için uyarırsa, neredeyse her zaman yanlış yere yapıştırılmış bir anahtar, `clientes-privado/` dışında kalmış müşteri bilgisi ya da doldurulmamış bir [köşeli parantez] vardır.

---

## Daha ileri gitmek istediğinizde

İkinci Beyniniz 4 adımla zaten çalışıyor. İstediğiniz zaman için elinizin altında daha fazlası da var. Şunu yazın:

```
/ver-opciones
```

Her olanağı; size ne kazandırdığı, bir örnek ve ne yazacağınızla birlikte görürsünüz. Klasörünüzdeki **`opciones.html`** dosyasında da var: çift tıkla açılır.

| Şuna sahip olmak için… | Yazın |
|---|---|
| Yayında olan satış sayfanız | `/configurar-pagina` |
| Sizin fiyatlarınızla cevap veren WhatsApp'ınız | `/configurar-whatsapp` |
| Telefondan ulaştığınız, Telegram'daki asistanınız | `/configurar-telegram` |
| Instagram'ınız: gönderiyi görürsünüz, evet dersiniz, yayınlanır | `/configurar-instagram` |
| Ödeme, telefon görüşmesi ve son tarih hatırlatmaları | `/configurar-recordatorios` |
| Sabah bildiriminde e-postanız ve takviminiz | `/configurar-correo` |
| İşi hazır bırakan ajanlar | `/configurar-agentes` |
| Her konu için bir asistan | `/configurar-asistentes` |
| Telefondaki Claude uygulaması, bağlı halde | `/configurar-celular` |
| Klasörünüzün özel bir kopyası | `/configurar-copia` |
| Satıştaki kitabınız ya da rehberiniz | `/configurar-producto` |
| WhatsApp ve Instagram için Meta uygulamanız | `/configurar-meta` |
| VS Code'da aynı anda birkaç iş | `/configurar-experto` |

Asistanınız sizinle birlikte, adım adım ilerler. Codex'te `$` ile: `$configurar-telegram`.

**Klasörünüzün son sürümünü getirmek için** ona şunu söyleyin: “beynimi güncelle”. Bilgileriniz olduğu gibi kalır. Asistanınız bunu bilmiyorsa ona şunu yapıştırın:

```
https://raw.githubusercontent.com/udamia/ai-os/tr/herramientas/actualizar.py dosyasını beynimin herramientas klasörüne indir, python herramientas/actualizar.py çalıştır, ne getirdiğini bana anlat ve onayımla --hacer ekleyerek yeniden çalıştır.
```

---

## Bir şey çalışmazsa

| Şu olursa… | Şunu deneyin |
|---|---|
| `/empezar` görünmüyor | Bir üst klasördesiniz. Claude Code'u kapatın ve `mi-cerebro` klasörünün **içinde** açın (Adım 1c). Yine görünmüyorsa “empezar skill'ini kullan” yazın |
| Claude kurallarımı okumuyor | Aynı şey: Belgeler'de değil, `mi-cerebro` içinde açın |
| `/` Skill'lerimi göstermiyor | Her biri `name` alanı klasörle aynı olacak şekilde `.claude/skills/<ad>/SKILL.md` içinde olmalı. `python herramientas/revisar_repo.py` size söyler |
| Codex Skill'leri görmüyor | `python herramientas/sincronizar_skills.py` onları `.agents/skills/` içine kopyalar |
| `python` bulunamadı diyor | Claude'a sorun: “Python'u benim için kur ve ne olduğunu anlat”. Ya da python.org'dan (Windows'ta “Add python.exe to PATH” kutusunu işaretleyin; Mac'te `python3` yazın) |
| Sabah bildirimi “Eksik: cobros.csv” diyor | Şablonları gösterdiği adlarla `clientes-privado/` içine kopyalayın (`empezar` bunu yapar, Adım 3) |
| GitHub Desktop bir `.env` ya da `clientes-privado/` yüklemek istiyor | Yüklemeyin. `.gitignore` dosyasının hâlâ klasörde olduğunu kontrol edin |
| Asistanımın ne yaptığını bilmiyorum | “Bu hafta ne yaptığını kısa bir tabloyla anlat” |

Uygulamalar sık değişir: bir düğmenin adı farklıysa en yakın olanı arayın. Bu klasörün önemli kısmı (kılavuz, bağlamınız, yöntemleriniz) yine çalışır.

---

© UDAMIA · Kullanım lisansı `LICENCIA.md` içinde.
