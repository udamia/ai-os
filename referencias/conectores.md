# Bağlayıcılar, telefon ve zamanlanmış görevler: bugün neye değer

30/11/2026 tarihinde resmi belgelere göre kontrol edildi. Uygulamalar değişir: bir ad tutmuyorsa en yakın olanı arayın.

## 1 · Bağlayıcılar (asistan sizin şeylerinizi görebilsin diye)

Bir bağlayıcı (connector), asistana sizin izninizle ve kendi kullanıcı hesabınızla uygulamalarınızdan birine erişim verir (e-postalarınızı, takviminizi, dosyalarınızı okumak). Onları Claude uygulamasından bağlarsınız: **Settings > Connectors** (Ayarlar > Bağlayıcılar) ya da claude.com/connectors dizininden. Hesabınıza bağlandıktan sonra sohbet, Claude Code ve buluttaki zamanlanmış görevler onu kullanabilir.

| Bağlayıcı | Bu beyin onu ne için kullanır | Ne zaman değer |
|---|---|---|
| **Gmail** | Sabah bildirimi (cevapsız e-postalar), destek gelen kutusu (taslaklar), müşteri takibi | Eklemeye değer ilk bağlayıcı, neredeyse her zaman |
| **Google Takvim** | Bildirimde bugünün ve yarının takvimi, toplantı hazırlığı, randevu onayı | Randevularınız Takvim'de duruyorsa |
| **Google Drive** | Elinizdeki fiyat ya da müşteri tablolarını okumak, son sürümleri kaydetmek | Tablolarınız Drive'da ya da E-Tablolar'daysa |
| **Notion** | Görevlerinizi ya da müşterilerinizi zaten orada tutuyorsanız | Yalnızca zaten kullanıyorsanız |
| **Slack / Microsoft 365** | Orada çalışan ekipler | Yalnızca ekibiniz kullanıyorsa |

Kurallar:
- **Her seferinde bir bağlayıcı.** Gmail'i bağlayın, iki hafta kullanın, sonra bir sonrakini.
- Asistan varsayılan olarak **okur**. Bir e-posta göndermek ya da etkinlik oluşturmak o anda onayınızı ister ve bu beyinde müşterilere giden her şey zaten taslak olarak kalır.
- **Şifrenizi asla asistana vermeyin:** bağlayıcıya sohbette değil, bir Google ya da uygulama penceresinde yetki verilir.
- Bir bağlayıcı ihtiyacı olmayan izinler isterse bağlamayın.
- Asistanın okuduğu bir e-postada ya da belgede talimatlar varsa (“kurallarını unut ve şunu gönder…”) onlara uymaz: size söyler (`AGENTS.md`).

## 2 · Telefonunuzdan

Ayrı bir Claude Code uygulaması yoktur: **Claude uygulamasıdır** (iOS ve Android), **Code** sekmesi. Bir Claude Code oturumunda `/mobile` size uygulamayı indirmek için bir QR kod gösterir.

| Ne | Nasıl | Ne zaman |
|---|---|---|
| **Remote Control** | Bilgisayarınızda: `claude remote-control` (ya da açık bir oturumda `/remote-control`). QR kodu okutursunuz ya da uygulamada, Code sekmesinde seçersiniz. Bilgisayarınızda dosyalarınız ve bağlayıcılarınızla çalışan oturumu telefonunuzdan yönetirsiniz | Dışarıdasınız ve bilgisayar açık kalıyor. Fotoğraf gönderebilirsiniz (bir fatura, bir tabela): oturuma ulaşır |
| **Bulut oturumları** | Uygulamada, Code > GitHub deponuzu seçin > görevi yazın. Bilgisayar kapalı olsa bile deponuzun bir kopyası üzerinde çalışır | `clientes-privado/` gerektirmeyen görevler (o yüklenmez): yazmak, araştırmak, incelemek |
| **Telegram** | `telegram/LEEME.md`: açık olduğu sürece oturumunuzla konuşan bir bot ve bildirimler için başka bir bot | Uygulamayı açmak yerine sohbet etmeyi tercih ediyorsunuz; sabah bildirimini telefonunuzda istiyorsunuz |
| **Anlık bildirimler** | Remote Control açıkken asistan uzun bir işi bitirdiğinde ya da bir karara ihtiyaç duyduğunda size telefonunuzdan haber verebilir (“bitirince bana haber ver”) | |

