---
name: traducir-libro
description: Traduz para outro idioma um guia, um e-book ou um documento longo já aprovado, adaptado ao país (leis, nomes, aplicativos que lá não existem, sem preços), em trechos e com glossário, com conferência mecânica, revisão de um editor nativo, capa nesse idioma e PDF. Use quando disserem «traduza [guia] para [idioma]», «passe o documento para o inglês», «faça a versão para [país]», «capas em [idioma]». Dois caminhos; um PDF de texto com capa (rápido, para testar um mercado) ou uma edição ilustrada página por página.
---

# Traduzir um livro ou documento

Traduzir não é trocar palavras: é fazer uma pessoa daquele país ler como se tivesse sido escrito lá. Por isso há glossário, adaptação ao país, conferência mecânica e um editor nativo que revisa.

## Passo 0 · 🛑 TL0 · Brief (uma tela)

1. **O que se traduz, para que idioma, para que país.** O mesmo idioma muda conforme o país (português do Brasil ou de Portugal; espanhol do México ou da Espanha; inglês dos EUA ou do Reino Unido).
2. **O caminho:** A, PDF de texto com capa (para testar se o mercado responde: rápido e barato), ou B, edição ilustrada página por página (quando o mercado já vendeu). Por padrão, A.
3. **A fonte:** a versão mais revisada que você tiver. Se for traduzir para vários idiomas, convém fazer antes uma versão limpa em inglês e traduzir a partir dela («pivô»): o que estava desatualizado se corrige uma vez, não em cada idioma.
4. **Como tratar o leitor** (formal ou informal; alguns idiomas têm duas formas) e o título de cada capítulo.
5. **O que já existe**, para não refazer nada.

## Passo 1 · O glossário do idioma (🛑 TL1)

`trabajos/<libro>/traduccion/glosario-<idioma>.md`:

- **Registro** com o leitor (e com a IA se o livro tiver prompts: pode ser diferente), as aspas do idioma e o formato dos números.
- **Etiquetas fixas** do livro (DIA 1, «Resultado:», «Teste isto:») sempre iguais em todo o livro.
- **Nomes próprios e personagens:** uma tabela original → local, o mesmo nome em todo o livro, cidades daquele país.
- **Detalhes do país:** lei de proteção de dados e autoridade local (no Brasil, a LGPD e a ANPD), números de emergência (no Brasil, 190 polícia, 192 SAMU, 193 bombeiros), «o aplicativo do seu banco» em vez de um serviço que lá não existe, documento de identidade local. **Nada de leis, artigos ou números inventados:** se não houver um equivalente seguro, fica genérico.
- **Aplicativos e ferramentas que faltam ou mudam** naquele idioma ou país (menus em inglês, funções que não estão disponíveis). O que não deu para conferir se anota «a conferir» e o livro usa a frase «ou um nome parecido».
- **Nada de preços ou valores com moeda**, nem em exemplos.

O glossário e os títulos se mostram. Quem aprova: o dono (ou um nativo de confiança).

## Passo 2 · Tradução em trechos

- Trechos de até 30.000 caracteres; um subagente por trecho (ou o assistente, um de cada vez), com a instrução: ler o glossário e as regras antes de começar; **nada se acrescenta, se resume nem se pula** (mesmos títulos, listas, caixas, prompts e tabelas da fonte); que soe nativo, não traduzido; o registro do glossário.
- O que não se mexe: a estrutura do documento (títulos, marcas de formato), a numeração, os nomes de arquivo.

## Passo 3 · Conferência mecânica

- Mesmo número de títulos, listas, caixas e prompts da fonte, arquivo por arquivo (um script pequeno conta). Diferenças = trecho para refazer.
- Palavras soltas no idioma original (procure as 50 mais comuns).
- Caracteres de substituição (�) e restos do país de origem (moedas, nomes de serviços).

## Passo 4 · Revisão de editor nativo

- Um revisor por livro (dois curtos juntos; um longo em duas metades): o subagente `traductor-nativo`, com o país especificado. Corrige no arquivo, não reescreve.
- O que costuma corrigir: valores com moeda nos exemplos, flexão de marcas e nomes, personagens que ficaram com o nome original, gênero misturado na primeira pessoa (unifica-se numa forma), títulos que diferem entre duas metades do mesmo livro (o coordenador iguala no final).
- Nada de datas de edição, números de modelos de chat ou nomes de equipe.
- Cada revisor responde em 6 linhas: o que mudou, com contagens, e **que botões ou nomes ficaram sem conferir, aplicativo por aplicativo.** Isso vai para o registro.

## Passo 5 · Capa (🛑 TL2)

`tapas-y-mockups` Passo 4: a capa inteira para a ferramenta de imagens, com os textos exatos no idioma; refaz-se por erros reais, não por um acento. Revisão letra por letra, incluindo os textinhos decorativos (selos, lombada).

## Passo 6 · PDF e fechamento (🛑 TL3)

- PDF com sumário, números de página e marcadores (`ebook-de-cero`, «O PDF»). Os textos fixos do PDF (sumário, «página») no idioma.
- Conferir: marcadores completos, último capítulo presente, nada de �, nada de restos do país de origem.
- Uma folha com 6 páginas em miniatura para conferir caracteres e quebras de linha.
- Entrega: a pasta final do idioma, o link testado sem estar logado, e a lista «a revisar» (botões sem conferir, nomes locais duvidosos).

**Sair com o que há:** os ajustes finos por país se fazem se o mercado responder; se não vender, não se ajusta nada.

## Caminho B · Edição ilustrada

Quando o mercado já vendeu: cada página se refaz na ferramenta de imagens **com a página final da fonte como única referência** (sai idêntica, só muda o idioma), um piloto da capa mais 2 páginas com OK antes do resto, duas passadas de revisão (a ferramenta deixa passar de 10 a 15 % de páginas com defeitos), o número de página colocado ao montar o PDF, nunca gravado na imagem.

## Regras

- [ ] Fonte aprovada. Nada se acrescenta, se resume nem se pula.
- [ ] Nada de preços ou valores com moeda.
- [ ] Nada do país de origem: personagens, leis, documentos, serviços.
- [ ] Nada inventado: sem um dado seguro para o país, fica genérico.
- [ ] Capa inteira, sem remendos.
- [ ] Botões sem conferir, anotados.
- [ ] Se o destino for português: do Brasil ou de Portugal, um só. Se for espanhol: voseo argentino, tuteo neutro ou da Espanha, um só. Se for inglês: grafia dos EUA ou do Reino Unido, uma só.
