---
name: tapas-y-mockups
description: Obálky návodů, bonusů a digitálních produktů, čtvercový mockup produktu nebo balíčku, infografika „všechno, co uvnitř dostanete“ a obálka v jiném jazyce, vytvořené nástrojem na obrázky s AI ze schváleného stylu, nejdřív jeden vzorek a s očíslovaným přehledovým listem ke schválení. Použij ho, když někdo řekne „udělej obálku“, „mockup balíčku“, „předělej mockupy ve stejném stylu“, „obrázek se vším, co je uvnitř“, „přelož obálku do [jazyk]“.
---

# Obálky a mockupy

Obálka prodává dřív, než si kdo přečte jediný řádek. Tento Skill vychází ze schváleného stylu a staví z něj celou rodinu (bonusy, balíček, infografika, jazyky), nejdřív vzorek a pak očíslovaný list, aby se dalo schválit všechno najednou.

## Krok 0 · Přečti, co už existuje

- Schválený styl: `trabajos/<producto>/marca/estilo.txt` (paleta, písma, mockup, logo, co je zakázané). Pokud neexistuje, nejdřív ho sestav (níže „Soubor se stylem“).
- Hlavní obálka, skutečné logo a pokud jde o e-shop, který už prodává, živé mockupy jako vzor.
- **Změř, než se začneš ptát,** pokud obrázek jde na místo, které už je postavené: v jaké velikosti se zobrazuje, jaká paleta ho obklopuje, kam padne při posouvání v telefonu. Bez toho se ptáš na základě odhadu.

## Soubor se stylem (jednou na produkt)

`marca/estilo.txt`: formát mockupu (čtverec 1:1 s knihou na výšku, celou a se vzduchem kolem), paleta (3 barvy s kódy), písma (jedno na nadpisy, jedno na text), práce s logem (skutečný obrázek v příloze a popsaný slovy, protože AI si vymýšlí písmena, když vidí jen obrázek), opakující se vizuální prvek a co je zakázané: bílé kartičky s ikonami („vypadá to jako od AI“), „bestseller“, čísla, ceny, loga jiných značek, rozpoznatelné tváře, vodoznaky, bankovky a znaky peněz, pokud je tématem peníze.

Sestavuje se na zastávce P3 v `ebook-de-cero`: jeden obrázek se 3 možnostmi A, B, C a jedním řádkem ke každé. Vybere se jedna. **Každý další obrázek vychází z toho souboru**, i když vzniká v jiném chatu nebo jiný den.

## Krok 1 · Požadavek na každý kus

Každý požadavek na nástroj na obrázky obsahuje v tomto pořadí:

1. **Formát:** „JEDEN čtvercový obrázek 1:1“, s obdélníkovou knihou na výšku (A4), celou a se vzduchem kolem. Nikdy koláž. „Neptej se.“
2. **Rodina:** referenční obrázek = hlavní obálka. „Udělej JINOU knihu ze STEJNÉ edice“: stejný mockup, písma, hierarchie, logo a hřbet; změň velké slovo, podtitul, paletu a vizuální prvek, **zřetelně odlišný** od hlavní.
3. **Přesné texty, písmeno po písmenu,** v jazyce a stylu oslovení trhu. Téma nebo cíl je největší prvek a dá se přečíst i na miniatuře v telefonu.
4. **Skutečné logo** jako obrázek a popsané slovy.
5. **Co je zakázané** podle souboru se stylem.

**Každá možnost vychází ze skutečného vzoru** (obálky, která ve vašem oboru prodává): přebírá se struktura a mechanika, nikdy její značka, logo ani obrázky.

## Krok 2 · Nejdřív jeden vzorek (🛑)

- Udělej **jednu** obálku, zkontroluj ji a pošli ji samotnou. S OK zbytek bez zastavování.
- Pokud se nelíbí, předělej návrh **v rámci schváleného stylu**, styl neměň.
- Pokud jsou pochybnosti o návrhu, 3 možnosti na jednom listu. Nikdy méně než 3, když se chce srovnání.

## Krok 3 · Mockupy balíčku a infografika

