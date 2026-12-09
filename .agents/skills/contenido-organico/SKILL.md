---
name: contenido-organico
description: Prepara i post social dell'attività (immagini da salvare, caroselli, video brevi, stati di WhatsApp) e li fa valutare da chi non li ha fatti, con un'asticella fissa di 3 filtri e 5 criteri da 0 a 2; un contenuto esce con 7 o più e nessuno 0. Usala quando dicono «fai i contenuti di questa settimana», «un carosello su X», «un'immagine da salvare», «passa l'asticella?», «dai un voto a questo contenuto», «il post organico di oggi». Propone; pubblica il titolare. Prima la qualità, poi la frequenza.
---

# Contenuti organici con l'asticella

«Non vogliamo fare contenuti tanto per farli, e che vengano male.» Ogni settimana si prepara quello che esce, e passa solo quello che arriva all'asticella. Se non c'è un contenuto buono, quel giorno non si pubblica niente e si annota il motivo.

## Come si usa

- «fai i contenuti di questa settimana» → la griglia di `plantillas/contenido-semanal.md` con i testi completi, in `trabajos/contenido/semana-<fecha>.md`.
- «un carosello / un'immagine / un video su X» → un contenuto, con il voto.
- «dai un voto a questo contenuto» → l'asticella, dall'`auditor-de-contenido`.
- «com'è andato» → la misurazione (§6).

## Non si discute

- Pubblica il titolare (o il suo strumento di programmazione), con il contenuto e i testi pronti. Questa Skill non pubblica.
- Le domande dei clienti si usano come idee, mai con nome, faccia o schermata di chi ha scritto.
- Un solo registro, quello della scheda.
- Mai il prezzo, salvo che la scheda lo segni come «fisso» e il titolare lo chieda.
- Niente di quello che la professione vieta (consigli medici, legali o finanziari come se fossero una consulenza): quello che si insegna porta la sua avvertenza quando serve.
- Quello che è pubblicato non si rifà, non si ricarica e non si cancella.
- L'asticella non si abbassa mai per mantenere il ritmo.

## Prima di iniziare

- `contexto/ficha-del-negocio.md`, `contexto/voz.md`, `contexto/negocio.md` (a chi parli).
- Quello che ha già funzionato: i tuoi contenuti con più salvataggi o condivisioni (chiedilo al titolare o leggi `trabajos/contenido/registro.csv`), le domande che tornano su WhatsApp (senza nomi), un lavoro finito mostrato con permesso.
- L'orologio: l'ora in cui il tuo pubblico è connesso (su Instagram, Insights > Pubblico). Se non lo sai, tra le 19 e le 22.

## La settimana, passo dopo passo

1. **Pianificare:** 3 contenuti che insegnano o mostrano, 1 che vende con delicatezza (un servizio, con il pulsante «scrivimi»). Meno, se non c'è materiale buono.
2. **Idea con una prova:** ogni contenuto nasce da qualcosa che è successo: una domanda ripetuta, un prima e dopo, un errore che vedi spesso, un cambiamento del mese (prezzi, stagione, una norma). Senza prova, niente contenuto.
3. **Copione e testi** con la voce del marchio: testo del post, testo alternativo per ogni immagine (per chi non può vederla), fino a 5 hashtag sul tema. Video: il modello di `viralidad`, il copione di `guiones-y-copys`.
4. **Produrre:** immagini singole e caroselli con uno strumento di grafica semplice (il tuo assistente ti dà il testo per slide e la palette di colori); prima le tue foto, poi quelle generate; se generi un'immagine, guardala a grandezza piena prima di usarla.
5. **Revisione:** l'`auditor-de-contenido` dà il voto con l'asticella qui sotto, una riga di motivo per criterio. Chi l'ha fatto non lo valuta mai.
6. **Proporre:** quello che passa, con il suo voto, l'orario di pubblicazione e i testi da incollare. Quello che non passa si annota con il motivo e non esce.
7. **Pubblicare:** il titolare, all'orario di pubblicazione.

## L'asticella della qualità

