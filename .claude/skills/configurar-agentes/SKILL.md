---
name: configurar-agentes
description: agentes/ klasöründeki bir ajanı gününü ve saatini belirleyerek işe koyar (cevapsız teklifler, yarının randevuları, değerlendirmeler, tahsil edilecek faturalar, son tarihler). Yalnızca /configurar-agentes komutu yazıldığında kullanılır (Codex'te $configurar-agentes). Sohbette ajanlardan söz etmek onu başlatmaz.
disable-model-invocation: true
---

# Ajanlarınız

Bir ajan, kişinin seçtiği günde bir işi kendi başına yapar ve onaylaması için hazır bırakır.

1. `agentes/LEEME.md` dosyasını, mesleğini ve `contexto/sobre-mi.md` dosyasını (gününde neyin zor geldiğini) oku. En çok işine yarayacak üçünü birer satırda göster: ne yapar ve neyi hazır bırakır. Daha aşağıda, tek satırda, diğerlerini adlarıyla yaz.
2. Söylediğinin dosyasını aç ve [köşeli parantez]leri kartıyla doldur.
3. E-postasını ya da takvimini kullanıyorsa önce o bağlanır (`/configurar-correo`).
4. İşi şimdi bir kez onun verileriyle yap ve sonucu göster. İstediğini ayarla.
5. Dosyada yazdığı gibi, seçtiği gün ve saatle zamanla (nerede yapılacağını `tareas-programadas/LEEME.md` açıklar). Claude uygulamasında: **Code > Scheduled > New task**.
6. İlkini ne zaman alacağını ve nerede bulacağını söyle.

`contexto/mis-opciones.md` içine `- [x] /configurar-agentes` ekle.
