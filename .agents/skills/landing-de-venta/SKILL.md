---
name: landing-de-venta
description: Monta, corrige ou traduz a página de vendas do negócio em uma tarde, a partir da ficha e do modelo de landing/. Use quando disserem «monte a minha página de vendas», «monte a minha landing», «quero uma página para vender X», «mude [algo] na landing», «traduza a landing para [idioma]», «refaça a página». Escreve trabajos/landing/index.html, confere com herramientas/revisar_landing.py e com o revisor-de-landing, e explica como publicar (landing/publicar.md). Não publica sozinha.
---

# A página de vendas

Leia `landing/LEEME.md`, `landing/plantilla.html`, `contexto/ficha-del-negocio.md`, `contexto/voz.md` e `contexto/negocio.md`. Se a ficha tiver [colchetes] em preços ou horário, peça esses dados antes de escrever.

## As 3 regras que não se negociam

1. **Nada inventado:** nem depoimentos, nem números («+500 clientes»), nem logos, nem urgência. Se não houver um dado real, a seção se adapta ou se esconde (`clase_testimonios` = `oculto`).
2. **Preços só da ficha.** Os de «referência» vão como «a partir de» ou «orçamento sem compromisso».
3. **Uma única chamada para ação,** repetida: o botão do WhatsApp (`https://wa.me/<número>?text=<mensagem pronta>`), em cima, no meio, na oferta, no fechamento e flutuante. O texto do botão diz o que acontece ao tocar: «Pedir orçamento pelo WhatsApp», não «Enviar».

## Passo 1 · As 5 perguntas (uma de cada vez)

1. Com quem você fala? (uma pessoa concreta: «donos de pequenos comércios que se atrapalham com a papelada»)
2. Que problema você resolve para ela, com as palavras que essa pessoa usa quando liga para você?
3. Qual é o serviço principal que você quer vender com esta página? (um; os outros vão nas perguntas frequentes)
4. Que provas você tem? (anos, número real de clientes ou trabalhos, depoimentos com permissão, fotos de trabalhos)
5. Que garantia ou compromisso você dá? (da ficha: devolução, revisão grátis, «se não ficar satisfeito…»)

O resto sai da ficha: nome, cidade, horário, preços, formas de pagamento, perguntas frequentes, WhatsApp, e-mail, tom.

## Passo 2 · Escrever a página

Copie `landing/plantilla.html` para `trabajos/landing/index.html` e substitua **todos** os `{{campos}}`. Guia por bloco:

| Bloco | O que vai | Regra |
|---|---|---|
| B1 Promessa | `titulo_promesa`: resultado concreto + para quem + como ou em quanto tempo («A sua contabilidade em dia, sem você precisar pensar nela»). `subtitulo`: uma frase que esclarece. `etiqueta_arriba`: profissão e região | Nada de adjetivos vazios («o melhor»). Tem que fazer sentido em 3 segundos |
| B2 Problema | 2 parágrafos curtos com as palavras da pergunta 2. Contado em geral, nunca afirmando algo sobre quem lê | Sem assustar: descrever, não ameaçar |
| B3 Solução | 3 passos: o que o cliente faz, o que você faz, o que ele recebe | Verbos simples |
| B4 Provas | 3 números **reais** (anos, trabalhos, região) e até 3 depoimentos com o primeiro nome e a área, **com permissão**. Se não houver, `clase_testimonios` = `oculto` e `nota_prueba` = «Os nossos primeiros depoimentos, em breve» | Nunca inventados |
| B5 Oferta | O serviço principal com 4 coisas que inclui; `precio_texto` da ficha («A partir de R$ X», «Orçamento sem compromisso»); `condiciones_precio` (sinal, validade) | O que não inclui vai nas perguntas frequentes |
| B6 Garantia | A da pergunta 5, em 2 linhas | Só se for cumprida de verdade |
| B7 Quem sou | Quem você é, anos, por que faz isto, em primeira pessoa, 4 linhas | Nenhum diploma inventado |
| B8 Perguntas | As 5 da ficha | Exatamente como você responde |
| B9 Fechamento | Repete a promessa com outras palavras + botão + horário e região | |
| Cores | `color_marca` e `color_marca_oscuro`: se não houver marca, um azul ou verde sóbrio (`#1f5fbf` / `#174a94`) | Nunca um vermelho berrante para um serviço profissional |
| `link_whatsapp` | `https://wa.me/55XXXXXXXXXXX?text=Oi%2C%20vi%20a%20sua%20p%C3%A1gina%20e%20queria%20saber%20sobre%20[servi%C3%A7o]` (o número da ficha, só dígitos, com 55 e o DDD; o texto codificado) | O texto pronto diz que a pessoa veio da página |
| `pie_legal` | Nome, cidade e, se houver, CNPJ ou registro profissional | Se a página usar cookies (medidores), um aviso simples por causa da LGPD |

Registro: o da ficha, **um só em toda a página.** Em português do Brasil, «você» do começo ao fim, com um tom só (formal ou próximo), e mantenha assim.

## Passo 3 · Olhar e corrigir

1. Rode `python herramientas/revisar_landing.py trabajos/landing/index.html --ficha contexto/ficha-del-negocio.md`. Corrija até dizer APROVADA.
2. Mostre ao dono o texto de cada bloco, numerado de B1 a B9 (não o HTML). Se puder capturar a página na largura de um celular (390 px), melhor: uma imagem por bloco.
3. As correções vêm por número («B2 mais curto»). Aplique, rode o revisor de novo e mostre só o que mudou.

## Passo 4 · O revisor que não escreveu

Antes de publicar, chame o subagente `revisor-de-landing` com o HTML, a ficha e a lista de critérios de `evaluar-landing`. Só se publica com **APROVADA**. Se disser REPROVADA, corrija e rode a revisão inteira de novo.

## Passo 5 · Publicar

Explique a opção 1 de `landing/publicar.md` (Netlify Drop) em 4 linhas, ou a opção 2 se a pessoa já usa o GitHub. **Quem publica é o dono** (ele arrasta a pasta), a não ser que peça para você fazer o commit no repositório do GitHub Pages dele, com o OK explícito.

## Mudanças e traduções

- «Mude X» → edite só isso, rode o revisor e diga para arrastar a pasta de novo. Guarde a versão anterior em `archivo/landing-AAAA-MM-DD.html`.
- «Traduza para [idioma]» → copie para `trabajos/landing/<idioma>/index.html`, traduza **tudo** (também o `<title>`, o texto pronto do WhatsApp e as perguntas), adapte moeda e expressões, e passe o resultado pelo `traductor-nativo`. Nenhuma palavra do idioma original à vista.
- «Por que ninguém me escreve?» → antes de refazer a página, confira se o gargalo está em outro lugar: as pessoas estão chegando (visitas)? A oferta está clara? O preço está de acordo com o mercado? Mudar a página sem dados é tempo perdido. Proponha uma só coisa para testar de cada vez.

## O que não faz

- Não inventa prova social nem urgência. Não usa preços fora da ficha. Não publica sozinha. Não coloca pixels nem medidores, a não ser que peçam.
