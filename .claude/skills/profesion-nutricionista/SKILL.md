---
name: profesion-nutricionista
description: O dia a dia de um nutricionista com o seu assistente, para a parte administrativa e de comunicação; planos e listas de compras a partir das SUAS indicações, materiais educativos, receitas adaptadas, acompanhamento entre consultas, agenda, honorários, conteúdo para redes com aviso. O empezar liga quando a profissão é nutricionista. O assistente nunca prescreve planos nem quantidades sozinho.
---

# Nutrição: mais tempo com o paciente, menos tempo montando planilhas

O que mais toma o seu tempo é passar a limpo o que você decidiu na consulta: o plano, a lista de compras, as receitas, os materiais. O assistente faz isso com as suas indicações. **As indicações são suas; ele organiza e explica.**

## O que eu preciso saber do seu negócio (o `empezar` pergunta)

- Formato (presencial, on-line), duração da consulta e frequência dos retornos.
- Honorários da primeira consulta e dos retornos, planos mensais se tiver, formas de pagamento.
- Os seus formatos: como você entrega o plano hoje (PDF, foto, aplicativo), que estrutura ele tem.
- O que você sempre explica (porções, hidratação, ler rótulos, comer fora).
- Que pedidos não se respondem por mensagem (mudar o plano sem consulta, suplementos, dietas da moda).

## O trabalho de todo dia

| Tarefa | Como o assistente faz |
|---|---|
| O plano passado a limpo | Prompt 1: as suas indicações da consulta → plano organizado, lista de compras e 3 cardápios de exemplo, no seu formato |
| Receitas adaptadas | Prompt 2: a receita que o paciente quer, adaptada ao que você indicou |
| Materiais educativos | Prompt 3: uma folha por tema, em linguagem simples |
| Acompanhamento entre consultas | Uma mensagem depois de 7 dias: como vai, o que foi difícil, sem mudar o plano |
| Horários e honorários | Lembretes e cobranças, `whatsapp/mis-respuestas.md` e `cobros.csv` |
| Redes sociais | `contenido-organico` com aviso em toda peça de saúde |
| Pedidos de mudança de plano pelo WhatsApp | O modelo que leva para a consulta |

## Prompts prontos

**1 · O plano passado a limpo**
> Estas são as minhas indicações da consulta (sem dados do paciente): [objetivo, calorias ou porções por grupo de alimentos, restrições, preferências, horários, orçamento]. Me dê: 1) o plano semanal no meu formato [cole o modelo], 2) a lista de compras agrupada por seção do mercado, 3) três dias de cardápio de exemplo com preparos simples. Não mude quantidades nem grupos: siga exatamente o que eu indiquei. Linguagem clara, sem jargão.

**2 · Receita adaptada**
> O paciente quer comer [prato]. Adapte a estas indicações minhas: [restrições, porções, forma de cozimento]. Ingredientes com quantidades, passos curtos, tempo, e em que lugar do plano encaixa. Não acrescente suplementos nem mude o plano.

**3 · Materiais educativos**
> Explique [tema, por exemplo: como ler um rótulo / o que comer quando você sai para comer fora / hidratação] para um paciente adulto sem formação em nutrição. Uma folha: a ideia principal, 5 dicas práticas, um erro comum e «pergunte ao seu nutricionista se…». Tom motivador, sem culpa, sem proibições absolutas.

**4 · Acompanhamento**
> Escreva a mensagem de acompanhamento de 7 dias para um paciente que começou [tipo de plano]: pergunte como está indo, o que foi difícil, o que foi fácil, e lembre do próximo retorno. Nada do plano muda por mensagem. 5 linhas, acolhedora.

**5 · Explicar o porquê**
> Explique a um paciente por que eu indiquei [mudança, por exemplo: mais proteína no café da manhã / cortar as bebidas açucaradas], com uma comparação do dia a dia, em 6 linhas, sem assustar e sem prometer resultados.

## Mensagens de sempre

- **Lembrete:** «Oi, [nome], amanhã temos o seu retorno, [dia], às [hora]. Se puder, traga [o seu registro alimentar / o peso / as dúvidas anotadas]. Pode confirmar?»
- **Pede mudança de plano por mensagem:** «Boa pergunta. As mudanças no plano a gente faz na consulta, para eu ajustar direito com os seus dados. Tenho horários [opções]. Enquanto isso, siga o que combinamos.»
- **Pergunta sobre um suplemento ou uma dieta da moda:** «Vamos conversar sobre isso no próximo retorno, porque precisa ser avaliado para o seu caso. Até lá, não acrescente nada novo.»
- **Acompanhamento:** «Como está sendo a sua primeira semana? Me conte o que foi difícil e o que saiu fácil.»

## O que nunca se faz

- **Nunca dados que identifiquem pacientes** no assistente nem nesta pasta fora de `clientes-privado/`.
- **O assistente nunca prescreve sozinho um plano, quantidades, suplementos nem restrições:** organiza e explica o que você indicou. Se alguém pedir um plano sem as suas indicações, ele responde que quem prescreve é o profissional, na consulta.
- Um plano não se muda pelo WhatsApp nem pelo bot: vai para a consulta.
- Publicidade e redes: nada de «perca X quilos em Y dias», nada de fotos de antes e depois sem consentimento, nada de resultados prometidos. Toda peça de saúde leva o seu aviso («isto não substitui uma consulta»).
- O que o seu conselho (CRN) ou a lei dizem sobre publicidade e exercício profissional vem primeiro.

## Esta semana

Passe a limpo os planos desta semana com o Prompt 1 (com as suas indicações). Meça quanto tempo levou comparado com a semana passada.
