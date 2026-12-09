# Zamanlanmış görevler: şablonlar

İyi bir görevin formülü: **ne zaman + ne istiyorsunuz + kimin için + hangi biçimde + sonucu size nereye bırakacak.**

## Her biri nerede zamanlanır

| Uygulama | Nasıl | Bilgisayar kapalıyken de çalışır mı? |
|---|---|---|
| Claude (uygulama, herhangi bir ücretli abonelik) | Bir sohbette: “Pazartesiden cumaya saat 7.30'da şunu yap: …” ve **Schedule** (zamanla). Ya da **Scheduled > New task > Set up manually** | Evet, bulutta çalışır (bilgisayarınızdaki bir klasörü seçmezseniz) |
| Claude Code, bulutta (zamanlanmış görevler, eski adıyla “routines”) | Terminalde `/schedule` ya da claude.ai/code/routines > New task. GitHub deponuzun bir kopyası üzerinde çalışır: `clientes-privado/` klasörünü görmez | Evet |
| Claude Code, bilgisayarınızda | Code sekmesi > **Scheduled > New task > Set up manually** > Advanced settings > **Only on this computer** (yalnızca bu bilgisayarda) | Hayır: uygulama açık ve bilgisayar uyanık olmalı |
| ChatGPT | Saati talimatın içine yazılmış yeni bir sohbet. **Scheduled** (zamanlanmış) altında görünürler | Evet |
| ChatGPT, bir e-posta geldiğinde (Plus'tan itibaren) | Gmail bağlıyken **Work**: tetikleyiciyi, koşulu ve isteği kontrol edin | Evet |
| Gemini | Gün ve saat içeren bir istek (zamanlanmış işlemler) ya da metin kutusunun altındaki **Task** | Evet, Task bilgisayarınızdaki Chrome'u kullanmıyorsa |

## Şablonlar

| Görev | Ne zaman | En iyi nerede çalışır |
|---|---|---|
| [Sabah bildirimi](aviso-de-la-manana.md) | Pazartesiden cumaya 7.30 | Claude Code, klasörünüzde masaüstü görevi (`clientes-privado/` klasörünü görür); `manana` Skill'i |
| [Günaydın](buenos-dias.md) | Pazartesiden cumaya 7.30 | Claude (sohbetten zamanlanmış görev, bulutta) ya da uygulamalarınız bağlı ChatGPT/Gemini |
| [Bekleyen evraklar](papeles-pendientes.md) | Her pazartesi 8.00 | Google bağlayıcısıyla (Drive ve Gmail) Claude |
| [Pazartesi özeti](resumen-del-lunes.md) | Her pazartesi 8.00 | Claude Code, klasörünüzde masaüstü görevi (bilgisayar uyanık) |
| [Sabah e-postaları](correos-de-la-manana.md) | İş günleri 8.00 | Claude, Gmail bağlayıcılı zamanlanmış görev |
| [Ay sonu kapanışı](cierre-del-mes.md) | Her ayın 1'i | Claude Code, klasörünüzde masaüstü görevi |
| [Bayrak 1 · Cuma e-postası](relevo-viernes-1-correo.md) | Cuma 16.00 | Ücretli Claude ya da ChatGPT, Gmail ile |
| [Bayrak 2 · Pazartesi hazır](relevo-viernes-2-lunes-listo.md) | Cuma 17.00 (1. bayraktan bir saat sonra) | Claude Code, klasörünüzde masaüstü görevi |

**Bayrak koşusu:** cuma günkü iki görev birbiri ardına çalışır. Birincisi bir dosya bırakır, ikincisi onu okur. İlk haftalarda iki sonucu da okuyun.
