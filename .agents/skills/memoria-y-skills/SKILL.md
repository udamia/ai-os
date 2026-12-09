---
name: memoria-y-skills
description: A que ensina a escrever todo o resto. O que vai para a memória e o que não vai (e o que vai para o AGENTS.md, para contexto/, para uma Skill, para um estado.md ou para decisiones/), como se escreve e se atualiza uma lição, como funciona a poda (duplicadas, vencidas, contradições), o estado.md para retomar um trabalho longo e como se escreve uma Skill nova (cabeçalho, gatilhos, passos, paradas, versão). Use quando disserem «guarde isto», «lembre que», «isto é regra», «limpe a memória», «faça a Skill de X», «transforme em Skill», «como retomo X», e antes de criar ou editar qualquer SKILL.md.
---

# Memória e Skills

Para que o aprendido não se perca, fique num único lugar e qualquer sessão encontre e aplique do mesmo jeito.

## 1 · Onde vai cada coisa (antes de escrever, escolha o lugar)

| O que é | Para onde vai |
|---|---|
| Uma correção ou preferência do dono que vale para muitas tarefas | `memoria/lecciones.md` (Skill `aprender`) |
| Um dado do negócio (preço, horário, política, ferramenta) | `contexto/ficha-del-negocio.md` ou a página de `contexto/` que corresponder |
| Quem é o dono, como trabalha, como quer as respostas | `contexto/sobre-mi.md`, `contexto/voz.md` |
| Uma instrução que toda sessão precisa ter sempre carregada | `AGENTS.md` (e o `CLAUDE.md` importa). Com o OK do dono |
| O detalhe longo de algo (uma lista de preços, um procedimento, um manual) | `referencias/` |
| O saber fazer de uma tarefa com começo e fim | **Uma Skill** (seção 4) |
| O andamento de um trabalho longo | `trabajos/<trabajo>/estado.md` (seção 3) |
| Uma decisão que importa | `decisiones/registro.md`, no final, nunca se apaga |
| O que está aberto para fazer | `clientes-privado/tareas.md` |

**Nunca na memória nem em `contexto/`:** dados de clientes (vão para `clientes-privado/`, que não sobe), senhas ou tokens (vão no `.env`), o que se descobre lendo os arquivos, os números do dia.

**Quando guardar:** quando o dono corrige algo, confirma uma regra ou diz «lembre», e quando aparece um dado estável que a próxima sessão precisa e não consegue descobrir. Não a cada detalhe.

## 2 · Os três mecanismos (para o cérebro não se degradar)

| Mecanismo | O que é | Como se faz aqui |
|---|---|---|
| **Organizar** | Ao fechar cada sessão, o que é novo vai para o seu arquivo com data e fonte | Skill `ordenar` |
| **Aprender** | Cada erro vira uma lição com o seu alerta: «quando você estiver para fazer isto, leia isto» | Skill `aprender`; se for de um processo, também dentro dessa Skill |
| **Podar** | Uma passada periódica que tira o que é velho, junta o repetido e aponta o que se contradiz | Esta Skill, seção 5, uma vez por mês |

## 3 · O estado.md para retomar um trabalho longo

Um assistente que recomeça não vê o chat. Todo trabalho que dura mais de uma sessão tem `trabajos/<trabajo>/estado.md` com três blocos:

1. **Tabela de fases** com semáforo e data (🟢 feito · 🟡 esperando o dono · 🔴 travado · ⚪ não começou · ⏸️ parado de propósito).
2. **Decisões vigentes, no máximo 15 linhas:** nome, alcance, o que está aprovado. O novo pisa o antigo. É a única coisa que você precisa ler para retomar.
3. **Registro:** uma linha por acontecimento, com data, hora e origem («15/03 10:40 (o dono, pelo chat): capa aprovada, opção B»).

Escreve-se ao abrir e ao fechar cada parada, ao escolher algo e ao terminar uma fase. O que é descartado vai para `descartados/`. «Vamos continuar com X» = ler o `estado.md` e mandar o quadro com o que há, que parada está aberta e o que falta.

**A diferença:** a memória guarda como se trabalha; o `estado.md` guarda onde este trabalho parou.

## 4 · Como se escreve uma Skill

