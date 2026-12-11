---
name: mein-gehirn-aktualisieren
description: Holt die neueste Version dieses Ordners, ohne die Informationen der Person anzutasten. Nutzen Sie ihn, wenn jemand «aktualisiere mein Gehirn» oder «hol die neueste Version des Ordners» sagt oder /mein-gehirn-aktualisieren schreibt.
---

# Mein Gehirn aktualisieren

1. Führen Sie `python werkzeuge/aktualisieren.py` aus (auf dem Mac `python3`). Es sieht nur nach und zeigt, was geholt würde.
2. Erzählen Sie es in drei Zeilen: was dazukommt, was erneuert wird und dass ihre Informationen unberührt bleiben (Kontext, Kunden, Entscheidungen, Gedächtnis, Arbeiten, WhatsApp-Antworten und Schlüssel).
3. Mit ihrem OK `python werkzeuge/aktualisieren.py --hacer`. Es bewahrt eine Kopie von allem auf, was ersetzt wird.
4. Führen Sie `python werkzeuge/repo_pruefen.py` aus: Dort muss **ALLES IN ORDNUNG** stehen.
5. Bitten Sie sie, Claude zu schließen und in diesem Ordner neu zu öffnen.

Hat sie Dateien angepasst, bleiben ihre. Die Version aus dem Ordner liegt in `archiv/ordnerkopien/<Datum>/para-mirar/`: Sehen Sie sich beide an, und wenn etwas Nützliches dabei ist, schlagen Sie vor, es mit ihrem OK in ihre zu übernehmen. `AGENTS.md` gehört immer zu dieser Gruppe.

Um alles wieder so zu haben wie vorher: `python werkzeuge/aktualisieren.py --volver`.
