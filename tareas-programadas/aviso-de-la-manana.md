# Úkol · Ranní upozornění

- **Kdy:** od pondělí do pátku v 7:30 (nebo půl hodiny předtím, než začínáte).
- **Kde funguje nejlépe:** aplikace Claude v počítači, jako naplánovaný úkol v této složce (potřebuje složku, takže to není úkol v cloudu). Pokud chcete, aby běžel i s vypnutým počítačem, viz varianta 3.
- **Co nikdy nedělá:** neodesílá, nemaže a neplatí. Zprávu nechá v `trabajos/` a pokud to nastavíte, pošle krátké upozornění na Telegram.

## Varianta 1 · Vyzkoušejte ho ručně (tohle udělejte nejdřív)

U svého asistenta, uvnitř složky:

```
Jak na tom jsme?
```

Použije Skill `manana`. Pokud je výsledek tři dny po sobě užitečný, naplánujte ho.

## Varianta 2 · Ať běží sám ve vašem počítači (doporučeno)

V aplikaci Claude: karta **Code**, otevřete tuto složku a v nabídce **Scheduled** klikněte na **New task** > **Set up manually**. V pokročilých volbách nastavte, ať běží **jen v tomto počítači** (tak vidí vaši složku). Vložte tento pokyn:

```
Od pondělí do pátku v 7:30 udělej tohle: použij Skill manana. Spusť python herramientas/aviso_manana.py (na Macu python3), přidej nezodpovězené e-maily a dnešní kalendář, pokud mám konektory, ulož zprávu do trabajos/ a 3 nejnaléhavější koncepty nech v trabajos/borradores/. Nic neodesílej, nic nemaž a neměň kalendář. Pokud je nastavený bot na upozornění, na konci spusť python herramientas/aviso_manana.py --telegram.
```

Počítač musí být v tu hodinu zapnutý (nebo probuzený). Poprvé klikněte na **Run now** a přečtěte si výsledek.

## Varianta 3 · S vypnutým počítačem (pokud to váš tarif dovoluje)

Naplánované úkoly Claude Code v cloudu (`/schedule` v terminálu nebo claude.ai/code/routines) běží bez vašeho počítače, ale pracují na kopii vašeho repozitáře na GitHubu a nevidí `clientes-privado/` (ta se nenahrává). Hodí se na část s e-maily a kalendářem přes konektory, ne na vaše platby a sledování zákazníků. Pokud chcete obojí s vypnutým počítačem, alternativou je nechat zapnutý malý počítač nebo použít variantu 2 na takovém, který běží pořád.

## Varianta 4 · Jen upozornění, bez Clauda

Pokud chcete jen počty plateb, zákazníků ke sledování a úkolů, AI nepotřebujete: plánovač úloh vašeho operačního systému může každé ráno spouštět `python herramientas/aviso_manana.py --telegram`. Požádejte asistenta, ať vás provede vytvořením té úlohy ve vašem počítači (Windows: Plánovač úloh; Mac: úloha „launchd“ nebo připomínka přes Zkratky). Jen čte a nic nestojí.

## Než ho necháte běžet samotného

1. Jednou ho spusťte ručně a zkontrolujte výsledek.
2. Pokud něco chybí, doplňte to do `clientes-privado/` (platby, sledování, úkoly): upozornění ukazuje jen to, co je tam napsané.
3. První týden si přečtěte každý výsledek.
