---
name: actualizar-mi-cerebro
description: Kişinin bilgilerine dokunmadan bu klasörün son sürümünü getirir. “Beynimi güncelle”, “klasörün son sürümünü getir” dediklerinde ya da /actualizar-mi-cerebro yazdıklarında kullan.
---

# Beynimi güncellemek

1. `python herramientas/actualizar.py` çalıştır (Mac'te `python3`). Yalnızca bakar ve ne getireceğini gösterir.
2. Üç satırda anlat: ne ekleniyor, ne yenileniyor ve bilgileri olduğu gibi kalıyor (bağlam, müşteriler, kararlar, hafıza, işler, WhatsApp cevapları ve anahtarlar).
3. Onayıyla `python herramientas/actualizar.py --hacer`. Yerine yenisini koyduğu her şeyin kopyasını saklar.
4. `python herramientas/revisar_repo.py` çalıştır: **HER ŞEY YOLUNDA** demeli.
5. Claude'u kapatıp bu klasörde yeniden açmasını iste.

Uyarladığı dosyalar varsa onunkiler kalır. Klasördeki hali `archivo/copias-de-la-carpeta/<tarih>/para-mirar/` içindedir: ikisine de bak; işine yarayacak bir şey varsa onayıyla kendisininkine eklemeyi öner. `AGENTS.md` her zaman bu gruptadır.

Her şeyi eski haline döndürmek için: `python herramientas/actualizar.py --volver`.
