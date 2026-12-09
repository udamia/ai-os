# Zveřejněte svou stránku zdarma

Tři cesty. Všechny jsou pro stránku, jako je ta vaše, zdarma a všechny se zámkem (https). Ověřeno 30. 11. 2026; pokud se nějaké tlačítko přejmenovalo, hledejte to nejpodobnější.

## Varianta 1 · Netlify Drop (nejjednodušší, 1 minuta)

1. V počítači dejte stránku do samostatné složky a soubor pojmenujte **`index.html`** (tak ji váš asistent nechává v `trabajos/landing/`).
2. Jděte na **app.netlify.com/drop**.
3. **Přetáhněte celou složku** do čárkované plochy. Hotovo: dostanete adresu jako `podivny-nazev-123.netlify.app`. Vyzkoušejte ji v telefonu.
4. Aby se nesmazala a mohli jste ji přejmenovat: **založte si účet** (e-mailem nebo přes Google), až vám to nabídne. V **Site configuration > Change site name** jí dejte vlastní název: `vasefirma.netlify.app`.
5. **Aktualizace stránky:** v přehledu webu, karta **Deploys**, přetáhněte složku znovu.

Pokud na web dlouho nesáhnete, Netlify ho může pozastavit: jdete do přehledu a znovu ho zapnete. U fungující firmy se to nestává.

## Varianta 2 · GitHub Pages (pokud už GitHub používáte pro svůj mozek)

Výhoda: váš asistent ji může aktualizovat sám, commitem.

1. Na GitHubu vytvořte nový **veřejný** repozitář s názvem `mi-pagina` (stránka je stejně veřejná; váš mozek zůstává soukromý v jiném repozitáři).
2. Nahrajte `index.html` (tlačítko **Add file > Upload files**) nebo požádejte asistenta, ať to udělá ze složky `trabajos/landing/`.
3. V repozitáři: **Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save**.
4. Za minutu nebo dvě je stránka na `https://vase-uzivatelske-jmeno.github.io/mi-pagina/`.

Každá změna v `index.html` se zveřejní sama.

## Varianta 3 · Vercel nebo Cloudflare Pages (pokud vám pomáhá někdo technický)

Fungují tak, že se připojí repozitář na GitHubu z varianty 2. Jsou výborné, ale potřebují pár kroků navíc a Vercel bere jakoukoli stránku firmy jako „komerční použití“ (může chtít placený tarif). Na začátek stačí varianta 1 nebo 2.

## Vlastní doména (vasefirma.cz)

1. Kupte si doménu, kde chcete (pro `.cz` jsou tu české registrátory jako Wedos, Forpsi nebo Active24). Stojí pár stovek korun ročně.
2. V Netlify: **Domain management > Add a domain**. Ukáže vám, jaké dva záznamy DNS přidat tam, kde jste doménu koupili (skoro vždycky záznam `A` a `CNAME` pro `www`). V GitHub Pages: **Settings > Pages > Custom domain** a záznamy, které ukáže.
3. Vložte ty záznamy do administrace domény (hledejte „DNS“ nebo „Zóna DNS“). Začne to fungovat za pár minut až za den.
4. Zapněte zámek (**HTTPS**): v Netlify je automatický; v GitHub Pages zaškrtněte **Enforce HTTPS**, až se objeví.

Požádejte asistenta „proveď mě připojením domény v [Netlify / GitHub Pages]“: řekne vám, jaký záznam patří do kterého pole, podle toho, co mu z obrazovky popíšete. Nikdy mu nedávejte heslo ke svému registrátorovi domény.

## Před zveřejněním vždycky

```
python herramientas/revisar_landing.py trabajos/landing/index.html
```

(Na Macu `python3`.) Musí napsat **PROŠLO**. Když napíše NEPROŠLO, seznam vám řekne, co opravit (nevyplněné pole, tlačítko bez cíle, špatně napsaný odkaz na WhatsApp). A `revisor-de-landing` se na ni podívá lidskýma očima, než ji poprvé někomu pošlete.

## Měření (nepovinné, zdarma)

- **Kliknutí na WhatsApp:** tlačítko už nese předvyplněný text („Dobrý den, viděl/a jsem vaši stránku…“): každá zpráva, která takhle začíná, přišla odtamtud.
- **Návštěvy:** Netlify ukazuje v přehledu základní počet. Pokud chcete víc (odkud přicházejí, na co se dívají), požádejte asistenta „přidej na landing Google Analytics nebo Clarity“: provede vás založením účtu a vloží kód. V Česku (a v celé EU) potřebujete na analytické cookies souhlas návštěvníka: požádejte asistenta, ať přidá cookie lištu.
