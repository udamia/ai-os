---
name: traducir-libro
description: Daha önce onaylanmış bir rehberi, e-kitabı ya da uzun bir belgeyi ülkeye uyarlanmış olarak (yasalar, adlar, orada olmayan uygulamalar, fiyat yok) başka bir dile çevirir; bölümler halinde, sözlükle, mekanik kontrolle, ana dili o dil olan bir editörün incelemesiyle, o dilde kapakla ve PDF'le. Biri “[rehberi] [dile] çevir”, “belgeyi İngilizceye çevir”, “[ülke] için sürümü yap”, “[dilde] kapaklar” dediğinde kullan. İki yol: kapaklı metin PDF'i (bir pazarı denemek için hızlı) ya da sayfa sayfa resimli baskı.
---

# Bir kitabı ya da belgeyi çevirmek

Çevirmek kelime değiştirmek değildir: o ülkeden birinin, orada yazılmış gibi okumasını sağlamaktır. Bu yüzden bir sözlük, ülkeye uyarlama, mekanik bir kontrol ve inceleyen, ana dili o dil olan bir editör vardır.

## Adım 0 · 🛑 TL0 · Brief (tek ekran)

1. **Ne çevriliyor, hangi dile, hangi ülke için.** Aynı dil ülkeye göre değişir (Brezilya ya da Avrupa Portekizcesi; Meksika ya da İspanya İspanyolcası; ABD ya da Birleşik Krallık İngilizcesi).
2. **Yol:** A, kapaklı metin PDF'i (pazarın tepki verip vermediğini denemek için: hızlı ve ucuz) ya da B, sayfa sayfa resimli baskı (pazar zaten sattığında). Varsayılan olarak A.
3. **Kaynak:** elinizdeki en çok incelenmiş sürüm. Birkaç dile çevirecekseniz önce temiz bir İngilizce sürüm yapıp ondan çevirmek en iyisidir (“köprü dil”): eskimiş olan her dilde değil, bir kez düzeltilir.
4. **Okura nasıl hitap edileceği** (resmi ya da samimi; bazı dillerde iki biçim vardır, Türkçede “siz” ve “sen”) ve her bölümün başlığı.
5. Hiçbir şey yeniden yapılmasın diye **zaten var olanlar**.

## Adım 1 · Dil sözlüğü (🛑 TL1)

`trabajos/<libro>/traduccion/glosario-<idioma>.md`:

