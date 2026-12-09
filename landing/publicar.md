# Sayfanızı ücretsiz yayımlayın

Üç yol. Sizinki gibi bir sayfa için hepsi ücretsiz ve hepsi asma kilitli (https). 30/11/2026 tarihinde kontrol edildi; bir düğmenin adı değiştiyse en yakın olanı arayın.

## Seçenek 1 · Netlify Drop (en kolayı, 1 dakika)

1. Bilgisayarınızda sayfanızı tek başına bir klasöre koyun, dosyanın adı **`index.html`** olsun (asistanınız onu `trabajos/landing/` içinde böyle bırakır).
2. **app.netlify.com/drop** adresine gidin.
3. **Klasörün tamamını** noktalı alana **sürükleyin**. Bu kadar: size `tuhaf-ad-123.netlify.app` gibi bir adres verir. Telefonunuzda deneyin.
4. Silinmesin ve adını değiştirebilesiniz diye: teklif ettiğinde **bir hesap açın** (e-postanızla ya da Google ile). **Site configuration > Change site name** bölümünde kendinize ait bir ad verin: `isletmeniz.netlify.app`.
5. **Sayfayı güncellemek için:** sitenin panelinde, **Deploys** sekmesinde klasörü yeniden sürükleyin.

Siteye uzun süre dokunmazsanız Netlify onu duraklatabilir: panele girip yeniden açarsınız. Faal bir işletmede bu olmaz.

## Seçenek 2 · GitHub Pages (beyniniz için zaten GitHub kullanıyorsanız)

Avantajı: asistanınız onu bir commit ile kendisi güncelleyebilir.

1. GitHub'da `mi-pagina` adlı **herkese açık (public)** yeni bir depo oluşturun (sayfa zaten herkese açık; beyniniz başka bir depoda gizli kalır).
2. `index.html` dosyasını yükleyin (**Add file > Upload files** düğmesi) ya da asistanınızdan `trabajos/landing/` klasöründen yapmasını isteyin.
3. Depoda: **Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save**.
4. Bir iki dakika içinde sayfa `https://kullanici-adiniz.github.io/mi-pagina/` adresinde olur.

`index.html` dosyasındaki her değişiklik kendiliğinden yayımlanır.

## Seçenek 3 · Vercel ya da Cloudflare Pages (teknik bilgisi olan biri size yardım ediyorsa)

2. seçenekteki GitHub deposunu bağlayarak çalışırlar. Çok iyiler ama birkaç adım daha gerektirirler ve Vercel her işletme sayfasını “ticari kullanım” sayar (ücretli plan isteyebilir). Başlamak için 1. ya da 2. seçenek yeter.

## Kendi alan adınız (isletmeniz.com)

1. Alan adını istediğiniz yerden satın alın (`.com.tr` gibi ülke uzantıları için genellikle daha uygun yerli firmalar vardır). Yıllık maliyeti düşüktür.
2. Netlify'da: **Domain management > Add a domain**. Alan adını satın aldığınız yere hangi iki DNS kaydını eklemeniz gerektiğini gösterir (neredeyse her zaman bir `A` kaydı ve `www` için bir `CNAME`). GitHub Pages'te: **Settings > Pages > Custom domain** ve gösterdiği kayıtlar.
3. Bu kayıtları alan adının paneline yapıştırın (“DNS” ya da “DNS bölgesi” bölümünü arayın). Çalışmaya başlaması birkaç dakikadan bir güne kadar sürer.
4. Asma kilidi (**HTTPS**) açın: Netlify'da otomatiktir; GitHub Pages'te göründüğünde **Enforce HTTPS** kutusunu işaretleyin.

Asistanınıza “alan adımı [Netlify / GitHub Pages] üzerinde bağlamam için bana yol göster” deyin: ona tarif ettiğiniz ekrandan panelinizi okuyarak hangi kaydın hangi alana gittiğini söyler. Alan adı firmanızın şifresini ona asla vermeyin.

## Yayımlamadan önce, her zaman

```
python herramientas/revisar_landing.py trabajos/landing/index.html
```

(Mac'te `python3`.) **GEÇTİ** demelidir. KALDI derse liste neyi düzelteceğinizi söyler (doldurulmamış bir alan, hedefi olmayan bir düğme, yanlış yazılmış bir WhatsApp linki). Sayfayı ilk kez birine göndermeden önce `revisor-de-landing` de ona insan gözüyle bakar.

## Ölçmek (isteğe bağlı, ücretsiz)

- **WhatsApp'a tıklamalar:** düğme önceden doldurulmuş bir metinle gelir (“Merhaba, sayfanızı gördüm…”): böyle başlayan her mesaj oradan gelmiştir.
- **Ziyaretler:** Netlify panelde temel bir sayı gösterir. Daha fazlasını isterseniz (nereden geldikleri, neye baktıkları) asistanınıza “satış sayfasına Google Analytics ya da Clarity ekle” deyin: hesabı açmanız için yol gösterir ve kodu yapıştırır. Kullandığınız çerezleri sayfada belirtin (KVKK ve ülkenizin kuralları bunu isteyebilir).
