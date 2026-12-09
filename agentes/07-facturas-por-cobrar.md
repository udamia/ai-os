# Ajan 07 · Tahsil edilmemiş faturalar

Ustalar, danışmanlar ve küçük şirketler için · **Tür:** Çalar saat · **Uygulama ve en düşük abonelik:** ücretli Claude, Drive ve Gmail ile

## Profil

| | |
|---|---|
| Neye bakar | Kesilen faturalar tablosuna. |
| Asla | göndermez ya da bankaya veya e-faturaya dokunmaz. |
| Sonucu nereye bırakır | Vadesi geçenler, toplam ve hatırlatmalar. |
| Ne zaman onayınızı ister | Bir şeyi göndermeden, yayımlamadan, oluşturmadan ya da değiştirmeden önce |

## Talimat ([köşeli parantez]leri değiştirin)

```
Her perşembe saat 9'da, Google Drive'daki [Kesilen faturalar] tablosunu aç (sütunlar: müşteri, e-posta, numara, tutar, vade tarihi, durum). “Ödenmedi” olarak işaretli ve vadesi en az [7] gün geçmiş faturaları bul. Her biri için taslak olarak bir ödeme hatırlatması hazırla: adıyla bir selamlama, numara, tutar ve vade tarihi, nazik bir cümle ve sorular için iletişim bilgim. En fazla 5 satır, asla sert bir tonla değil. Banka bilgisi yazma: onları ben eklerim. Tabloyu değiştirme ve hiçbir şey gönderme. Sonunda bana toplamı söyle.
```

## Nerede zamanlanır

Bir saatle. Claude'da: sohbetten zamanlanmış görev (Scheduled > New task) ya da Claude Code'da (Scheduled > New task). ChatGPT'de: saati talimatın içine yazılmış yeni bir sohbet. Gemini'de: zamanlanmış işlemler ya da Task. `tareas-programadas/LEEME.md` dosyasına bakın.

**Önce elle bir deneme:** talimatı bir sohbete yapıştırın ve saati “şimdi” (ya da “son e-postayı al”) olarak değiştirin. Sonuç bir hafta boyunca işe yararsa ancak o zaman zamanlayın.

Size gelecek olan: vadesi geçen faturalar, tahsil edilecek toplam ve her biri için nazik bir hatırlatma. Birkaç faturası olan bir müşteri mi var? Şunu ekleyin: “Hepsinin listesiyle tek bir hatırlatma hazırla.”
