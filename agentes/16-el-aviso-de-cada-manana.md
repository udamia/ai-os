# Ajan 16 · Her sabahki bildirim

Her meslek ve işletme için · **Tür:** Çalar saat · **Uygulama ve en düşük abonelik:** klasörünüzde Claude Code (Claude uygulaması, Code sekmesi); Gmail ve Takvim isteğe bağlı

## Profil

| | |
|---|---|
| Neye bakar | Tahsilatlarınıza ve vadelerinize, müşteri takiplerinize ve görevlerinize (`clientes-privado/` içinde); bağlayıcılar varsa cevapsız e-postalara ve bugünün takvimine. |
| Asla | göndermez, silmez ya da takvimi değiştirmez. |
| Sonucu nereye bırakır | `trabajos/manana-<fecha>.md`, `trabajos/borradores/` içindeki taslaklar ve kurduysanız Telegram'a kısa bir bildirim. |
| Ne zaman onayınızı ister | Bir şeyi göndermeden, yayımlamadan, oluşturmadan ya da değiştirmeden önce |

## Talimat (hazır: `manana` Skill'idir)

```
Pazartesiden cumaya saat 7.30'da şunu yap: manana Skill'ini kullan. python herramientas/aviso_manana.py komutunu çalıştır (Mac'te python3), bağlayıcılarım varsa cevapsız e-postaları ve bugünün takvimini ekle, raporu trabajos/ içine kaydet ve en acil 3 taslağı trabajos/borradores/ içine bırak. Hiçbir şey gönderme, hiçbir şey silme ve takvimi değiştirme. Bildirim botu kuruluysa sonunda python herramientas/aviso_manana.py --telegram komutunu çalıştır.
```

## Nerede zamanlanır

Claude uygulamasında, **Code** sekmesinde, klasörünüz açıkken: **Scheduled > New task > Set up manually** ve gelişmiş seçeneklerde **only on this computer** (yalnızca bu bilgisayarda; klasörünüze ihtiyacı var). Adım adım rehber ve alternatifler (Claude olmadan, bulutta) `tareas-programadas/aviso-de-la-manana.md` içinde.

**Önce elle bir deneme:** “Nasıl gidiyoruz?” yazın. Sonuç üç gün boyunca işe yararsa ancak o zaman zamanlayın.

Size gelecek olan: saat 7.30'da, bugün ilk yapmanız gerekenler 10 satırda, taslaklar hazır.