**Filtri (se uno non passa, non esce, anche con 7 punti):**
- **A · Originale:** fatto da noi per questo account. Niente di altri così com'è (foto di archivio o clip altrui), niente filigrane, non ripetuto da un altro account.
- **B · Le tue regole:** quelle di «Non si discute»; quello che è fatto con l'IA, dichiarato; salute, soldi e temi legali con avvertenza; niente dati dei clienti.
- **C · Niente scorciatoie:** niente «commenta X e te lo mando», «tagga un amico», concorsi (una domanda sincera va bene). Un titolo che mantiene quello che promette. Niente numeri inventati: quello che insegna, verificato. «Link in bio» solo se la bio ha un link.

**Punti, da 0 a 2:**
- **Gancio:** la prima slide o il primo secondo ferma il pollice e si capisce da solo. 0 se inizia con un logo o una presentazione.
- **Valore:** qualcuno del pubblico lo salverebbe o lo manderebbe a un altro. 2 se insegna qualcosa di concreto che l'account non ha detto negli ultimi 14 giorni.
- **Prova:** nasce da qualcosa che ha già funzionato. Tuo e recente, 2; da fuori, 1; un'idea buttata lì, 0.
- **Adattamento:** parla al pubblico della scheda, con lo stile dell'account e un passo leggero (seguire, salvare, scrivere). 0 se è una pubblicità travestita.
- **Finitura:** nitido, senza errori di ortografia, testo leggibile sul telefono, inquadrature dei video di massimo 2 s, audio uniforme.

**Esce con i 3 filtri e 7 o più, senza nessuno 0.** Con 7 o 8, esce; con 9 o 10, il formato è candidato a ripetersi.

## Il revisore (prompt base per il subagente)

> Sei il revisore dei contenuti di [marchio]. Non hai fatto tu questo contenuto. Con «L'asticella della qualità» di `.claude/skills/contenido-organico/SKILL.md`: (1) di' se passa ogni filtro A, B e C, con il motivo in una riga; (2) dai un voto da 0 a 2 a Gancio, Valore, Prova, Adattamento e Finitura, con una riga ciascuno; (3) totale, verdetto (esce / non esce) e la correzione concreta che lo alzerebbe. Niente ammorbidimenti: se un criterio è 0, è 0.

Uscita: `contenuto · filtri A/B/C · G/V/P/A/F · totale · verdetto · correzione`. Si salva in `trabajos/contenido/registro.csv` (data, social, formato, tema, voto, uscito sì/no, risultato a 72 h).

## Ritmo

- Fino a 1 contenuto al giorno per account. Per iniziare: 3 a settimana.
- Due settimane per salire e due per scendere: se per 2 settimane di fila metà o più di quello che hai pubblicato ha superato la tua mediana, passa a ogni giorno; se per 2 settimane di fila è rimasto sotto, scendi a 2 a settimana.
- **Ricarica:** due settimane senza niente che passi l'asticella → una settimana senza produrre: guardi solo quello che funziona (tuo e degli account che ammiri) e raccogli materiale.

## Cosa va in ogni tipo

- **Immagine da salvare:** una mappa, un elenco, una formula; 1080×1350; titolo in alto, da 5 a 7 voci, logo piccolo.
- **Carosello:** da 5 a 10 slide 4:5; la prima è il gancio, l'ultima è il passo leggero.
- **Video breve:** da 15 a 45 s, il modello di `viralidad`, sempre con i sottotitoli.
- **Stati di WhatsApp:** il formato più economico e quello che i tuoi clienti vedono di più: una foto di un lavoro, una domanda frequente con la risposta, orari speciali.

## Misurazione

- Schermate delle metriche a 24 h e a 72 h. Decide quella delle 72 h.
- La tua asticella è la mediana dei tuoi contenuti del mese prima, fissata il giorno 1.
- Foto e caroselli vincono se superano la mediana in 2 su 4: condivisioni per copertura, salvataggi per copertura, visite al profilo, follower guadagnati. I video, in 2 su 3: condivisioni, salvataggi, tempo medio di visione.
- Un formato che vince 3 volte diventa un tuo modello. Uno che perde 3 volte di fila si archivia.
- Ogni mese, con 10 contenuti o più, ricalibra: se i 7 rendono come i 9, cambia il peso del criterio che non predice.