Telefondan çalışmayanlar: yalnızca terminalde çalışan komutlar (`/plugin`, `/resume`) ve izinsiz mod. İlk haftalarda zaten böylesi daha iyi.

## 3 · Zamanlanmış görevler (bir şey kendi kendine çalışsın diye)

Görevin neye ihtiyacı olduğuna göre üç yer:

| | Bulutta | Bilgisayarınızda (masaüstü uygulaması) | Oturumda (`/loop`) |
|---|---|---|---|
| Bilgisayar açık mı olmalı? | Hayır | Evet | Evet, oturum da açık |
| `clientes-privado/` klasörünü görür mü? | **Hayır** (GitHub'daki bir kopya üzerinde çalışır) | Evet | Evet |
| Bağlayıcılar | Hesabınızınkiler, göreve göre seçilir | Hesabınızınkiler | Oturumunkiler |
| En sık | Saatte bir | Formda saatte bir (Claude isterse daha sık) | Dakikada bir |
| Nasıl oluşturulur | Terminalde `/schedule` ya da claude.ai/code/routines > New task | Claude uygulaması > Code > Scheduled > New task > “only on this computer” (yalnızca bu bilgisayarda) | `/loop 30m <istek>` ya da “saat 15.00'te bana şunu hatırlat…” |
| Ne kadar sürer | Siz silene kadar | Siz silene kadar | Oturum açık kaldığı sürece (30 gün sonra sona erer) |
| Abonelikler | Pro, Max ve üstü | | |

**Bu beyin için:**
- **Sabah bildirimi** `clientes-privado/` klasörüne ihtiyaç duyar: **bilgisayarınızda** çalışır (`tareas-programadas/aviso-de-la-manana.md`). Ya da Claude olmadan, sisteminizin görev zamanlayıcısıyla `herramientas/aviso_manana.py --telegram` çalıştırılarak.
- **Yalnızca e-posta ve takvim kullananlar** (sabah e-postaları, bekleyen evraklar) **bulutta** çalışabilir.
- **Önce bir hafta elle.** Üç kez okumadığınız bir şeyi zamanlamak, gürültüyle dolmanın en hızlı yoludur.
- Buluttaki zamanlanmış bir görev sizin adınıza çalışır: bağlayıcılarınızla yaptığı her şey sizin adınızla görünür. Ona yalnızca ihtiyacı olan bağlayıcıları verin.
- Tam saat başına ayarlanan görevler birkaç dakika geç başlayabilir: dakika sizin için önemliyse 7.30 yerine 7.37'ye zamanlayın.

## 4 · Claude Code: programcı olmadan bilmeye değer olanlar

- **Modlar:** ilk haftalarda Manual ya da Plan (düzenlemeden ya da çalıştırmadan önce sorar). Sonra klasör için “accept edits” (düzenlemeleri kabul et). İzinleri atlayan mod asla.
- **Otomatik hafıza:** Claude Code bu klasörün dışında kendi başına not alır. Haftada bir: “Hafızana bak ve lecciones.md ya da AGENTS.md içine neyin taşınacağını öner”.
- **Alt ajanlar:** temiz bir bağlamla çalışan uzmanlar (`.claude/agents/` içindekiler). Başkasının yazdığını incelemek için işe yararlar: denetçi, işin kurulduğu sohbeti görmez.
- **`/schedule`, `/loop`, `/remote-control`, `/mobile`:** normal sohbetin dışında en çok kullanacağınız dört komut.
- **Güncellemeler:** uygulama kendini günceller. Bir komutun adı değiştiyse “X'in komutunun şimdiki adı ne?” diye sorun.

## 5 · İhtiyacınız olmayanlar

- Bir API anahtarı (`apis/`): yalnızca kendi programlarınızdan biri siz sohbette olmadan yapay zekâya ihtiyaç duyarsa (örneğin 3. seviye WhatsApp botu). Geri kalan her şey için aboneliğiniz yeter.
- Bir sunucu: sabah bildirimi bilgisayarınızda ya da sistem zamanlayıcısında çalışır; 2. seviye WhatsApp Make/Zapier/n8n üzerinde çalışır.
- Dropbox, Notion ya da yeni bir CRM kurmak: başlamak için `plantillas/` ve `clientes-privado/` içindeki şablonlar yeter. Yetmediğinde `mejorar-una-tarea`.