### Antes
1. Já existe uma parecida? (`ls .claude/skills/`). Se existir, melhore essa.
2. Junte as fontes: lições do tema, Skills vizinhas, scripts que já existem, o que dizem os `estado.md` de trabalhos reais.
3. Marque a fronteira com as vizinhas: o que esta faz e o que deixa para cada uma das outras. Se outra já cobre um passo, ela é chamada, não copiada.

### A pasta e o cabeçalho
`.claude/skills/<nombre-en-minusculas>/SKILL.md`. Os scripts próprios vão em `scripts/` dentro dessa pasta; se várias Skills usarem, em `herramientas/`.

```
---
name: <igual ao da pasta>
description: <o que faz, em uma ou duas frases>. Use quando disserem «<frase exata>», «<outra>», <situação sem frase>.
---
```

**A `description` é o que decide se a Skill é chamada:** ela tem as frases do jeito que o dono diz, entre aspas, e as situações. Até 1.024 caracteres. Não use dois-pontos seguidos de espaço dentro da `description`: o cabeçalho se quebra.

### O corpo
1. **Quando se usa e quando não** (e que Skill usar nesse caso).
2. **O que sai e quando está pronto.**
3. **Passos** numerados: o que se lê, o que se roda (comando exato), o que sai. **As paradas 🛑 com código:** o que se mostra, o que o dono responde, quem decide.
4. **Regras e uma lista de conferência** que se marca ponto por ponto. As regras duras do `AGENTS.md` não se afrouxam numa Skill.
5. **Melhorias:** versões e correções, uma linha cada.

Se for usada pelo chat no celular: formato curto, um dado por linha, opções numeradas.

### Ao terminar
1. Se houver script: `python -I -c "import ast;ast.parse(open('<script>',encoding='utf-8').read())"`.
2. `python herramientas/sincronizar_skills.py` (a cópia para o Codex).
3. `python herramientas/revisar_repo.py`.
4. A linha no `AGENTS.md` se o dono precisar saber que ela existe (com o OK dele).

### Versões
- **0.1 rascunho:** escrita a partir das fontes, sem a correção do dono.
- **0.x testada:** o dono pediu um teste em seco («me conte como você faria, sem fazer nada») e corrigiu.
- **1.0:** rodou num pedido real e deu certo.

## 5 · A poda (uma vez por mês, 20 minutos)

Revise `memoria/lecciones.md`, `AGENTS.md`, `contexto/` e as Skills, procurando:

| Achado | O que se propõe |
|---|---|
| Duas lições que dizem o mesmo | Juntar na mais completa; a outra fica marcada «juntada em L<n>» |
| Uma lição vencida (tinha data de fim) | «VENCIDA em <data>» e vai para a seção Histórico |
| Duas que se contradizem | Escreve-se nas duas («conflita com L<n>: vale …»); vale a mais recente do dono; se não estiver claro, pergunte |
| Uma lição que um script ou uma Skill já faz cumprir | Para «Já automáticas», com o que faz cumprir |
| Uma Skill sem uso em 60 dias | Candidata a `archivo/` (não se apaga) |
| Um caminho citado que não existe | Corrigir ou tirar |
| Contexto sem mexer há mais de 60 dias | Propor o `entrevistame` sobre esse tema |

Cada achado é uma proposta numerada, uma de cada vez, com o OK do dono. Nada em bloco. Arquivar não é apagar: vai para `archivo/memoria/<fecha>/`.

**Conte o que se mede, não a sensação:** antes e depois, quantas lições vivas, quantas duplicadas, quantos caminhos quebrados. Vai em `trabajos/revisiones/poda-<fecha>.md`.

## 6 · Testes em seco (como se treina uma Skill)

1. O dono pede algo concreto: «teste em seco: monte o orçamento de uma reforma de cozinha».
2. O assistente explica passo a passo como faria **sem fazer nada:** o que leria, o que perguntaria (só o que não consegue descobrir), que parada vem primeiro, quanto tempo leva.
3. O dono corrige. Cada correção entra na Skill (seção «Melhorias») e, se valer para outras tarefas, numa lição.
4. Pedido real: usa-se e anota-se o que foi corrigido.
5. Agendar só quando pedirem, com a Skill testada.
