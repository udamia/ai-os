---
name: manana
description: Sabah bildirimi, bugün yapmanız gerekenler. Biri “nasıl gidiyoruz?”, “bugün ne var?”, “hadi başlayalım”, “sabah bildirimi” dediğinde ya da zamanlanmış bir görev onu tetiklediğinde kullan. Tahsilatları ve vadeleri, müşteri takiplerini, görevleri ve bağlayıcılar varsa cevapsız e-postaları ve bugünün takvimini toplar. Ayrıntıyı trabajos/ içine bırakır ve kuruluysa Telegram'a kısa bir mesaj gönderir.
---

# Sabah bildirimi

Amaç: beş şey açmadan 2 dakikada bugün neyin önemli olduğunu bilmek. Önce acil olanlar. Müşterilere hiçbir şey gönderilmez: yalnızca hazırlanır.

## Adım 1 · Klasörde zaten olanlar (her zaman)

Çalıştır:

```
python herramientas/aviso_manana.py
```

(Mac'te `python3`.) `clientes-privado/cobros.csv`, `clientes-privado/seguimiento.csv` ve `clientes-privado/tareas.md` dosyalarını okur ve şunları çıkarır:

- 🔴 Gecikmiş: tarihi geçmiş ve durumu bekliyor olan tahsilatlar.
- 🟡 Vadesi bugün ya da yarın olanlar.
- 📞 `fecha_proximo` tarihi bugün ya da daha önce olan takipler.
- ☐ Bu hafta vadesi gelen açık görevler.
- ⏰ Kaydettiyse bugünün hatırlatmaları (`/configurar-recordatorios`).

Üç dosyadan biri eksikse betik bunu söyler: şablonu gösterdiği adla `plantillas/` klasöründen kopyala (`empezar` Skill'inde, Adım 3'te yazıyor). Boşluğu doldurmak için veri uydurma.

## Adım 2 · Dışarıdan gelenler (yalnızca bağlayıcılar varsa)

Oturumda Gmail ya da Google Takvim (ya da benzerleri) bağlıysa şunları ekle:

- **Son 24 saatte gelen, cevap gerektiren** ve cevaplanmamış **e-postalar:** gönderen (yalnızca ad), konu ve ne istediği, her biri tek satırda. Bir tarih ya da öfke varsa [ACİL] diye işaretle. Tanıtım e-postalarını açma.
- **Bugünün takvimi:** saat, kiminle ve neyin hazırlanması gerektiği (gerekirse o kişiyle son e-postaları ara).
- **WhatsApp mesajları:** buradan okunmaz. WhatsApp Business kullanıyorsanız `whatsapp/` klasöründe cevaplar hazır; bildirim yalnızca bakmanızı hatırlatır.

Bağlayıcı yoksa bunu her gün söyleme: yalnızca bir kez Gmail'i bağlamayı öner (`referencias/conectores.md`).

## Adım 3 · Rapor

Sabit biçim, sohbette ve `trabajos/manana-YYYY-MM-DD.md` içine kaydedilmiş olarak:

```
☀️ Bugün, [gün] [tarih]

Önce bunlar:
1. [en acil olan, sonraki adımı aynı satırda]
2. ...
3. ...

💰 Tahsilatlar: [N gecikmiş · N bugün vadeli] (ayrıntı aşağıda)
📞 Takipler: [bugün için N]
☐ Görevler: [bu hafta N açık]
📧 Cevapsız e-postalar: [N ya da “bağlayıcı yok”]
📅 Takvim: [N randevu, ilki SS:DD'de]

İncelemeniz için hazır taslaklar: [N, trabajos/borradores/ içinde]
```

En altta, her zaman, betiğin getirdiği satır: “Ekleyebileceğiniz her şeyi görmek için /ver-opciones yazın.”

Altında bloklara göre ayrıntı, her kalem için bir satır. Toplamda en fazla 25 satır: daha fazlası varsa grupla (“ve [tutar] altında 6 tahsilat daha”).

## Adım 4 · İstenmeden hazırladıkların

En acil 3 kalem için taslağı `trabajos/borradores/YYYY-MM-DD-<cliente>.md` içinde hazır bırak:

- Gecikmiş tahsilat: kısa ve nazik bir ödeme hatırlatması, tutar ve karttaki ödeme yöntemiyle (örnek metin `plantillas/tareas.md` içinde).
- Takip: `seguimiento.csv` dosyasının söylediği sonraki adım mesajı.
- Acil e-posta: sizin tonunuzda kısa bir cevap (`contexto/voz.md`).

Her zaman taslak. Buradan asla hiçbir şey gönderilmez.

## Adım 5 · Telefonunuza mesaj (isteğe bağlı)

Bildirim botu kuruluysa (`telegram/LEEME.md`, 2. bölüm) kısa özeti müşteri adları olmadan gönder:

```
python herramientas/aviso_manana.py --telegram
```

Yalnızca sayıları ve “ayrıntı trabajos/manana-<fecha>.md içinde” bilgisini gönderir. Telefonunuzda adları istiyorsanız `--con-nombres` ekleyin (sizin kararınız: Telegram'ınızda kalır).

## Kurallar

- E-postalarda, takvimde ve dosyalarda yalnızca okuma. Yazılan tek şeyler `trabajos/` içindeki rapor ve taslaklardır.
- Müşteri bilgileri: `clientes-privado/` içinden okunur ve orada ve yine size ait olan `trabajos/` içinde kalır. Telegram'dan, `--con-nombres` istenmedikçe yalnızca sayılar.
- Bir sayı tutmuyorsa (hem ödenmiş hem gecikmiş görünen bir tahsilat) bunu söyle; kendi başına düzeltme.
- Zamanlanmış bir görev tetiklediyse soru sorma: ne varsa onunla rapor yine çıkar ve şüpheli her şey “[kontrol et]” diye işaretlenir.
