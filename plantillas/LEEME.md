# Modelos: para o negócio andar sozinho

São planilhas vazias, no formato que o seu assistente sabe ler. Você copia, preenche uma vez e depois ele mantém em dia com o seu OK.

| Modelo | Para quê | Onde fica a cópia viva |
|---|---|---|
| `presupuesto.md` | Um orçamento fácil de entender e de aceitar | `trabajos/presupuestos/` |
| `seguimiento-clientes.csv` | Quem está esperando o quê, e quando você precisa escrever | `clientes-privado/seguimiento.csv` |
| `cobros-y-vencimientos.csv` | O que devem a você, quando vence, o que foi pago | `clientes-privado/cobros.csv` |
| `tareas.md` | As suas pendências com data | `clientes-privado/tareas.md` |
| `caja.csv` | Cada entrada e saída real, para saber o que sobrou no dia e no mês (`profit-y-caja`) | `clientes-privado/caja.csv` |
| `reclamos.csv` | Cada reclamação ou devolução com o seu código, para nenhuma ficar aberta sem ser vista (`reclamos-y-devoluciones`) | `clientes-privado/reclamos.csv` |
| `pendientes.md` | Notas fiscais pedidas, cancelamentos de nota e gastos sem comprovante, para resolver uma vez por semana | `clientes-privado/pendientes.md` |
| `facturas-al-contador.csv` | O que você manda ao seu contador todo mês | `clientes-privado/facturas-<mes>.csv` |
| `resenas.md` | Pedir uma avaliação e responder as que chegam | usado como está |
| `contenido-semanal.md` | O que você publica a cada semana, num único lugar | `trabajos/contenido/` |
| `acta-de-reunion.md` | O que foi conversado e quem faz o quê | `trabajos/actas/` |
| `plan-de-la-semana.md` | A segunda-feira em 10 minutos | `trabajos/semana-<fecha>.md` |

**Os que têm dados de clientes** (acompanhamento, cobranças, notas fiscais, tarefas se citarem clientes) ficam em `clientes-privado/`, que não sobe para o GitHub. Os outros podem ir em `trabajos/`.

**Como o assistente preenche:** «Coloque [cliente] no acompanhamento: mandei o orçamento hoje, escrevo para ele na quinta». «Marque a cobrança de [cliente] como paga». «Faça o plano da semana». Ele edita o arquivo e mostra a linha que mudou.

**Os arquivos CSV** abrem no Excel, no Planilhas Google ou no Numbers. Salve sempre como CSV, com a primeira linha exatamente como está. Se o Excel salvar com ponto e vírgula (é o normal no Brasil), o aviso da manhã lê do mesmo jeito.

**Palavras que os programas leem:** os nomes das colunas da primeira linha e algumas palavras de situação ficam em espanhol porque os programas procuram por elas. Em `cobros.csv`, estado é `pendiente` (a receber), `pagado` (pago) ou `cancelado` (cancelado). Em `seguimiento.csv`, estado é `abierto` (aberto) ou `cerrado` (fechado). Em `tareas.md`, o vencimento se escreve «· vence AAAA-MM-DD».
