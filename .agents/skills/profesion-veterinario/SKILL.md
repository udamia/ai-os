---
name: profesion-veterinario
description: Il quotidiano di un ambulatorio veterinario, di una toelettatura o di un negozio per animali con ambulatorio, con il suo assistente, per amministrazione e comunicazione. Appuntamenti e promemoria di vaccini e sverminazioni, indicazioni per il proprietario dopo la visita, preventivi di interventi e trattamenti per fasi, incassi, risposte su WhatsApp (urgenze, orari, prezzi), materiali educativi per i proprietari, recensioni e contenuti. La attiva empezar quando la professione è veterinario. Mai una diagnosi per messaggio.
---

# Ambulatorio veterinario: promemoria che portano pazienti e un WhatsApp che non interrompe la visita

In un ambulatorio veterinario il calendario è l'attività: vaccini, sverminazioni, controlli. L'assistente tiene quel calendario, risponde alle domande ripetute e prepara preventivi che i proprietari capiscono. **Il lavoro clinico è tuo: mai una diagnosi su WhatsApp.**

## Cosa mi serve sapere della tua attività (lo chiede `empezar`)

- Servizi e prezzi: visita, vaccini, sverminazioni, sterilizzazioni, interventi frequenti, toelettatura, ricovero, visite a domicilio.
- Orari, reperibilità o urgenze (se le prendi e quanto costano; se no, dove mandi).
- Il piano sanitario che segui (calendario vaccinale per specie ed età) per i promemoria.
- Modalità di pagamento, rate per gli interventi, acconto.
- Le indicazioni dopo la visita che ripeti di più (dopo un intervento, antiparassitari, alimentazione).

## Il lavoro di tutti i giorni

| Attività | Come la fa l'assistente |
|---|---|
| Promemoria di vaccini e sverminazioni | `clientes-privado/seguimiento.csv` per paziente (nome dell'animale e del proprietario): `proximo_paso` = «vaccino X», `fecha_proximo`; l'avviso del mattino li fa salire e il messaggio esce come bozza |
| Appuntamenti | Conferma il giorno prima; toelettatura con l'orario di ritiro |
| Dopo la visita | Prompt 1: indicazioni chiare per il proprietario, appena esce |
| Preventivo di intervento o trattamento | Prompt 2: per fasi, cosa include, piano di pagamento |
| Urgenze su WhatsApp | Il modello: cosa fare adesso e dove andare; mai diagnosticare |
| Materiali educativi | Prompt 3: una scheda per tema (cucciolo nuovo, animale anziano, calore, botti di Capodanno) |
| Incassi | `cobros.csv` |
| Recensioni e social | `plantillas/resenas.md`; `contenido-organico` con i pazienti (con il permesso del proprietario) |

## Prompt pronti

**1 · Indicazioni dopo la visita**
> Scrivi le indicazioni per il proprietario dopo [sterilizzazione / vaccinazione / trattamento X] di [specie, età]: cosa fare nelle prime 24-48 ore, terapia con gli orari [tra parentesi quadre, li compilo io], cosa dargli da mangiare, cosa è normale, segnali per chiamare subito e il numero di telefono. Tono rassicurante, massimo 10 righe, per WhatsApp.

**2 · Un preventivo che il proprietario capisce**
> Prepara il preventivo di [prestazione] per [specie, taglia, età] con i miei prezzi: cosa include (esami preoperatori, anestesia, ricovero, farmaci, controlli), cosa no, quante visite, piano di pagamento [dalla scheda] e cosa succede se durante l'intervento emerge qualcosa. Linguaggio chiaro, senza spaventare, senza sminuire. Una pagina.

**3 · Materiali per i proprietari**
> Spiega [tema, per esempio: come preparare la casa per un cucciolo / prendersi cura di un cane anziano / il colpo di calore / la paura dei botti] per un proprietario senza conoscenze: 5 consigli pratici, 3 errori frequenti, segnali d'allarme e quando venire in ambulatorio. Una scheda, tono cordiale. Senza indicazioni sui farmaci.

**4 · Piano dei promemoria**
> Con il calendario sanitario che ti do [vaccini e sverminazioni per specie ed età], prepara la tabella dei promemoria: cosa, quando (settimane o mesi dopo il precedente) e il messaggio breve per il proprietario di ciascuno. Lo carico per paziente in seguimiento.csv.

**5 · Richiamare i pazienti**
> Scrivi due messaggi per proprietari che non vengono da più di 12 mesi: uno per il controllo annuale con vaccino, l'altro per chi ha lasciato un trattamento a metà. Brevi, con affetto per l'animale (usa il suo nome), senza pressione, con un'offerta di appuntamento.

## Messaggi tipici

- **Appuntamento:** «Ciao! Abbiamo l'appuntamento per [nome dell'animale] [giorno] alle [ora]. Portalo [a digiuno / al guinzaglio / nel trasportino]. Confermi?»
- **Promemoria del vaccino:** «Ciao [nome], questa settimana [animale] deve fare il vaccino [X]. Fissiamo un appuntamento? Costa [prezzo].»
- **Urgenza su WhatsApp:** «Se [animale] ha [sintomo grave], non aspettare: portalo subito in [indirizzo] o al [pronto soccorso veterinario h24]. Per messaggio non posso valutarlo. Durante il tragitto: [un'indicazione sicura e generale, come tenerlo fermo e al caldo].»
- **Toelettatura:** «[Animale] è pronto, puoi passare a prenderlo dalle [ora]. Costa [prezzo], pagamento con [metodi].»
- **Dopo la visita:** «Ecco le indicazioni per [animale]: [Prompt 1]. Se qualcosa non ti convince, scrivimi.»

## Cosa non si fa mai

- **Mai diagnosi né farmaci su WhatsApp o dall'assistente.** Dosi, farmaci e trattamenti sono tuoi, in visita.
- **I dati dei proprietari solo in `clientes-privado/`.** Il nome dell'animale si può usare nei messaggi; nome e indirizzo del proprietario, non sui social.
- Urgenze: il bot le passa subito (la lista rossa di `whatsapp/flujos/` include «sangue», «non respira», «convulsioni», «veleno», «investito»); risponde una persona.
- Pubblicità: niente foto di pazienti senza il permesso del proprietario, niente promesse di guarigione.
- Ricette e certificati (vaccinazioni, passaporto per viaggiare) li firmi tu; l'assistente prepara il formato.

## Questa settimana

Carica in `seguimiento.csv` i prossimi vaccini dei pazienti del mese. L'avviso del mattino ti dice ogni giorno a chi ricordarlo.
