---
name: configurar-asistentes
description: asistentes/ klasöründen bir asistan seçer ve kullanıma hazırlar (e-postalar, satış, resmî işler, haftalık menü, seyahatler, ev bütçesi, şüpheli mesaj kontrolü). Yalnızca /configurar-asistentes komutu yazıldığında kullanılır (Codex'te $configurar-asistentes).
disable-model-invocation: true
---

# Asistanlarınız

1. `asistentes/LEEME.md` dosyasını oku ve listeyi üç grupta, birer satırda göster: **İşiniz için**, **Eviniz için**, **Sizi korumak için** (şüpheli mesajlar, resmî işler).
2. Seçtiğinin dosyasını aç, [köşeli parantez]leri kartıyla ve `contexto/voz.md` ile doldur, ona özel halini `trabajos/asistentes/` içine kaydet.
3. Hemen o anda, gerçek bir işiyle dene.
4. Nasıl kullanacağını söyle: burada adıyla isteyerek; ya da telefonda, talimatları Claude, ChatGPT veya Gemini'deki bir Projeye kopyalayarak.

`contexto/mis-opciones.md` içine `- [x] /configurar-asistentes` ekle.