- **Balíček:** skutečné obálky jako referenční obrázky. Pokud nástroj obálky deformuje nebo si je vymýšlí, bezpečná cesta je chtít po něm jen prázdnou scénu (studio, stůl) a skutečné obálky vložit skriptem na obrázky (PIL/Pillow). Střídmé pozadí; žádný neon.
- **„Všechno, co uvnitř dostanete“:** čtverec, světlé pozadí; nahoře „TOHLE VŠECHNO UVNITŘ DOSTANETE“ (UVNITŘ obrovsky); hlavní produkt na podstavci; očíslované kartičky bonusů s malým náhledem; pruh ikon dole. **Číslo vpředu je celková hodnota balíčku**, včetně bonusů. Žádná vymyšlená čísla typu „2 500+ zákazníků“. Reference jen skutečné nebo označené.

## Krok 4 · Obálka v jiném jazyce

- Nejdřív ověř, jestli už není hotová.
- **Dej nástroji celou obálku s přesnými texty v tom jazyce a ať ji udělá v druhém jazyce.** Žádné textové záplaty přes obrázek.
- Předělává se kvůli skutečným chybám (špatně napsané slovo, zdvojená písmena, špatné logo), **ne kvůli jedné čárce nebo háčku**. Oprava: vygenerovaná obálka jako vzor a požadavek opravit jen to slovo. U češtiny pozor na háčky a čárky: nástroje je občas vynechávají nebo pletou (ě, ř, ů), zkontrolujte každé slovo.
- Místní detaily se přizpůsobí (nástroj, který tam neexistuje, se nahradí tím, který existuje).

## Krok 5 · Kontrola písmeno po písmenu

- Každý kus v plné velikosti: název, podtitul, hřbet, logo, odlesky (tam se objevuje přízračný text).
- **Kontrola miniatury v šířce 384 px:** jako první se čte téma; celý text se posuzuje tam, ne na monitoru.
- **Rozlišení:** aspoň dvojnásobek šířky, ve které se bude zobrazovat (telefony mají jemné displeje). Karta produktu zobrazená v 300 px potřebuje 600 px a víc.
- Paleta v rámci barevných rodin stylu; ve vážných oborech méně syté akcenty.
- Typické chyby: prsty navíc, zdeformovaný text, vymyšlená písmena v logu, vymyšlené obálky v mockupu, rozpoznatelné tváře.
- **Obálky se nikdy neopravují ručně:** když jedna neprojde, požádej znovu o celou. Jediná výjimka: odstranit patičku, kterou nástroj někdy přidá, přemalováním toho rohu barvou pozadí.
- Nic nehotového se neposílá.

## Krok 6 · Přehledový list a schválení (🛑)

Očíslovaný list se všemi kusy (skript na obrázky ho sestaví za minutu), se vzorem vedle, pokud jde o stejnou rodinu. Majitel odpoví číslem: „OK“, „předělej 3 a 5“.

## Krok 7 · Uložit a nahrát

- Schválené: do `trabajos/<producto>/productos/` **s popisným názvem** („mockup balicek.png“, „bonus 2 - sablony.png“), nikdy s názvem, který dá nástroj (prozrazuje, v čem to vzniklo). Co se zamítne, jde do `descartados/`.
- Nahrání do e-shopu, který už prodává: s výslovným pokynem, jeden po druhém, jen obrázek (na název, cenu a soubor se nesahá), a zvenku ověřit, že se zobrazuje ten nový.

## Kontrolní seznam

- [ ] Vychází ze schváleného stylu; stejná rodina a zároveň odlišný.
- [ ] 1:1 s knihou na výšku, celou a se vzduchem kolem.
- [ ] Přesné texty, v jazyce a stylu oslovení trhu, s háčky a čárkami na místě.
- [ ] Téma nebo cíl jako největší prvek, čitelný v 384 px.
- [ ] Rozlišení 2× šířka zobrazení.
- [ ] Každý obrázek otevřený a prohlédnutý, než se řekne, že je hotový.
- [ ] Skutečné logo, žádná vymyšlená písmena.
- [ ] Žádná cena, žádný „bestseller“, žádná vymyšlená čísla, žádné kartičky s ikonami, žádná loga jiných značek ani rozpoznatelné tváře.
- [ ] Žádná obálka opravená ručně.
- [ ] Infografika s celkovou hodnotou balíčku.
- [ ] Popisný název při ukládání.
