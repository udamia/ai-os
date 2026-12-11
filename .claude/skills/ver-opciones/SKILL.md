---
name: ver-opciones
description: Ukáže všechno, co se dá k tomuto druhému mozku přidat, v jednoduchých kartách s příkazem, a označí ✅ to, co uživatel už používá. Použij ho, když někdo napíše „/ver-opciones“, „ukaž možnosti“, „menu“ nebo „co dalšího s tím můžu dělat“. Také když chce nastavení bez lomítka („nastav WhatsApp“, „configurar-instagram“), abys mu řekl přesný příkaz.
---

# Možnosti

1. Spusť `python herramientas/opciones.py` (na Macu `python3`).
2. Ukaž karty celé a v tomto pořadí, s jejich emoji a s ✅ tam, kde je. Příkazy i s lomítkem na začátku.
3. Skonči jediným řádkem: „Máte je také v souboru `opciones.html` ve své složce: otevře se dvojklikem.“

Karty zůstanou na očích a uživatel sám rozhodne, kdy kterou použije. Neptej se, kterou chce, a nenavrhuj začít. Pokud žádná nemá ✅, prostě je ukaž a nekomentuj to.

Když není Python, přečti seznam `FICHAS` v `herramientas/opciones.py` a ukaž ho stejně.

Když nastavení skončí a nezůstane po něm stopa, kterou by program viděl (e-mail, agenti, asistenti, telefon, kopie, produkt, meta, expert), Skill, který ho udělal, přidá řádek do `contexto/mis-opciones.md`: `- [x] /configurar-correo`.

V Codexu se příkazy píšou s `$`: `$configurar-whatsapp`.

Když někdo chce nastavení bez lomítka, nezačínej sám od sebe: řekni mu jednou větou, co má napsat, například: „Napište `/configurar-whatsapp` a uděláme to spolu, krok za krokem“. Všechny tyto příkazy existují, i když je mezi svými Skilly nevidíš.
