---
name: configurar-correo
description: Kişinin e-postasını ve takvimini bağlar; böylece asistan neye cevap vereceğini ve bugün kiminle görüşeceğini söyler. Yalnızca /configurar-correo komutu yazıldığında kullanılır (Codex'te $configurar-correo). Sohbette bir e-postadan söz etmek onu başlatmaz.
disable-model-invocation: true
---

# E-postanız ve takviminiz

1. Ne kazandığını anlat: her sabah hangi e-postaların cevap beklediğini ve takviminde ne olduğunu bilir. Asistan okur ve taslak hazırlar; gönderen kendisidir.
2. Claude uygulamasında: **Ayarlar > Bağlayıcılar > Gmail > Bağlan**. Bir Google penceresi açılır: hesabını seçer ve kabul eder. Şifresini yalnızca orada yazar.
3. Bu klasörü kapatıp yeniden açsın. Dene: “Bugünkü e-postalardan hangileri cevap bekliyor?”. Üçünü, birer satırda göster.
4. **Google Takvim** için de aynısı. Dene: “Yarın neyim var?”.
5. Outlook ya da başka bir e-posta kullanıyorsa aynı bağlayıcı listesinde ara. Daha fazlası: `referencias/conectores.md`.
6. `manana` Skill'ini çalıştır: artık e-postaları ve takvimi de içeriyor.

Bitirmek için `contexto/mis-opciones.md` içine `- [x] /configurar-correo` ekle (dosya yoksa oluştur).
