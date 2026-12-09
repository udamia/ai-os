---
name: revisar-mi-cerebro
description: İkinci beynin iyi kurulmuş ve güncel olduğunu kontrol eder: eksiksiz ve güncel bağlam, çelişkisiz kurallar, iyi biçimlendirilmiş ve Codex için kopyalanmış Skill'ler ve alt ajanlar, var olan yollar, yanlış yerde şifre ya da müşteri bilgisi olmaması ve neyin kullanılıp neyin kullanılmadığı. trabajos/revisiones/ içine alan başına puan ve en çok katkı sağlayacak 3 iyileştirmeyi içeren tarihli bir rapor bırakır. Biri “beynimi kontrol et”, “klasörü denetle”, “her şey doğru kurulmuş mu?” dediğinde, ayda bir ve bir taşımadan önce kullan.
---

# Beynimi kontrol et

Yapısal bir inceleme: iyi kurulmuş mu? (İşletmenin hangi kısmının iyileştirileceği `mejorar-una-tarea` işidir.) Yalnızca okur. Bir rapor bırakır ve önerir; bir şeyi yalnızca onayla değiştirir.

## Adım 1 · Mekanik kısım

```
python herramientas/revisar_repo.py
```

(Mac'te `python3`.) Gerekli dosyalar, başlığı olan ve name alanı klasörle aynı olan Skill'ler, Codex için birebir kopya, iyi biçimlendirilmiş alt ajanlar, yüklenmeyenleri içeren `.gitignore`, şifre olmaması, `contexto/` ve `clientes-privado/` dışında kişisel veri olmaması. İşaretlediği her şey raporda önce gelir.

## Adım 2 · Dört alan (her biri 0'dan 5'e puan)

### A · Bağlam (beni tanıyor mu?)
- ficha, sobre-mi, voz ve prioridades dosyalarında [köşeli parantez] olmayan `contexto/`.
- Kartta fiyatlar, saatler, kurallar ve en az 5 sık sorulan soru var.
- `prioridades.md` 60 günden kısa süre önce gözden geçirilmiş (dosya tarihine ya da son satıra bakın).
- `voz.md` içinde en az bir gerçek mesaj yapıştırılmış.

### B · Kurallar (nasıl çalışacağını biliyor mu?)
- `AGENTS.md` ve `CLAUDE.md` tutarlı (CLAUDE, AGENTS'ı içe aktarır; ikisinde birbirinin tersini söyleyen hiçbir şey yok).
- Katı kurallar yerinde (onaysız hiçbir şey gönderilmez; şifreler `.env` içinde; müşteriler `clientes-privado/` içinde; eski şeyler `archivo/` içine).
- Canlı dersleri olan ve ikisi arasında çelişki bulunmayan `memoria/lecciones.md`.
- `AGENTS.md` ya da bir Skill içinde geçen hiçbir yol var olmayan bir dosyayı göstermiyor (`` `ruta/` `` için arayın ve kontrol edin).

### C · Yetenekler (ihtiyacı olan her şey var mı?)
- Skill'ler: her birinin `name` alanı klasörle aynı ve ne zaman kullanılacağını söyleyen bir `description` alanı var; hiçbir ikisi aynı ifadeyle tetiklenmiyor (açıklamaları karşılaştırın).
- `name`, `description` ve en az araçla tanımlanmış alt ajanlar.
- `herramientas/` içindeki betikler: her biri `--help` ile ya da argümansız bozulmadan çalışır (en azından `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`).
- Bağlayıcılar: kişinin `sobre-mi.md` içinde kullandığını söyledikleri gerçekten bağlı (kontrol edilemiyorsa sorun).

### D · Kullanım (kullanılıyor mu?)
- Son 14 günden dosyaları olan `trabajos/`.
- Son aydan kayıtları olan `decisiones/registro.md`.
- `tareas-programadas/` içinde etkin olarak listelenen zamanlanmış görevler gerçekten çalışıyor mu? (`trabajos/` içindeki son çıktı).
- 60 gündür hiç kullanılmayan Skill'ler: arşivlemeye aday, silmeye değil.

## Adım 3 · Rapor

`trabajos/revisiones/YYYY-MM-DD.md`:

```
# İnceleme · <tarih>
Mekanik: HER ŞEY YOLUNDA / <n> uyarı
A Bağlam: n/5 · B Kurallar: n/5 · C Yetenekler: n/5 · D Kullanım: n/5 · Toplam: n/20

## Kalanlar, kanıtlarıyla
- <alan> · <ne> · <nerede> · <nasıl kontrol edildi>

## En çok katkı sağlayacak 3 iyileştirme (sırasıyla)
1. <ne> → <kim> → <yapıldığı nasıl kontrol edilir>
2. ...
3. ...

## Önceki incelemeyle karşılaştırma (varsa)
<ne yükseldi, ne düştü, ne düzeltildi>
```

Her eksik kanıtıyla: yol, satır ya da komut. Kanıt yoksa eksik değil şüphedir ve öyle adlandırılır.

## Adım 4 · Her şeyle ne yapılır

- Mekanik sorunlar (Codex kopyası olmayan bir Skill, klasörden farklı bir ad): onayla hemen düzeltilir, zararsızdır.
- Kurallar arasında bir çelişki: gösterilir ve işletme sahibi karar verir. Kendi başına seçilmez.
- Bozuk bir yol: doğru ada düzeltilir ya da atıf çıkarılır.
- Eski bağlam: somut konuyla `entrevistame` öner.
- Eksik bir yetenek: `mejorar-una-tarea` öner.
- Bir sonraki incelemeye kadar daha yüksek puan iddia etme: kullanım, kullandıkça birikir.

## Kurallar

- Yalnızca okuma. Yazdığı tek şey rapordur (ve onaylı mekanik düzeltmeler).
- İçeriklerini göstermek için asla `.env` ya da `clientes-privado/` açmaz: yalnızca var olduklarını ve git dışında olduklarını teyit eder.
- Ayda bir yeter. Beyni başka bir bilgisayara taşımadan önce zorunludur.
