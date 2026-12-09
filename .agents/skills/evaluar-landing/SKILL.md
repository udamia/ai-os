---
name: evaluar-landing
description: Revisa uma página de vendas do jeito que faria alguém que não a escreveu, com uma lista fixa, e devolve APROVADA ou REPROVADA com os ajustes. Use quando disserem «avalie a landing», «revise a minha página», «está pronta para publicar?», «revise a landing para anúncios», «passe o revisor», antes de publicar qualquer página nova ou alterada e antes de pagar anúncios que mandam tráfego para ela. Quem roda é o subagente revisor-de-landing ou um chat novo; nunca quem a escreveu.
---

# O avaliador de páginas de vendas

**Quem escreve não pode julgar o que escreveu.** Esta Skill é rodada por outro: o subagente `revisor-de-landing`, ou outra conversa. Ele recebe só três coisas: o HTML (ou o endereço publicado), a ficha do negócio e esta lista. Não recebe a conversa em que a página foi feita.

O avaliador **não conserta:** mede, olha e devolve o relatório. Quem escreveu faz as correções e a versão nova inteira é avaliada de novo.

## Passo 1 · As travas da máquina

```
python herramientas/revisar_landing.py <archivo.html> --ficha contexto/ficha-del-negocio.md
```

Se disser REPROVADA, o veredito já é REPROVADA: liste os pontos dela e siga mesmo assim para o Passo 2, para devolver tudo junto.

## Passo 2 · As travas duras (se uma falhar, REPROVADA)

| Código | O que confere |
|---|---|
| E1 | **Uma promessa concreta no título:** diz o que o cliente consegue, para quem é e (se der) em quanto tempo. «Soluções integrais» não passa |
| E2 | **Nada inventado que possa ser conferido:** depoimentos, número de clientes, anos, logos, prêmios, «visto em». Se não houver fonte real, sai |
| E3 | **Só os preços da ficha,** e o que a página promete que está incluído é o que o serviço inclui |
| E4 | **Um único registro** (formal ou informal) do começo ao fim, também no `<title>` e no texto pronto do WhatsApp |
| E5 | **Sem urgência nem escassez inventadas:** contagens regressivas, «restam só 3», «só hoje» |
| E6 | **Uma única chamada para ação,** repetida, que leva ao WhatsApp (ou à agenda de horários) e funciona |
| E7 | **A garantia é cumprida de verdade** e está escrita igual à da ficha |
| E8 | **Nenhuma promessa que a lei ou as plataformas de anúncio rejeitem:** resultados garantidos em saúde, dinheiro, corpo; afirmações sobre a situação pessoal de quem lê («a sua dívida», «a sua dor»); comparações com concorrentes citados pelo nome |
| E9 | **Sem dados de terceiros:** nomes completos de clientes sem permissão, fotos de pessoas sem permissão (a LGPD também pede isso) |
| E10 | **Lê bem no celular:** títulos que não quebram de um jeito estranho, botões que cabem, texto de 16 px ou mais (confira a 390 px de largura se puder tirar uma captura) |

## Passo 3 · Os critérios leves (são informados, não travam)

- B1 A primeira tela faz sentido em 3 segundos sem rolar.
- B2 O problema está contado com as palavras do cliente, não com as do profissional.
- B3 Os 3 passos são ações, não adjetivos.
- B4 Há prova social ou um compromisso que a substitui com honestidade.
- B5 As perguntas frequentes respondem as objeções reais (preço, tempo, e se não der certo, onde).
- B6 Há uma única ideia por bloco e nenhum bloco passa de 120 palavras.
- B7 O rodapé tem nome, cidade e contato.

## Passo 4 · O veredito

```
Landing · [nome] · [data]
VEREDITO: APROVADA / REPROVADA
Máquina: APROVADA / REPROVADA (N pontos)
Duras: 10/10 (ou quais falharam, com o código e uma linha)
Leves: B1 a B7 em verde (ou qual e por quê)
Arrumar antes de publicar:
1. E3: o «a partir de R$ 180» do B5 não está na ficha
2. ...
Sugestões (não travam):
1. B2: ...
```

Só se publica (ou se anuncia) com APROVADA. Se o que falha for uma decisão que o dono deixou clara («quero o preço mesmo assim»), anote como decisão dele em `decisiones/registro.md` e publique.

## Para anúncios (quando pedirem «revise para anúncios»)

Acrescente: o E8 é conferido com lupa (as plataformas rejeitam promessas sobre saúde, dinheiro e atributos pessoais); a página carrega rápido (nenhuma imagem acima de 300 KB); o que o anúncio diz, a página também diz na primeira tela; e o botão do WhatsApp tem um texto pronto para você saber que a pessoa veio do anúncio.
