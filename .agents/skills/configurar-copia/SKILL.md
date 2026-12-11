---
name: configurar-copia
description: Bu klasörün özel bir kopyasını GitHub'da saklar ve başka bir bilgisayara nasıl getirileceğini öğretir. Yalnızca /configurar-copia komutu yazıldığında kullanılır (Codex'te $configurar-copia).
disable-model-invocation: true
---

# Yedek kopyanız

1. **github.com** üzerinde ücretsiz hesabını açsın, **GitHub Desktop** programını (desktop.github.com) kursun ve o hesapla girsin.
2. `python herramientas/revisar_repo.py` çalıştır (Mac'te `python3`): **HER ŞEY YOLUNDA** demeli. İşaret ettiklerini onunla birlikte düzelt.
3. GitHub Desktop'ta: **File > Add local repository** > bu klasör. Henüz bir depo olmadığını söylerse **create a repository** düğmesine dokunup onaylasın. Klasör zaten başka bir depoya bağlıysa (git ile indirildiyse) **Repository > Repository settings > Remote** bölümünde görüneni kaldırsın.
4. **Publish repository**, **Keep this code private** kutusu işaretli olarak.
5. github.com'a girip klasörünü **Private** etiketiyle görsün.

Anahtarlar ve `clientes-privado/` bilerek yalnızca onun bilgisayarında kalır. Müşterilerinin de kopyası olsun isterse: haftada bir `clientes-privado` klasörünü bir USB belleğe ya da kişisel bulutuna kopyalasın.

Bundan sonra `/ordenar` günün işini kaydeder. Başka bir bilgisayarda: GitHub Desktop > **File > Clone repository**.

`contexto/mis-opciones.md` içine `- [x] /configurar-copia` ekle.
