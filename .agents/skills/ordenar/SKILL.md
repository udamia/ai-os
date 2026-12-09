---
name: ordenar
description: O fechamento de uma sessão. Guarda no seu lugar só o que é novo desta conversa (lições, decisões, contexto, a situação de um trabalho longo), procurando antes para atualizar em vez de duplicar, roda a revisão do repositório e faz o backup no GitHub com um único commit. Use quando disserem «organize», «guarde o de hoje», «feche a sessão», «que nada se perca», «faça backup», e ao fechar um trabalho longo. Se não houver nada novo, diz isso e não mexe em nada.
---

# Organizar: o que é novo não fica no chat

Ao fechar, o que foi decidido, aprendido ou adiantado vai para o seu arquivo e fica com backup. É o primeiro dos três mecanismos do cérebro (organizar, aprender, podar).

## O1 · O que foi novo

Percorra a conversa e liste só o que deixou um dado novo:

| O que foi | Para onde vai |
|---|---|
| Uma correção, regra ou preferência do dono | `memoria/lecciones.md` (com a Skill `aprender`) ou uma linha no `AGENTS.md` se for permanente (com o OK dele) |
| Um dado do negócio (preço, horário, política, ferramenta nova) | `contexto/ficha-del-negocio.md` ou a página de `contexto/` que corresponder |
| Uma decisão | `decisiones/registro.md`, uma linha no final: data · o quê · por quê |
| Um trabalho longo pela metade | o seu `trabajos/<trabajo>/estado.md` (tabela de fases, decisões vigentes, registro) |
| Algo aberto que continua depois | `clientes-privado/tareas.md` |
| Um erro que levou várias tentativas | a lição (`aprender`) |

**O que não vai:** o que já está nos arquivos, ou o que só importa para esta conversa.

**Se a lista sair vazia e o `git status` não mostrar mudanças:** «nada novo para guardar», e termina. Nada de commit vazio.

## O2 · Procurar antes de escrever

Para cada ponto, faça um Grep no arquivo de destino com duas ou três palavras do tema. Uma de quatro:

- **SOMAR:** não existe. Acrescenta-se.
- **ATUALIZAR:** já existe. Edita-se aquele lugar sem perder o motivo («Atualizado em 15/03: …»). Nunca uma entrada nova para cada correção do mesmo tema.
- **SUBSTITUIR:** o novo anula o antigo. O antigo fica marcado «SUBSTITUÍDO em <data>: agora …». **Nada se apaga.**
- **NADA:** já está dito do mesmo jeito.

Tudo o que mover, juntar ou arquivar mais do que o material desta sessão se propõe e espera o OK.

## O3 · Escrever

- Datas absolutas (15/03/2026), nunca «hoje» ou «ontem».
- Quem disse, se importar (o dono, o contador, um cliente sem nome).
- Nenhum dado de clientes fora de `clientes-privado/`. Nunca senhas.
- Antes de editar um arquivo, leia de novo: outra sessão pode ter mexido nele.

## O4 · Revisar e fazer o backup

1. `python herramientas/revisar_repo.py` (no Mac, `python3`). **Se apontar uma senha ou dados pessoais fora do lugar, não há commit:** arrume antes.
2. Se você mudou uma Skill: `python herramientas/sincronizar_skills.py` para a cópia do Codex ficar igual.
3. `git add` **por caminho** do que foi mexido (nunca `git add -A`: assim não entra nenhum arquivo que não deveria).
4. **Um único commit** com a mensagem «Ordenar <data> <hora>: <o que foi guardado>».
5. `git push`. Se disser que os ramos divergiram («diverged», «non-fast-forward»): pare e avise. Nunca uma junção automática nem um envio forçado. Sem internet: o commit local já é o salvamento; diga «guardado no computador, falta subir».

Se o dono não usa o GitHub, o O4 termina no passo 1: os arquivos já estão na pasta dele (e no backup que ele tiver configurado).

## O5 · Resposta

```
🗂️ Organizado <data> <hora>
Lições: <n> novas · <n> atualizadas
Decisões: <n> (ou «nenhuma»)
Contexto: <que arquivo mudou, ou «sem mudanças»>
Trabalhos: <estado.md mexido, ou «nenhum»>
Backup: 🟢 no GitHub · 🟡 só no computador: <motivo> · ⚪ sem GitHub
Para a poda: <o que viu para juntar ou arquivar, ou «nada»>
```

## Regras

- O commit se faz quando pedem: «organize» conta como pedido. Fora disso, ninguém faz commit sozinho.
- Nunca `git add -A`, nunca uma junção automática, nunca um envio forçado.
- Nada se apaga: o antigo se marca ou vai para `archivo/`.
- O `ordenar` não poda: se vir algo para juntar ou arquivar, anota para a poda (`memoria-y-skills`).
- Se forem juntas, primeiro `aprender`, depois `ordenar`.