- Okura yönelik **hitap biçimi** (kitapta prompt'lar varsa yapay zekâya yönelik olan da: farklı olabilir), dilin tırnak işaretleri ve sayı biçimi.
- Kitaptaki **sabit etiketler** (1. GÜN, “Sonuç:”, “Şunu deneyin:”) kitap boyunca hep aynı.
- **Özel adlar ve karakterler:** orijinal → yerel tablosu, kitap boyunca aynı ad, o ülkenin şehirleri.
- **Ülkeye özgü ayrıntılar:** kişisel verilerin korunması yasası ve yerel kurum, acil durum numaraları, orada olmayan bir hizmet yerine “bankanızın uygulaması”, yerel kimlik belgesi. **Uydurma yasa, madde ya da rakam yok:** güvenli bir karşılık yoksa genel tutun.
- O dilde ya da ülkede **eksik ya da farklı olan uygulamalar ve araçlar** (İngilizce menüler, olmayan özellikler). Doğrulanamayan “doğrulanacak” diye not edilir ve kitap “ya da benzer bir ad” ifadesini kullanır.
- Örneklerde bile **fiyat ya da para birimli tutar yok**.

Sözlük ve başlıklar gösterilir. Kim onaylar: işletme sahibi (ya da güvenilir, ana dili o dil olan biri).

## Adım 2 · Bölümler halinde çeviri

- En fazla 30.000 karakterlik bölümler; bölüm başına bir alt ajan (ya da asistan, her seferinde bir tane), şu talimatla: başlamadan önce sözlüğü ve kuralları oku; **hiçbir şey eklenmez, özetlenmez ya da atlanmaz** (kaynakla aynı başlıklar, listeler, kutular, prompt'lar ve tablolar); çeviri gibi değil, ana dil gibi duyulmalı; sözlükteki hitap biçimi.
- Dokunulmayanlar: belgenin yapısı (başlıklar, biçimlendirme işaretleri), numaralandırma, dosya adları.

## Adım 3 · Mekanik kontrol

- Dosya dosya kaynakla aynı sayıda başlık, liste, kutu ve prompt (küçük bir betik sayar). Farklar = yeniden yapılacak bölüm.
- Orijinal dilde kalmış kelimeler (en sık 50 kelimeyi arayın).
- Yerine konmuş karakterler (�) ve orijinal ülkeden artıklar (para birimleri, hizmet adları).

## Adım 4 · Ana dili o dil olan editör olarak inceleme

- Kitap başına bir denetçi (iki kısa kitap birlikte; uzun bir kitap iki yarıda): ülke belirtilmiş `traductor-nativo` alt ajanı. Dosyada düzeltir, yeniden yazmaz.
- Genelde düzelttikleri: örneklerde para birimli tutarlar, markaların ve adların çekim ekleri (Türkçede kesme işaretiyle: “Claude'a”, “Gmail'de”), orijinal adıyla kalmış karakterler, birinci şahısta karışık cinsiyet (tek biçimde birleştirilir), aynı kitabın iki yarısı arasında farklı başlıklar (sonunda koordinatör eşitler).
- Baskı tarihleri, sohbet modeli numaraları, ekip adları yok.
- Her denetçi 6 satırda cevap verir: ne değişti, sayılarıyla ve **hangi düğmeler ya da adlar doğrulanmadan kaldı, uygulama uygulama.** Bu kayda girer.

## Adım 5 · Kapak (🛑 TL2)

`tapas-y-mockups` Adım 4: kapağın tamamı, o dildeki tam metinlerle görsel aracına; gerçek hatalar için yeniden yapılır, bir şapka işareti için değil. Küçük süs metinleri (mühürler, sırt) dahil harf harf inceleme.

## Adım 6 · PDF ve kapanış (🛑 TL3)

- İçindekiler, sayfa numaraları ve yer imleriyle PDF (`ebook-de-cero`, “PDF”). PDF'in sabit metinleri (içindekiler, “sayfa”) o dilde.
- Kontrol: eksiksiz yer imleri, son bölüm mevcut, � yok, orijinal ülkeden artık yok.
- Harfleri ve satır sonlarını kontrol etmek için 6 sayfayı küçük resim olarak gösteren bir sayfa.
- Teslim: dilin son sürüm klasörü, oturum kapalıyken denenmiş link ve “incelenecekler” listesi (doğrulanmamış düğmeler, şüpheli yerel adlar).

**Elinizdekiyle çıkın:** ülkeye göre ince ayarlar pazar tepki verirse yapılır; satmazsa hiçbir şey ayarlanmaz.

## B yolu · Resimli baskı

Pazar zaten sattığında: her sayfa, **tek referans olarak kaynağın son sayfasıyla** görsel aracında yeniden yapılır (birebir aynı çıkar, yalnızca dil değişir); geri kalanından önce kapak artı 2 sayfalık onaylı bir pilot, iki inceleme turu (araç sayfaların %10 ila 15'inde kusur bırakır), sayfa numarası PDF hazırlanırken eklenir, asla görsele gömülmez.

## Kurallar

- [ ] Onaylanmış kaynak. Hiçbir şey eklenmez, özetlenmez ya da atlanmaz.
- [ ] Fiyat ya da para birimli tutar yok.
- [ ] Orijinal ülkeden hiçbir şey yok: karakterler, yasalar, belgeler, hizmetler.
- [ ] Uydurma hiçbir şey yok: ülke için güvenli bir bilgi yoksa genel tutun.
- [ ] Kapağın tamamı, yama yok.
- [ ] Doğrulanmamış düğmeler not edildi.
- [ ] Hedef Türkçeyse: “siz” ya da “sen”, yalnızca biri. İspanyolcaysa: Arjantin voseo'su, tarafsız tuteo ya da İspanya İspanyolcası, yalnızca biri. İngilizceyse: ABD ya da Birleşik Krallık yazımı, yalnızca biri.
