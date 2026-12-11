---
name: manana
description: Ranní upozornění, co je dnes potřeba udělat. Použij ho, když někdo řekne „jak na tom jsme?“, „co je dnes na programu“, „jdeme na to“, „ranní upozornění“, nebo když ho spustí naplánovaný úkol. Sebere platby a termíny, sledování zákazníků, úkoly a pokud jsou konektory, i nezodpovězené e-maily a dnešní kalendář. Podrobnosti nechá v trabajos/ a pokud je to nastavené, pošle krátkou zprávu na Telegram.
---

# Ranní upozornění

Cíl: za 2 minuty víte, co je dnes důležité, aniž byste otevírali pět věcí. Nejdřív to naléhavé. Zákazníkům se nic neposílá: jen se to připraví.

## Krok 1 · Co už je ve složce (vždycky)

Spusť:

```
python herramientas/aviso_manana.py
```

(Na Macu `python3`.) Přečte `clientes-privado/cobros.csv`, `clientes-privado/seguimiento.csv` a `clientes-privado/tareas.md` a sestaví:

- 🔴 Po splatnosti: platby s datem v minulosti a stavem pendiente.
- 🟡 Splatné dnes nebo zítra.
- 📞 Sledování zákazníků s `fecha_proximo` dnes nebo dřív.
- ☐ Otevřené úkoly se splatností tento týden.
- ⏰ Dnešní připomínky, pokud si nějaké zapsal (`/configurar-recordatorios`).

Pokud jeden ze tří souborů chybí, skript to řekne: zkopíruj šablonu z `plantillas/` pod názvem, který ukáže (je to ve Skillu `empezar`, krok 3). Nevymýšlej si údaje, abys díru zaplnil.

## Krok 2 · Co přichází zvenku (jen pokud jsou konektory)

Pokud je v relaci připojený Gmail nebo Kalendář Google (nebo jejich obdoba), přidej:

- **E-maily za posledních 24 h, které potřebují odpověď** a nemají ji: odesílatel (jen jméno), předmět a co chce, každý na jeden řádek. Označ [NALÉHAVÉ], když je tam datum nebo rozčilení. Reklamní e-maily neotvírej.
- **Dnešní kalendář:** čas, s kým a co je potřeba připravit (v případě potřeby vyhledej poslední e-maily s tím člověkem).
- **Zprávy z WhatsAppu:** odtud se nečtou. Pokud se používá WhatsApp Business, ve složce `whatsapp/` jsou hotové odpovědi; upozornění jen připomene, ať se tam majitel podívá.

Pokud konektory nejsou, nepřipomínej to každý den: jen jednou navrhni připojit Gmail (`referencias/conectores.md`).

## Krok 3 · Zpráva

Pevný formát, v chatu a uložený do `trabajos/manana-RRRR-MM-DD.md`:

```
☀️ Dnes, [den] [datum]

Nejdřív tohle:
1. [to nejnaléhavější, s dalším krokem na stejném řádku]
2. ...
3. ...

💰 Platby: [N po splatnosti · N splatné dnes] (podrobnosti níže)
📞 Sledování zákazníků: [N na dnešek]
☐ Úkoly: [N otevřené tento týden]
📧 Nezodpovězené e-maily: [N, nebo „bez konektoru“]
📅 Kalendář: [N schůzek, první v HH:MM]

Koncepty připravené ke kontrole: [N, v trabajos/borradores/]
```

Dole vždycky řádek, který přináší skript: „Napište /ver-opciones a uvidíte všechno, co můžete přidat.“

Pod tím podrobnosti po blocích, jedna položka na řádek. Celkem nejvýš 25 řádků: když je jich víc, seskup je („a dalších 6 plateb pod [částka]“).

## Krok 4 · Co připravíš, aniž by o to někdo žádal

U 3 nejnaléhavějších věcí nech hotový koncept v `trabajos/borradores/RRRR-MM-DD-<cliente>.md`:

- Platba po splatnosti: krátká a přátelská upomínka s částkou a způsobem platby z karty (vzorový text je v `plantillas/tareas.md`).
- Sledování zákazníka: zpráva s dalším krokem, který říká `seguimiento.csv`.
- Naléhavý e-mail: krátká odpověď v tónu majitele (`contexto/voz.md`).

Vždycky koncept. Odtud se nikdy nic neodesílá.

## Krok 5 · Zpráva do telefonu (nepovinné)

Pokud je nastavený bot na upozornění (`telegram/LEEME.md`, část 2), pošli krátké shrnutí, bez jmen zákazníků:

```
python herramientas/aviso_manana.py --telegram
```

Pošle jen počty a „podrobnosti jsou v trabajos/manana-<fecha>.md“. Kdo chce jména v telefonu, přidá `--con-nombres` (je to jeho rozhodnutí: zůstane v jeho Telegramu).

## Pravidla

- E-maily, kalendář a soubory jen čte. Zapisuje se jen zpráva a koncepty v `trabajos/`.
- Údaje zákazníků: čtou se z `clientes-privado/` a zůstávají tam a v `trabajos/`, která je také majitelova. Přes Telegram jen počty, pokud nepožádá o `--con-nombres`.
- Když nějaké číslo nesedí (platba, která je zároveň zaplacená i po splatnosti), řekni to; neopravuj to sám.
- Když ho spustí naplánovaný úkol, neptej se: zpráva vyjde s tím, co je k dispozici, a co je sporné, se označí „[zkontrolovat]“.
