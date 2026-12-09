# Šablony: aby podnikání běželo samo

Jsou to prázdné listy ve formátu, který váš asistent umí číst. Zkopírujete je, jednou vyplníte a on je pak s vaším OK udržuje aktuální.

| Šablona | K čemu | Kam patří živá kopie |
|---|---|---|
| `presupuesto.md` | Cenová nabídka, které se snadno rozumí a kterou se snadno přijme | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | Kdo na co čeká a kdy mu máte napsat | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | Co vám dluží, kdy je to splatné, co je zaplacené | `clientes-privado/cobros.csv` |
| `tareas.md` | Vaše úkoly s daty | `clientes-privado/tareas.md` |
| `caja.csv` | Každý skutečný příjem a výdaj, abyste věděli, co vám den a měsíc vynesl (`profit-y-caja`) | `clientes-privado/caja.csv` |
| `reclamos.csv` | Každá reklamace nebo vrácení peněz s kódem, aby žádná nezůstala otevřená bez povšimnutí (`reclamos-y-devoluciones`) | `clientes-privado/reclamos.csv` |
| `pendientes.md` | Vyžádané faktury, opravné doklady a výdaje bez dokladu, k vyřízení jednou týdně | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | Co každý měsíc posíláte účetnímu | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | Jak požádat o recenzi a jak odpovídat na ty, které přijdou | používá se tak, jak je |
| `contenido-semanal.md` | Co každý týden zveřejníte, na jednom místě | `trabajos/contenido/` |
| `acta-de-reunion.md` | O čem se mluvilo a kdo co udělá | `trabajos/actas/` |
| `plan-de-la-semana.md` | Pondělí za 10 minut | `trabajos/semana-<fecha>.md` |

**Ty s údaji zákazníků** (sledování, platby, faktury, úkoly, pokud jmenují zákazníky) žijí v `clientes-privado/`, která se nenahrává na GitHub. Ostatní můžou být v `trabajos/`.

**Jak je asistent vyplňuje:** „Přidej [zákazník] do sledování: dnes jsem mu poslal nabídku, ve čtvrtek mu napíšu“. „Označ platbu od [zákazník] jako zaplacenou“. „Udělej plán na týden“. Upraví soubor a ukáže vám řádek, který se změnil.

**Soubory CSV** se otevírají v Excelu, Tabulkách Google nebo Numbers. Ukládejte je vždycky jako CSV a první řádek nechte přesně tak, jak je. Když je český Excel uloží se středníky místo čárek, nevadí: ranní upozornění je přečte i tak.

**Slova, která čtou programy:** názvy sloupců v prvním řádku a několik slov pro stav zůstávají ve španělštině, protože je programy hledají. V `cobros.csv` je estado `pendiente` (nezaplaceno), `pagado` (zaplaceno) nebo `cancelado` (zrušeno). V `seguimiento.csv` je estado `abierto` (otevřeno) nebo `cerrado` (uzavřeno). V `tareas.md` se termín píše „· vence RRRR-MM-DD“ (vence = splatné).
