---
name: memoria-y-skills
description: Geri kalan her şeyin nasıl yazılacağını öğreten Skill. Hafızaya ne girer ne girmez (ve ne AGENTS.md'ye, contexto/'ya, bir Skill'e, bir estado.md'ye ya da decisiones/'a gider), bir ders nasıl yazılır ve güncellenir, budama nasıl yapılır (kopyalar, süresi dolanlar, çelişkiler), uzun bir işi kaldığı yerden almak için estado.md ve yeni bir Skill nasıl yazılır (başlık, tetikleyiciler, adımlar, duraklar, sürüm). Biri “bunu kaydet”, “şunu hatırla”, “bu bir kural”, “hafızayı temizle”, “X için Skill yap”, “bunu Skill'e çevir”, “X'e nasıl kaldığım yerden devam ederim” dediğinde ve herhangi bir SKILL.md oluşturmadan ya da düzenlemeden önce kullan.
---

# Hafıza ve Skill'ler

Öğrenilen kaybolmasın, tek bir yerde dursun ve her oturum onu bulup aynı şekilde uygulasın diye.

## 1 · Her şey nereye gider (yazmadan önce yeri seç)

| Ne olduğu | Nereye gider |
|---|---|
| İşletme sahibinden birçok göreve uygulanan bir düzeltme ya da tercih | `memoria/lecciones.md` (`aprender` Skill'i) |
| İşletmeyle ilgili bir bilgi (fiyat, saat, kural, araç) | `contexto/ficha-del-negocio.md` ya da ilgili `contexto/` sayfası |
| İşletme sahibinin kim olduğu, nasıl çalıştığı, cevapları nasıl istediği | `contexto/sobre-mi.md`, `contexto/voz.md` |
| Her oturumun her zaman yüklü olması gereken bir talimat | `AGENTS.md` (ve `CLAUDE.md` onu içe aktarır). İşletme sahibinin onayıyla |
| Bir şeyin uzun ayrıntısı (fiyat listesi, prosedür, kılavuz) | `referencias/` |
| Başı ve sonu olan bir işin yöntemi | **Bir Skill** (4. bölüm) |
| Uzun bir işin ilerleyişi | `trabajos/<trabajo>/estado.md` (3. bölüm) |
| Önemli bir karar | `decisiones/registro.md`, sona, asla silinmez |
| Yapılacak açık işler | `clientes-privado/tareas.md` |

**Asla hafızaya ya da `contexto/` içine girmeyenler:** müşteri bilgileri (yüklenmeyen `clientes-privado/` içine gider), şifreler ya da token'lar (`.env` içine gider), dosyalar okunarak çıkarılabilenler, günün rakamları.

**Ne zaman kaydedilir:** işletme sahibi bir şeyi düzelttiğinde, bir kuralı onayladığında ya da “hatırla” dediğinde ve bir sonraki oturumun ihtiyaç duyduğu ve kendisi çıkaramayacağı kalıcı bir bilgi ortaya çıktığında. Her ayrıntı için değil.

## 2 · Üç mekanizma (beyin bozulmasın diye)

| Mekanizma | Ne olduğu | Burada nasıl yapılır |
|---|---|---|
| **Toparlamak** | Her oturum kapanırken yeni olan, tarihi ve kaynağıyla kendi dosyasına gider | `ordenar` Skill'i |
| **Öğrenmek** | Her hata uyarısıyla bir derse dönüşür: “bunu yapmak üzereyken bunu oku” | `aprender` Skill'i; bir sürece aitse o Skill'in içine de |
| **Budamak** | Eskiyi atan, tekrar edeni birleştiren ve çelişeni işaretleyen düzenli bir geçiş | Bu Skill, 5. bölüm, ayda bir |

## 3 · Uzun bir işi kaldığı yerden almak için estado.md

Yeniden başlayan bir asistan sohbeti görmez. Bir oturumdan uzun süren her işin üç bloklu bir `trabajos/<trabajo>/estado.md` dosyası vardır:

1. Trafik ışığı ve tarihle **aşama tablosu** (🟢 yapıldı · 🟡 işletme sahibini bekliyor · 🔴 takıldı · ⚪ başlamadı · ⏸️ bilerek durduruldu).
2. **Güncel kararlar, en fazla 15 satır:** ad, kapsam, neyin onaylandığı. Yeni olan eskinin yerine geçer. Kaldığın yerden devam etmek için okuman gereken tek şey budur.
3. **Kayıt:** tarih, saat ve kaynakla her olay için bir satır (“15.03 10.40 (işletme sahibi, sohbetten): kapak onaylandı, B seçeneği”).

Her durak açılırken ve kapanırken, bir şey seçildiğinde ve bir aşama bittiğinde yazılır. Reddedilen `descartados/` içine gider. “X ile devam edelim” = `estado.md` dosyasını oku ve ne olduğunu, hangi durağın açık olduğunu ve neye ihtiyaç olduğunu içeren kartı gönder.

**Fark:** hafıza işin nasıl yapıldığını saklar; `estado.md` bu işin nerede bırakıldığını saklar.

## 4 · Bir Skill nasıl yazılır

### Önce
1. Benzeri zaten var mı? (`ls .claude/skills/`). Varsa onu iyileştir.
2. Kaynakları topla: konuyla ilgili dersler, komşu Skill'ler, var olan betikler, gerçek işlerin `estado.md` dosyalarının söyledikleri.
3. Komşularla sınırı çiz: bu Skill ne yapar ve diğerlerinin her birine ne bırakır. Bir adımı başka biri zaten karşılıyorsa o çağrılır, kopyalanmaz.

### Klasör ve başlık
`.claude/skills/<kucuk-harfle-ad>/SKILL.md`. Kendi betikleri o klasörün içindeki `scripts/` klasörüne gider; birkaç Skill kullanıyorsa `herramientas/` içine.

```
---
name: <klasörle aynı>
description: <ne yaptığı, bir iki cümlede>. Biri “<tam ifade>”, “<başka bir ifade>” dediğinde, <ifadesiz durum> olduğunda kullan.
---
```

**Skill'in tetiklenip tetiklenmeyeceğine `description` karar verir:** ifadeleri işletme sahibinin söylediği gibi, tırnak içinde ve durumları içerir. En fazla 1.024 karakter.

### Gövde
1. **Ne zaman kullanılır ve ne zaman kullanılmaz** (ve o durumda hangi Skill kullanılır).
2. **Ne çıkar ve ne zaman biter.**
3. Numaralı **adımlar**: ne okunur, ne çalıştırılır (tam komut), ne çıkar. **Kodlu 🛑 duraklar:** ne gösterilir, işletme sahibi ne cevap verir, kim karar verir.
4. Madde madde işaretlenen **kurallar ve kontrol listesi**. `AGENTS.md` içindeki katı kurallar bir Skill'de gevşetilmez.
5. **İyileştirmeler:** sürümler ve düzeltmeler, her biri tek satır.

Telefondan sohbetle kullanılıyorsa: kısa biçim, her satırda bir bilgi, numaralı seçenekler.

### Bitince
1. Betik varsa: `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`.
2. `python herramientas/sincronizar_skills.py` (Codex için kopya).
3. `python herramientas/revisar_repo.py`.
4. İşletme sahibinin var olduğunu bilmesi gerekiyorsa `AGENTS.md` içinde bir satır (onayıyla).

### Sürümler
- **0.1 taslak:** kaynaklardan yazılmış, işletme sahibinin düzeltmesi olmadan.
- **0.x denenmiş:** işletme sahibi bir prova istedi (“hiçbir şey yapmadan nasıl yapacağını anlat”) ve düzeltti.
- **1.0:** gerçek bir istekte çalıştı ve iyi gitti.

## 5 · Budama (ayda bir, 20 dakika)

`memoria/lecciones.md`, `AGENTS.md`, `contexto/` ve Skill'leri şunları arayarak gözden geçir:

| Bulgu | Ne önerilir |
|---|---|
| Aynı şeyi söyleyen iki ders | Daha eksiksiz olanda birleştir; diğeri “L<n> ile birleştirildi” diye işaretlenir |
| Süresi dolmuş bir ders (bitiş tarihi vardı) | “<tarih> tarihinde SÜRESİ DOLDU” ve Geçmiş bölümüne taşınır |
| Birbiriyle çelişen iki ders | İkisine de yazılır (“L<n> ile çelişiyor: … geçerli”); işletme sahibinin en yeni söylediği kazanır; net değilse sor |
| Bir betiğin ya da Skill'in zaten uyguladığı bir ders | Onu uygulayanla birlikte “Artık otomatik olanlar” bölümüne |
| 60 gündür kullanılmayan bir Skill | `archivo/` için aday (silinmez) |
| Geçen ama var olmayan bir yol | Düzeltilir ya da çıkarılır |
| 60 günden uzun süredir dokunulmamış bağlam | O konuda `entrevistame` öner |

Her bulgu numaralı bir öneridir, her seferinde bir tane, işletme sahibinin onayıyla. Toplu hiçbir şey yok. Arşivlemek silmek değildir: `archivo/memoria/<fecha>/` içine taşınır.

**Hissi değil ölçüleni say:** öncesinde ve sonrasında kaç canlı ders, kaç kopya, kaç bozuk yol. `trabajos/revisiones/poda-<fecha>.md` içine gider.

## 6 · Provalar (bir Skill nasıl eğitilir)

1. İşletme sahibi somut bir şey ister: “prova: bir mutfak yenilemesi için teklifi hazırla”.
2. Asistan **hiçbir şey yapmadan** nasıl yapacağını adım adım anlatır: neyi okuyacağını, neyi soracağını (yalnızca kendisi çıkaramayacağı şeyleri), önce hangi durağın geldiğini, ne kadar sürdüğünü.
3. İşletme sahibi düzeltir. Her düzeltme Skill'e (“İyileştirmeler” bölümü) ve başka görevlere de uyuyorsa bir derse girer.
4. Gerçek istek: kullanılır ve düzeltilenler not edilir.
5. Yalnızca istendiğinde ve Skill denenmişken zamanlanır.
