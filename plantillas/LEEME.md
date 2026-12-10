# Modelli: perché l'attività vada da sola

Sono fogli vuoti, nel formato che il tuo assistente sa leggere. Li copi, li compili una volta e poi lui li tiene aggiornati con il tuo OK.

| Modello | A cosa serve | Dove va la copia viva |
|---|---|---|
| `presupuesto.md` | Un preventivo facile da capire e da accettare | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | Chi aspetta cosa e quando devi scrivergli | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | Cosa ti devono, quando scade, cosa è stato pagato | `clientes-privado/cobros.csv` |
| `tareas.md` | Le tue cose da fare con le date | `clientes-privado/tareas.md` |
| `caja.csv` | Ogni entrata e uscita vera, per sapere cosa ti hanno lasciato il giorno e il mese (`profit-y-caja`) | `clientes-privado/caja.csv` |
| `reclamos.csv` | Ogni reclamo o rimborso con il suo codice, perché nessuno resti aperto senza che tu lo veda (`reclamos-y-devoluciones`) | `clientes-privado/reclamos.csv` |
| `pendientes.md` | Fatture richieste, note di credito e spese senza ricevuta, da sistemare una volta a settimana | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | Quello che mandi ogni mese al tuo commercialista | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | Chiedere una recensione e rispondere a quelle che arrivano | si usa così com'è |
| `contenido-semanal.md` | Quello che pubblichi ogni settimana, in un solo posto | `trabajos/contenido/` |
| `acta-de-reunion.md` | Di cosa si è parlato e chi fa cosa | `trabajos/actas/` |
| `plan-de-la-semana.md` | Il lunedì in 10 minuti | `trabajos/semana-<fecha>.md` |

**Quelli con dati dei clienti** (follow-up, pagamenti, fatture, attività se nominano clienti) stanno in `clientes-privado/`, che non si carica su GitHub. Gli altri possono andare in `trabajos/`.

**Come li compila l'assistente:** «Aggiungi [cliente] ai follow-up: oggi gli ho mandato il preventivo, gli scrivo giovedì». «Segna come pagato il pagamento di [cliente]». «Fai il piano della settimana». Modifica il file e ti mostra la riga che è cambiata.

**I file CSV** si aprono con Excel, Google Sheets o Numbers. Salvali sempre come CSV, con la prima riga esattamente com'è. Se l'Excel italiano li salva con il punto e virgola invece della virgola, va bene lo stesso: l'avviso del mattino li legge comunque.

**Parole che leggono i programmi:** i nomi delle colonne della prima riga e alcune parole di stato restano così come sono perché i programmi le cercano. In `cobros.csv`, estado è `pendiente` (da pagare), `pagado` (pagato) o `cancelado` (annullato). In `seguimiento.csv`, estado è `abierto` (aperto) o `cerrado` (chiuso). In `tareas.md`, la scadenza si scrive «· vence AAAA-MM-GG» (vence = scade).
