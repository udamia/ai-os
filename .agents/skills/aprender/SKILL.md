---
name: aprender
description: As lições da sessão. Percorre a conversa procurando erros, coisas que só deram certo depois de várias tentativas e correções do dono; escreve cada uma como lição com o seu sinal («você está para fazer X → pare»), numera e guarda em memoria/lecciones.md somando, reforçando uma que já existe ou substituindo. Use quando disserem «aprenda», «o que aprendemos?», «tire as lições», «que não se repita», «anote o erro», depois de algo que deu errado e antes de «organizar» (ordenar). É a versão completa de lecciones-del-dia.
---

# Aprender: cada erro se paga uma vez só

Cada erro vira uma lição com o seu alerta: «quando você estiver para fazer isto, leia isto antes». É um dos três mecanismos que mantêm o cérebro vivo (organizar, aprender, podar: `memoria-y-skills`).

## AP1 · Procurar candidatas

Percorra a conversa e anote:

- Um erro do assistente: um dado errado, uma regra que não foi aplicada, um comando que falhou por um motivo evitável.
- Uma correção do dono («não, assim não», «eu já te disse que…»).
- Algo que só deu certo depois de várias tentativas.
- Um erro do lado do dono que o assistente poderia ter evitado avisando ou parando.

**Só conta se um assistente do futuro fizer algo diferente depois de ler.** Algo que uma regra escrita já diz, e que simplesmente não foi lido, não é uma lição nova: é uma repetição da que existe (AP3).

## AP2 · Escrever e mostrar

Cada candidata com um número e quatro linhas:

```
L<n> · <tema em poucas palavras>
O que aconteceu: <fato, com data>
Por quê: <a causa, não o sintoma>
Como evitar: <a regra>
Sinal: <você está para fazer X → pare e Y>
Vai para: <lição nova | reforça L<m> | substitui L<m> | regra no AGENTS.md | uma Skill>
```

**O que se guarda sozinho e o que se pergunta:**
- As lições que deixam o sistema mais ágil (menos passos para o dono, menos perguntas repetidas, menos travas) **se guardam sem perguntar** e se mostram no final: «se alguma estiver errada, me diga qual que eu tiro».
- As lições que acrescentam um passo para o dono ou mexem numa regra dura do `AGENTS.md` **se mostram antes** e só se escrevem se o dono confirmar: «Quais eu guardo? Nenhuma também vale.» O que não for confirmado não se escreve.

## AP3 · Procurar antes de escrever

Faça um Grep em `memoria/lecciones.md` pelo tema.

- **Não há nenhuma parecida → SOMAR:** a lição no formato de baixo.
- **Há uma que diz o mesmo → REFORÇAR:** acrescente o caso com a data e suba o contador de vezes.
- **Há uma que diz o contrário → SUBSTITUIR:** a antiga fica marcada «SUBSTITUÍDA por L<n> em <data>». Nada se apaga.
- Se for a regra de um processo, também vai dentro da Skill desse processo, no passo em que é usada.

Formato em `memoria/lecciones.md`:

```
### L<n> · <tema> · <data> · vezes: 1
Sinal: Se você estiver para <X>, pare e <Y>.
Por quê: <o que aconteceu e quando>.
Como: <a ação concreta>.
```

## AP4 · A escada

| Vezes que foi preciso dizer | O que se faz |
|---|---|
| 1 | Lição em `memoria/lecciones.md` |
| 2 | `vezes: 2` e **se propõe uma linha para o `AGENTS.md`** (editada com o OK do dono) |
| 3 | `vezes: 3` e **se propõe uma trava**: uma verificação num script, um passo obrigatório na Skill ou um lembrete automático. Uma regra que precisa ser repetida três vezes não se resolve escrevendo melhor |

## AP5 · Teto

`memoria/lecciones.md` não passa de umas 60 lições vivas. Quando chegar perto, antes de somar: as lições que um script já faz cumprir passam para a seção «Já automáticas»; duas com a mesma causa se juntam; as que não se repetiram em 90 dias passam para «Histórico». Quem faz isso é a poda (`memoria-y-skills`), com o OK do dono.

## AP6 · Fechamento

```
🧠 Lições <data>
Guardadas: L<n> nova · L<m> reforça L<k> (2ª vez)
Não guardadas: L<j>
Para decidir: <linha proposta para o AGENTS.md ou trava, se houver>
```

Esta Skill não faz o backup (commit): quem faz é o `ordenar`. Se forem juntas, primeiro `aprender` e depois `ordenar`.

## Regras

- Ninguém é culpado: a lição é para o sistema não repetir.
- Nenhum dado de clientes nem senhas numa lição.
- Datas absolutas (15/03/2026), nunca «ontem».
- Uma lição é um sinal, não um parágrafo: se não couber em 4 linhas, ela pede uma trava, não mais texto.
