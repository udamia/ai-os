# Plantillas: para que el negocio funcione en automático

Son hojas vacías, con el formato que tu asistente sabe leer. Las copiás, las llenás una vez y después las mantiene él con tu OK.

| Plantilla | Para qué | Dónde va la copia viva |
|---|---|---|
| `presupuesto.md` | Un presupuesto que se entiende y se acepta | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | Quién está esperando qué, y cuándo hay que escribirle | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | Qué te deben, cuándo vence, qué pagaron | `clientes-privado/cobros.csv` |
| `tareas.md` | Tus pendientes con fecha | `clientes-privado/tareas.md` |
| `caja.csv` | Cada ingreso y egreso real, para saber cuánto dejó el día y el mes (`profit-y-caja`) | `clientes-privado/caja.csv` |
| `reclamos.csv` | Cada reclamo o devolución con su código, para que ninguno quede abierto sin verse (`reclamos-y-devoluciones`) | `clientes-privado/reclamos.csv` |
| `pendientes.md` | Facturas pedidas, notas de crédito y gastos sin comprobante, para resolver una vez por semana | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | Lo que le mandás al contador cada mes | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | Pedir una reseña y responder a las que llegan | se usa tal cual |
| `contenido-semanal.md` | Qué publicás cada semana, en un solo lugar | `trabajos/contenido/` |
| `acta-de-reunion.md` | Lo que se habló y quién hace qué | `trabajos/actas/` |
| `plan-de-la-semana.md` | El lunes en 10 minutos | `trabajos/semana-<fecha>.md` |

**Las que tienen datos de clientes** (seguimiento, cobros, facturas, tareas si nombran clientes) viven en `clientes-privado/`, que no se sube a GitHub. Las demás pueden ir en `trabajos/`.

**Cómo las llena el asistente:** «Cargá en seguimiento a [cliente]: le mandé el presupuesto hoy, le escribo el jueves». «Marcá pagado el cobro de [cliente]». «Armá el plan de la semana». Él edita el archivo y te muestra la línea que cambió.

**Los CSV** se abren con Excel, Google Sheets o Numbers. Guardalos siempre como CSV (separado por comas), con la primera fila tal cual está.
