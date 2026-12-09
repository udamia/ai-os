---
name: viralidad
description: Trova video virali su un tema, li smonta (gancio da 0 a 2 secondi, struttura, ritmo, testo a schermo, suono, finale e perché sono esplosi) e prepara la replica inquadratura per inquadratura con il tuo materiale, da pubblicare senza pagare. Usala quando dicono «fallo diventare virale», «trova video virali su X», «che formato sta funzionando», «perché è esploso questo», «smonta questo video», «replica questo virale», e prima di qualsiasi video per i social. Poi misura quello che si è pubblicato e quello che si impara torna nell'elenco degli schemi.
---

# Viralità: radar, smontaggio e replica

**Un video non diventa virale per il tema: diventa virale perché fa fare qualcosa** (guardarlo fino alla fine, riguardarlo, salvarlo, mandarlo a qualcuno, commentarlo). Questa Skill trova quelli che ci sono riusciti nel tuo tema, li smonta per capire perché e prepara il tuo con lo stesso modello e il tuo materiale. Il video di un altro non si copia mai: si copia la struttura.

## 1 · La richiesta

| Chiedono | Fai |
|---|---|
| «trova video virali su X», «che formato sta funzionando» | Radar (§2), schede (§3) e schemi (§4) |
| un link e «perché è esploso», «smontalo» | Smontaggio di quel video (§3) |
| «fallo diventare virale», «replica questo» | Replica inquadratura per inquadratura (§5) |
| «com'è andato quello che abbiamo pubblicato» | Misurazione (§6) |
| qualsiasi video nuovo per i social | Prima il modello: un virale con la sua scheda. Senza modello, niente produzione |

Prima di iniziare, in `trabajos/virales/<fecha>-<tema>/00-pedido.md`: l'account dove si pubblicherà, tema e lingue (la tua più l'inglese; i formati senza voce viaggiano), a cosa serve (organico, annunci), periodo (ultimi 12 mesi; quello più vecchio è un «classico»: modello, non tendenza).

## 2 · Radar: trovare i virali

**La regola d'oro: ordinare per quante volte la mediana dell'account ha fatto, non per visualizzazioni.** Un video con 400.000 visualizzazioni su un account che di solito ne fa 20.000 (20 volte) dice più di uno con 2 milioni su un account che ne fa sempre 2 milioni. Così si trovano i virali di chi insegna in camera, che nella classifica generale restano sepolti.

**Cosa conta come virale:** 10 volte la mediana dell'account o più, negli ultimi 12 mesi (da 5 a 10, «in crescita»). Nelle nicchie enormi la soglia sale a 1 milione; in quelle piccole vale la regola delle 10 volte.

