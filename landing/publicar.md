# Így teszed közzé az oldaladat ingyen

Három lehetőséged van. Egy ilyen oldalhoz mindhárom ingyenes, és mindegyiknél ott a lakat (https). Ellenőrizve: 2026. 11. 30. Ha egy gomb neve azóta megváltozott, keresd a hozzá hasonlót.

## 1. lehetőség · Netlify Drop (a legegyszerűbb, 1 perc)

1. A számítógépen tedd az oldaladat egy külön mappába, a fájl neve legyen **`index.html`** (az asszisztensed pont így hagyja a `trabajos/landing/` mappában).
2. Nyisd meg ezt: **app.netlify.com/drop**.
3. **Húzd rá az egész mappát** a szaggatott vonalas részre. Kész is: kapsz egy ilyesmi címet: `nombre-raro-123.netlify.app`. Nézd meg a telefonodon is.
4. Hogy ne törlődjön, és át tudd nevezni: **regisztrálj** (e-maillel vagy Google-fiókkal), amikor felajánlja. A **Site configuration > Change site name** résznél adj neki saját nevet, például: `tunegocio.netlify.app`.
5. **Az oldal frissítése:** az oldal kezelőfelületén, a **Deploys** fülön húzd rá újra a mappát.

Ha sokáig nem nyúlsz az oldalhoz, a Netlify szüneteltetheti. Ilyenkor csak belépsz, és újra bekapcsolod. Egy működő vállalkozásnál ez nem fordul elő.

## 2. lehetőség · GitHub Pages (ha már GitHubon tartod a második agyadat)

Előnye: az asszisztensed magától is frissíteni tudja, egy commit-tal.

1. Hozz létre a GitHubon egy új, **nyilvános** repository-t `mi-pagina` néven. Az oldal úgyis nyilvános, a második agyad pedig továbbra is privát marad egy másik repository-ban.
2. Töltsd fel az `index.html` fájlt (**Add file > Upload files** gomb), vagy kérd meg az asszisztensedet, hogy töltse fel a `trabajos/landing/` mappából.
3. A repository-ban: **Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save**.
4. Egy-két perc múlva az oldal itt lesz elérhető: `https://tu-usuario.github.io/mi-pagina/`.

Az `index.html` minden módosítása magától megjelenik az oldalon.

## 3. lehetőség · Vercel vagy Cloudflare Pages (ha segít valaki, aki ért hozzá)

Ezek a 2. lehetőségnél létrehozott GitHub repository-hoz kapcsolódva működnek. Kiválóak, de pár lépéssel többet kérnek. A Vercel ráadásul minden vállalkozás oldalát „üzleti használatnak” tekinti, így fizetős csomagot kérhet. Kezdésnek az 1. vagy a 2. lehetőség bőven elég.

## Saját domain (tunegocio.com)

1. Vedd meg a domaint ott, ahol szeretnéd. `.hu` végződéshez a hazai regisztrátoroknál általában olcsóbban hozzájutsz. Évente nem kerül sokba.
2. A Netlifyban: **Domain management > Add a domain**. Megmutatja, melyik két DNS-bejegyzést kell beírnod ott, ahol a domaint vetted (szinte mindig egy `A` és egy `CNAME` bejegyzést a `www`-hez). GitHub Pagesnél: **Settings > Pages > Custom domain**, és az ott megadott bejegyzések.
3. Másold be ezeket a bejegyzéseket a domain kezelőfelületén (keresd a „DNS” vagy „DNS-zóna” részt). Pár perctől egy napig tarthat, mire működni kezd.
4. Kapcsold be a lakatot (**HTTPS**). A Netlifyban ez magától megtörténik. GitHub Pagesnél pipáld be az **Enforce HTTPS** lehetőséget, amikor megjelenik.

Kérd az asszisztensedet: „vezess végig, hogyan kössem be a domainemet a [Netlify / GitHub Pages] oldalon”. Elmondja, melyik bejegyzés melyik mezőbe kerül, ha leírod neki, mit látsz a képernyőn. A domain-regisztrációs fiók jelszavát soha ne add meg neki.

## Közzététel előtt mindig

```
python herramientas/revisar_landing.py trabajos/landing/index.html
```

(Macen `python3`.) Azt kell kiírnia: **PASA** (RENDBEN). Ha azt írja, NO PASA (NINCS RENDBEN), a lista megmutatja, mit kell javítani (egy kitöltetlen mezőt, egy gombot, ami nem visz sehova, vagy egy rosszul beírt WhatsApp-számot). A `revisor-de-landing` pedig alaposan átnézi, mielőtt először elküldöd valakinek.

## Mérés (nem kötelező, ingyenes)

- **Kattintások a WhatsAppra:** a gombhoz már tartozik egy előre megírt szöveg („Jó napot! Láttam az oldalát…”). Minden üzenet, ami így kezdődik, onnan jött.
- **Látogatók:** a Netlify a kezelőfelületen mutat egy egyszerű látogatószámot. Ha többet szeretnél tudni (honnan jönnek, mit néznek meg), kérd az asszisztensedet: „tedd rá a Google Analyticset vagy a Clarityt az oldalra”. Végigvezet a fiók létrehozásán, és beilleszti a szükséges kódrészletet. Ilyenkor az oldalon jelezni kell, hogy sütiket használsz, mert a GDPR előírja.
