---
name: whatsapp
description: Deixa o WhatsApp respondendo com os preços, o horário e o jeito de falar da ficha do negócio. Use quando disserem «monte as minhas respostas do WhatsApp», «WhatsApp que responde sozinho», «mensagem de saudação», «respostas rápidas», «quero um bot de WhatsApp», «prepare a ficha do fluxo», «monte o prompt do bot». O nível 1 escreve whatsapp/mis-respuestas.md; o nível 2, a ficha do fluxo para Make, Zapier ou n8n; o nível 3, o prompt do bot com o Claude. Não conecta contas nem mexe em tokens.
---

# WhatsApp que responde

Primeiro leia `whatsapp/LEEME.md` (os três níveis) e `contexto/ficha-del-negocio.md`. Se a ficha tiver [colchetes] em preços, horário ou perguntas frequentes, pare e peça esses dados antes: um bot com lacunas inventa.

## Nível 1 · «Monte as minhas respostas do WhatsApp»

1. Leia `contexto/voz.md` (tratamento, tom, saudação, palavras que não se usam) e a mensagem real colada ali.
2. Preencha todo o `whatsapp/mis-respuestas.md`: perfil, saudação, ausência e a tabela de respostas rápidas. Regras:
   - Cada resposta, de 2 a 5 linhas. É lida no celular. No máximo um emoji, e só se a voz usar.
   - **Preços:** só os da ficha. Os de «referência» vão como «a partir de». Se não houver preços, o `/precios` explica como se faz o orçamento e quanto demora.
   - **Atalhos:** uma palavra, sem acentos nem espaços. As perguntas frequentes da ficha substituem `/faq1`… por um atalho que as nomeie (`/estacionamento`, `/convenio`).
   - O que a ficha passa para uma pessoa não tem resposta automática além de `/reclamo` ou `/nose`.
   - Nada de «prezado cliente», nada de promessas, nada de diagnósticos.
3. Mostre a saudação, a ausência e 3 respostas, e pergunte: «Isto soa como você? Me diga o que mudaria.» Ajuste e salve.
4. Diga como colar (`whatsapp/LEEME.md`, nível 1, passos 1 a 7) em 5 linhas, e que o vídeo 1 mostra.
5. Anote em `decisiones/registro.md`: «[data] · Respostas do WhatsApp v1 montadas a partir da ficha».

## Nível 2 · «Prepare a ficha do fluxo»

Escreva `whatsapp/flujos/ficha-del-flujo.md` com:

1. **A tabela de ramos:** para cada resposta rápida, as palavras-chave em minúsculas e sem acentos (pelo menos 5 por ramo, com as variantes que as pessoas usam: «quanto», «preco?», «quanto voce cobra»).
2. **O texto exato** de cada resposta (copiado de `mis-respuestas.md`).
3. **A lista vermelha:** palavras que não se respondem automaticamente (reclamação, devolução, golpe, urgente, dor, procon…) e o que o fluxo faz (aviso urgente).
4. **Os campos da planilha:** os nomes das colunas de `plantillas/seguimiento-clientes.csv`, para o fluxo escrever do mesmo jeito que o aviso da manhã.
5. **Que aviso o dono recebe** e onde (Telegram, e-mail ou planilha), conforme o que ele já usa (`contexto/sobre-mi.md`).

Depois, se pedirem, guie pelo `whatsapp/flujos/flujo-faq.md` bloco por bloco. **Tokens, IDs e chaves são colados no Make, no Zapier ou no n8n; se a pessoa colar um no chat, diga para apagar dali e trocar na Meta** (um token num chat é considerado vazado).

## Nível 3 · «Monte o prompt do bot»

1. Preencha `whatsapp/flujos/prompt-del-bot.md` com a ficha. O bloco «AS ÚNICAS COISAS QUE VOCÊ SABE» leva só o que está na ficha, palavra por palavra.
2. Teste você mesmo: pegue 15 mensagens de clientes (inventadas mas realistas, sem nomes), responda como o prompt responderia e mostre a tabela mensagem → resposta ou DERIVAR (passar para uma pessoa). As que não estão na ficha e as pegadinhas têm que dar DERIVAR.
3. Explique a semana no modo sombra e o limite de gasto da chave (`apis/LEEME.md`). Este assistente não pede a chave e ela não se guarda aqui.

## Manutenção

- «Mudei os preços» → primeiro atualize a ficha, depois gere de novo `mis-respuestas.md` e, se existirem, `ficha-del-flujo.md` e `prompt-del-bot.md`. Diga que respostas mudaram.
- Uma vez por mês: «que perguntas novas apareceram?» → entram na ficha e nas respostas.

## O que esta Skill não faz

- Não lê o WhatsApp nem envia mensagens: não há conector. Quem vê o que chega é você (ou o fluxo do nível 2 avisa).
- Não cria contas na Meta nem no Make. Guia, não opera.
- Não inventa preços nem políticas.