**Come cercare senza programmare:**
- **YouTube Shorts:** nella barra di ricerca, il tema + «per principianti», «errori», «perché», «prima e dopo», «pov»; filtra per «più visti» dell'anno. Poi entra in ogni canale che compare due volte e guarda la sua scheda Shorts: lì si vede a occhio la mediana e quelli che la superano di molto.
- **Instagram Reels:** gli account del tema che sono già comparsi su YouTube o TikTok (quasi tutti pubblicano su tutti e tre). Nel profilo, i reel con l'icona di più visualizzazioni.
- **TikTok:** cerca il tema e filtra per «più piaciuti» dell'ultimo mese; guarda i profili.
- **Gli hashtag di tecnica** funzionano meglio di quelli del Paese («#potatura» più di «#giardinaggioitalia»). Prova altre lingue: i formati senza voce viaggiano.
- **Se hai strumenti:** `yt-dlp` scarica metadati e video pubblici (chiedi al tuo assistente di installarlo e usarlo); mai con il tuo account personale né con un accesso.

Durante il radar, dal tuo account non si commenta, non si pubblica e non si scarica mai niente. Quello che si scarica va in `ref/` ed **è solo per analizzare: non si ricarica mai**.

## 3 · Smontaggio: la scheda di ogni virale

1. Guardalo tre volte: una di fila, una senza audio, una fotogramma per fotogramma nei primi 3 secondi.
2. Trascrivilo (`transcribir-video`) se ha la voce; se no, il testo si legge dai fotogrammi.
3. La scheda, in `informe.md`, raggruppata per formato:

```
### <n> · <account> · «<titolo>»
- Link · piattaforma · data · lingua · follower
- Visualizzazioni · volte la mediana · mi piace · commenti (salvataggi e condivisioni se si vedono)
- Durata · numero di inquadrature (una ogni X s)
- Formato: <dall'elenco qui sotto>
- Gancio 0-2 s: cosa si vede · testo a schermo «…» · detto «…»
- Struttura: 1 … (0-2 s) · 2 … · 3 … (con i secondi)
- Testo a schermo: titolo fisso, sottotitoli (parole alla volta, colore, posizione)
- Suono: voce (chi, tono), musica, suono reale
- Finale: la chiusura e l'invito (domanda, «commenta X», seguire)
- Perché è esploso: una riga
- Assi: quale distorsione tocca · quale emozione · cosa dice e come · cosa trasmette · quale comportamento scatena (visione fino alla fine, rivedere, salvare, condividere, commentare)
- Da replicare: struttura, ritmo, tipo di gancio, suono
- Da non replicare: il suo materiale, la sua musica, il suo testo, qualsiasi cosa non vera
```

**Formati per classificare:** persona che insegna in camera · insegnante con storia e morale · selfie con un'opinione · risposta a un commento · narratore di curiosità · detective o salvataggio · prima e dopo · processo con rivelazione · passo dopo passo con etichette · mani senza voce (ASMR) · loop breve · POV · timelapse · livelli («principiante contro veterano») · elenco o top N · carosello di trucchi · una slide con un dato · microdramma · schermo diviso · tutorial dello schermo · notizia curiosa.

**Scartati (e dire perché):** contenuti fatti con l'IA che mostrano come vero qualcosa di impossibile, contenuti che insegnano qualcosa che il tuo settore sconsiglia, fuori tema, meme.

## 4 · Schemi (elenco vivo)

Quelli che si ripetono nei virali di quasi qualsiasi tema. Ognuno si segna «visto altrove» finché uno tuo non lo conferma.

- **Il risultato nel fotogramma 0:** si mostra la cosa finita prima di spiegare niente; il video è «come ci si è arrivati».
- **Il motivo vero di qualcosa che vedono tutti:** «perché i giardinieri giapponesi fanno così?».
- **Il 90 % lo fa male:** con l'errore in vista, senza prendere in giro nessuno.
- **Livelli:** principiante contro esperto, 3 livelli, prima e dopo in 3 tappe.
- **La freccia rossa nel primo secondo:** punta al dettaglio da guardare.
- **Il mestiere fatto bene anche se nessuno guarda:** mani, attrezzo, silenzio, soddisfazione.
- **Detective con soluzione:** qualcosa non va, si trova la causa, si sistema in camera.
- **Una domanda a cui il video risponde presto** (non alla fine: la gente se ne va).
- **Una frase fatta per condividere:** chiude con qualcosa che uno manderebbe a un altro («mandalo all'amico che annaffia troppo»).
- **L'emotivo con una storia o un mestiere veri funziona; il concetto buttato lì no.**
- **Contenuti fatti con l'IA:** se è un personaggio, dichiaralo (l'etichetta IA della piattaforma); realismo con dettagli imperfetti; voce naturale, mai robotica.

Quello che non funziona quasi mai: iniziare con logo o presentazione, «fermati un attimo», parlare 10 secondi prima di mostrare qualcosa, musica alta sopra testo lungo.

## 5 · Replica inquadratura per inquadratura

1. **Scegli il modello** che ha la scheda, dello stesso formato e meglio se dello stesso tema. Di' quale e perché.
2. **Tabella inquadratura per inquadratura:** secondo · cosa si vede nel modello · cosa si vede nel tuo (con il tuo materiale) · testo a schermo · cosa si dice · suono. Stessa durata per ogni inquadratura, stesso ritmo di tagli.
3. **Il tuo materiale:** foto e video tuoi, del tuo lavoro, del tuo posto; schermate vere se insegni qualcosa sullo schermo; immagini generate solo se sono chiaramente illustrative e lo dici. Niente immagini di archivio generiche: si nota.
4. **Copione con `guiones-y-copys`** (un solo registro, niente prezzo, niente di inventato).
5. **Sottotitoli** sempre (la maggior parte guarda senza audio), sopra il terzo inferiore, da 3 a 5 parole alla volta.
6. **Prima di pubblicare:** l'`auditor-de-contenido` dà il voto con l'asticella di `contenido-organico`. Esce solo se ci arriva.
7. Pubblica il titolare (o lo strumento di programmazione che usa), mai questa Skill.

## 6 · Misurare

- A 24 h e a 72 h: visualizzazioni, volte la mediana del **tuo** account, % di chi l'ha visto fino alla fine, salvataggi, condivisioni, commenti. Decide quella delle 72 h.
- **L'asticella è la tua mediana** del mese prima, non i numeri del modello.
- Quello che è arrivato a 3 volte la mediana diventa un tuo modello; quello che è rimasto sotto 0,5 si annota con il motivo probabile e non si ripete uguale.
- Ogni misurazione torna al §4: uno schema confermato si segna ✅ con il dato.

## Regole

- Mai ricaricare o tagliare il video di un altro. Si copia il formato, mai il materiale, la musica protetta o il testo.
- Niente che insegni qualcosa che la tua professione sconsiglia, né promesse di salute o di soldi.
- Né nomi né facce di clienti senza permesso.
- Quello che è generato con l'IA, dichiarato.
