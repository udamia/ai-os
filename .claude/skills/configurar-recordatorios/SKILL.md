---
name: configurar-recordatorios
description: Ödeme, telefon görüşmesi ve son tarih hatırlatmalarını kaydeder; sabah bildiriminde ya da telefonun takviminde çıkarlar. Yalnızca /configurar-recordatorios komutu yazıldığında kullanılır (Codex'te $configurar-recordatorios).
disable-model-invocation: true
---

# Hatırlatmalarınız

1. Birer birer sor: “Her ay hangi ödemeleriniz var ve ayın kaçında?”, “Bu günlerde kimi aramanız gerekiyor?”, “Bu yıl neyin süresi doluyor? (sigorta, araç muayenesi, sözleşme, vergiler)”. Bunlar klasörde zaten varsa sormak yerine göster.
2. Her birini kaydet (Mac'te `python3`):
   ```
   python herramientas/recordatorios.py agregar "Kira ödemesi" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "Merve'yi ara" 2026-03-12 --hora 15:00
   ```
   `clientes-privado/recordatorios.csv` içinde dururlar; dosya yalnızca ona aittir ve Excel ile açılır.
3. Listeyi göster (`python herramientas/recordatorios.py todos`) ve `python herramientas/aviso_manana.py` çalıştır: orada onları her sabah göreceği gibi görür.
4. Ona nasıl ulaşırlar:
   - **Her sabah, bildirimle:** `tareas-programadas/aviso-de-la-manana.md` bunu otomatik yapar. `/configurar-telegram` ile telefona gelir.
   - **Tam bir saatte:** Google Takvim bağlıysa (`/configurar-correo`) onayıyla alarmlı etkinliği oluştur. Telefon, bilgisayar kapalıyken de haber verir.

O günden sonra söylemesi yeter: “ayın 10'unda kirayı ödemeyi hatırlat”, “ödedim”.
