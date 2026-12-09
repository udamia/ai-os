# Görev · Sabah bildirimi

- **Ne zaman:** Pazartesiden cumaya 7.30'da (ya da işe başlamadan yarım saat önce).
- **En iyi nerede çalışır:** bilgisayarınızdaki Claude uygulamasında, bu klasör üzerinde zamanlanmış görev olarak (klasöre ihtiyacı olduğu için bulut görevi değildir). Bilgisayar kapalıyken çalışmasını istiyorsanız 3. seçeneğe bakın.
- **Asla yapmadıkları:** göndermek, silmek ya da ödemek. Raporu `trabajos/` içine bırakır ve kurduysanız Telegram'a kısa bir bildirim gönderir.

## Seçenek 1 · Elle deneyin (önce bunu yapın)

Asistanınızda, klasörün içindeyken:

```
Nasıl gidiyoruz?
```

`manana` Skill'ini kullanır. Sonuç üç gün üst üste işe yararsa zamanlayın.

## Seçenek 2 · Bilgisayarınızda kendi kendine çalışsın (önerilen)

Claude uygulamasında: **Code** sekmesi, bu klasörü açın ve **Scheduled** menüsünde **New task** > **Set up manually** seçeneğine dokunun. Gelişmiş seçeneklerde **only on this computer** (yalnızca bu bilgisayarda) seçeneğini seçin (böylece klasörünüzü görür). Bu talimatı yapıştırın:

```
Pazartesiden cumaya saat 7.30'da şunu yap: manana Skill'ini kullan. python herramientas/aviso_manana.py komutunu çalıştır (Mac'te python3), bağlayıcılarım varsa cevapsız e-postaları ve bugünün takvimini ekle, raporu trabajos/ içine kaydet ve en acil 3 taslağı trabajos/borradores/ içine bırak. Hiçbir şey gönderme, hiçbir şey silme ve takvimi değiştirme. Bildirim botu kuruluysa sonunda python herramientas/aviso_manana.py --telegram komutunu çalıştır.
```

Bilgisayar o saatte açık (ya da uyanık) olmalı. İlk seferde **Run now** (şimdi çalıştır) düğmesine dokunun ve sonucu okuyun.

## Seçenek 3 · Bilgisayar kapalıyken (aboneliğiniz izin veriyorsa)

Claude Code'un buluttaki zamanlanmış görevleri (terminalde `/schedule` ya da claude.ai/code/routines) bilgisayarınız olmadan çalışır, ama GitHub'daki deponuzun bir kopyası üzerinde çalışırlar ve `clientes-privado/` klasörünü görmezler (yüklenmez). Bağlayıcılarla e-posta ve takvim kısmı için işe yararlar, tahsilatlarınız ve takipleriniz için değil. İkisini de bilgisayar kapalıyken istiyorsanız alternatif, küçük bir bilgisayarı açık bırakmak ya da 2. seçeneği hep açık duran bir bilgisayarda kullanmaktır.

## Seçenek 4 · Claude olmadan, yalnızca bildirim

Yalnızca tahsilatların, takiplerin ve görevlerin sayılarını istiyorsanız yapay zekâya ihtiyacınız yok: işletim sisteminizin görev zamanlayıcısı her sabah `python herramientas/aviso_manana.py --telegram` komutunu çalıştırabilir. Bu görevi bilgisayarınızda oluşturmanız için asistanınızdan yol göstermesini isteyin (Windows: Görev Zamanlayıcı; Mac: bir “launchd” işi ya da Kestirmeler ile bir hatırlatma). Yalnızca okur ve hiçbir maliyeti yoktur.

## Kendi başına bırakmadan önce

1. Bir kez elle çalıştırın ve sonucu kontrol edin.
2. Bir şey eksikse `clientes-privado/` içine ekleyin (tahsilatlar, takip, görevler): bildirim yalnızca orada yazanı gösterir.
3. İlk hafta her sonucu okuyun.
