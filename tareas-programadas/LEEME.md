# Attività programmate: modelli

La formula di una buona attività: **quando + cosa vuoi + per chi + in che formato + dove te lo lascia.**

## Dove si programma ognuna

| App | Come | Continua a girare a computer spento? |
|---|---|---|
| Claude (app, qualsiasi piano a pagamento) | In una chat: «Dal lunedì al venerdì alle 7:30, fai questo: …» e **Schedule**. Oppure **Scheduled > New task > Set up manually** | Sì, gira nel cloud (a meno che tu non scelga una cartella del tuo computer) |
| Claude Code, nel cloud (attività programmate, prima «routines») | `/schedule` nel terminale o claude.ai/code/routines > New task. Lavora su una copia del tuo repository GitHub: non vede `clientes-privado/` | Sì |
| Claude Code, sul tuo computer | Scheda Code > **Scheduled > New task > Set up manually** > Advanced settings > **Only on this computer** | No: l'app deve essere aperta e il computer acceso |
| ChatGPT | Una chat nuova con l'orario scritto nell'istruzione. Compaiono in **Scheduled** | Sì |
| ChatGPT, quando arriva un'e-mail (da Plus) | **Work**, con Gmail collegato: controlla attivatore, condizione e richiesta | Sì |
| Gemini | Una richiesta con giorno e ora (azioni programmate) oppure **Task** sotto la casella di testo | Sì, salvo che Task usi il Chrome del tuo computer |
| Grok | grok.com/automations | Sì |

## I modelli

| Attività | Quando | Dove funziona meglio |
|---|---|---|
| [L'avviso del mattino](aviso-de-la-manana.md) | Dal lunedì al venerdì alle 7:30 | Claude Code, attività desktop sulla tua cartella (vede `clientes-privado/`); la Skill `manana` |
| [Buongiorno](buenos-dias.md) | Dal lunedì al venerdì alle 7:30 | Claude (attività programmata dalla chat, nel cloud) o ChatGPT/Gemini con le tue app collegate |
| [Pratiche in sospeso](papeles-pendientes.md) | Ogni lunedì alle 8 | Claude con il connettore di Google (Drive e Gmail) |
| [Il riepilogo del lunedì](resumen-del-lunes.md) | Ogni lunedì alle 8 | Claude Code, attività desktop sulla tua cartella (con il computer acceso) |
| [Le e-mail del mattino](correos-de-la-manana.md) | Giorni lavorativi alle 8 | Claude, attività programmata con il connettore di Gmail |
| [La chiusura del mese](cierre-del-mes.md) | Il 1° di ogni mese | Claude Code, attività desktop sulla tua cartella |
| [Staffetta 1 · L'e-mail del venerdì](relevo-viernes-1-correo.md) | Venerdì alle 16 | Claude o ChatGPT a pagamento, con Gmail |
| [Staffetta 2 · Il lunedì pronto](relevo-viernes-2-lunes-listo.md) | Venerdì alle 17 (un'ora dopo la staffetta 1) | Claude Code, attività desktop sulla tua cartella |

**Staffetta:** le due attività del venerdì lavorano una dopo l'altra. La prima lascia un file e la seconda lo legge. Nelle prime settimane, leggi tutti e due i risultati.
