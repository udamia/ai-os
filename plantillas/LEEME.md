# Modèles : pour que l'activité tourne toute seule

Ce sont des tableaux vides, au format que votre assistant sait lire. Vous les copiez, vous les remplissez une fois et ensuite il les tient à jour avec votre accord.

| Modèle | Pour quoi faire | Où va la copie vivante |
|---|---|---|
| `presupuesto.md` | Un devis facile à comprendre et à accepter | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | Qui attend quoi, et quand vous devez lui écrire | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | Ce qu'on vous doit, quand ça arrive à échéance, ce qui a été payé | `clientes-privado/cobros.csv` |
| `tareas.md` | Vos choses à faire avec leurs dates | `clientes-privado/tareas.md` |
| `caja.csv` | Chaque recette et chaque dépense réelles, pour savoir ce que vous a laissé la journée et le mois (`profit-y-caja`) | `clientes-privado/caja.csv` |
| `reclamos.csv` | Chaque réclamation ou remboursement avec son code, pour qu'aucune ne reste ouverte sans être vue (`reclamos-y-devoluciones`) | `clientes-privado/reclamos.csv` |
| `pendientes.md` | Factures demandées, avoirs et dépenses sans justificatif, à régler une fois par semaine | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | Ce que vous envoyez chaque mois à votre expert-comptable | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | Demander un avis et répondre à ceux qui arrivent | s'utilise tel quel |
| `contenido-semanal.md` | Ce que vous publiez chaque semaine, en un seul endroit | `trabajos/contenido/` |
| `acta-de-reunion.md` | Ce qui s'est dit et qui fait quoi | `trabajos/actas/` |
| `plan-de-la-semana.md` | Le lundi en 10 minutes | `trabajos/semana-<fecha>.md` |

**Ceux qui contiennent des données de clients** (suivi, encaissements, factures, tâches si elles nomment des clients) vivent dans `clientes-privado/`, qui n'est pas envoyé sur GitHub. Les autres peuvent aller dans `trabajos/`.

**Comment l'assistant les remplit :** « Ajoute [client] au suivi : je lui ai envoyé le devis aujourd'hui, je lui écris jeudi ». « Marque le paiement de [client] comme payé ». « Fais le plan de la semaine ». Il modifie le fichier et vous montre la ligne qui a changé.

**Les fichiers CSV** s'ouvrent avec Excel, Google Sheets ou Numbers. Enregistrez-les toujours au format CSV, avec la première ligne exactement comme elle est. Le format d'Excel en français (« CSV séparateur point-virgule ») est accepté aussi.

**Les mots que lisent les programmes :** les noms des colonnes de la première ligne et quelques mots d'état restent en espagnol, parce que les programmes les cherchent. Dans `cobros.csv`, estado vaut `pendiente` (en attente), `pagado` (payé) ou `cancelado` (annulé). Dans `seguimiento.csv`, estado vaut `abierto` (ouvert) ou `cerrado` (clos). Dans `tareas.md`, l'échéance s'écrit « · vence AAAA-MM-JJ » (vence = échéance).
