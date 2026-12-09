---
name: evaluar-landing
description: Zkontroluje prodejní stránku tak, jak by to udělal někdo, kdo ji nepsal, podle pevného seznamu, a vrátí PROŠLO nebo NEPROŠLO s opravami. Použij ho, když někdo řekne „ohodnoť landing“, „zkontroluj mi stránku“, „je připravená ke zveřejnění?“, „zkontroluj landing pro reklamu“, „pusť na ni kontrolora“, před zveřejněním každé nové nebo změněné stránky a před placením reklamy, která na ni posílá návštěvníky. Spouští ho subagent revisor-de-landing nebo nový chat; nikdy ten, kdo ji psal.
---

# Hodnotitel prodejní stránky

**Kdo píše, nemůže hodnotit, co napsal.** Tento Skill spouští někdo jiný: subagent `revisor-de-landing`, nebo jiná konverzace. Dostane jen tři věci: HTML (nebo zveřejněnou adresu), kartu firmy a tento seznam. Nedostane konverzaci, ve které stránka vznikla.

Hodnotitel **neopravuje:** měří, dívá se a vrací zprávu. Opravy dělá ten, kdo psal, a celá nová verze se hodnotí znovu.

## Krok 1 · Strojové brány

```
python herramientas/revisar_landing.py <archivo.html> --ficha contexto/ficha-del-negocio.md
```

Když napíše NEPROŠLO, verdikt už je NEPROŠLO: vypiš jeho body a i tak pokračuj krokem 2, aby se všechno vrátilo najednou.

## Krok 2 · Pevné brány (když jedna neprojde, NEPROŠLO)

| Kód | Co kontroluje |
|---|---|
| E1 | **Konkrétní slib v nadpisu:** říká, čeho zákazník dosáhne, pro koho to je a (pokud to jde) za jak dlouho. „Komplexní řešení“ neprojde |
| E2 | **Nic vymyšleného, co se dá ověřit:** reference, počty zákazníků, roky, loga, ocenění, „známe z…“. Pokud nemá skutečný zdroj, pryč s tím |
| E3 | **Jen ceny z karty,** a to, co stránka slibuje, že je v ceně, je to, co služba opravdu zahrnuje |
| E4 | **Jeden styl oslovení** (vykání, nebo tykání) od začátku do konce, i v `<title>` a v předvyplněném textu pro WhatsApp |
| E5 | **Žádná vymyšlená naléhavost ani nedostatek:** odpočty, „zbývají poslední 3“, „jen dnes“ |
| E6 | **Jedna výzva k akci,** opakovaná, která vede na WhatsApp (nebo do rezervačního kalendáře) a funguje |
| E7 | **Záruka se opravdu dodržuje** a je napsaná stejně jako na kartě |
| E8 | **Žádný slib, který zákon nebo reklamní platformy odmítají:** zaručené výsledky u zdraví, peněz, těla; tvrzení o osobní situaci čtenáře („váš dluh“, „vaše bolest“); srovnání s konkurencí, kterou jmenuje |
| E9 | **Žádné údaje třetích osob:** celá jména zákazníků bez svolení, fotky lidí bez svolení (GDPR) |
| E10 | **Dobře se čte v telefonu:** nadpisy, které se divně nelámou, tlačítka, která se vejdou, text 16 px a víc (zkontroluj při šířce 390 px, pokud můžeš udělat snímek obrazovky) |

## Krok 3 · Měkká kritéria (hlásí se, nezastavují)

- B1 První obrazovka dává smysl do 3 vteřin bez posouvání.
- B2 Problém je popsaný slovy zákazníka, ne odborníka.
- B3 3 kroky jsou činnosti, ne přídavná jména.
- B4 Je tam sociální důkaz nebo závazek, který ho poctivě nahrazuje.
- B5 Časté dotazy odpovídají na skutečné námitky (cena, čas, co když to nefunguje, kde).
- B6 V každém bloku je jedna myšlenka a žádný blok nemá přes 120 slov.
- B7 V patičce je jméno, město a kontakt.

## Krok 4 · Verdikt

```
Landing · [název] · [datum]
VERDIKT: PROŠLO / NEPROŠLO
Strojová kontrola: PROŠLO / NEPROŠLO (N bodů)
Pevné brány: 10/10 (nebo které neprošly, s kódem a jedním řádkem)
Měkká kritéria: B1 až B7 zelené (nebo které a proč)
Opravit před zveřejněním:
1. E3: „od 4 500 Kč“ v B5 není na kartě
2. ...
Návrhy (nezastavují):
1. B2: ...
```

Zveřejňuje se (nebo propaguje reklamou) jen s PROŠLO. Pokud neprochází věc, o které majitel výslovně rozhodl („cenu tam chci i tak“), zapíše se jako jeho rozhodnutí do `decisiones/registro.md` a zveřejní se.

## Pro reklamu (když někdo požádá „zkontroluj ji pro reklamu“)

Přidej: E8 se kontroluje důkladně (platformy odmítají sliby o zdraví, penězích a osobních vlastnostech); stránka se načítá rychle (žádné obrázky přes 300 KB); co říká reklama, říká i stránka na první obrazovce; a tlačítko WhatsApp má předvyplněný text, abyste věděli, že lidé přišli z reklamy.
