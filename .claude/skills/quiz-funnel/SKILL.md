---
name: quiz-funnel
description: Monta um quiz de vendas (de 15 a 25 telas que diagnosticam e terminam na sua oferta) ou um quiz de qualificação (de 8 a 12 perguntas e depois a página), com o roteiro das telas, as imagens, a oferta alinhada e a medição por etapa. Use quando disserem «monte um quiz», «um teste para a minha página», «transforme em quiz», «onde as pessoas desistem no quiz», «meça o quiz». Valide antes com uma página simples; um quiz multiplica, não salva.
---

# Funil de quiz

Um quiz converte melhor que uma página quando o problema do cliente «se diagnostica» (que tipo de pele você tem?, o que trava você no computador?, que plano combina com você?), o produto se explica dentro do quiz e o preço é baixo. Se essas três coisas não se cumprem, é uma página com perguntas, e o `landing-de-venta` é a melhor opção.

## As duas arquiteturas

| Método | Quando | Telas |
|---|---|---|
| **1 · O quiz vende** | Explica-se dentro do quiz e o preço é baixo | De 15 a 25, direto para a oferta e o botão de pagamento ou de WhatsApp |
| **2 · O quiz qualifica** | Serviço sob medida, preço alto, precisa de uma conversa | De 8 a 12 perguntas e depois uma página ou o WhatsApp com o resultado |

Por padrão: 1 se você vende algo digital ou padrão; 2 se vende um serviço profissional.

## Paradas

| 🛑 | O que se aprova | O que se envia |
|---|---|---|
| Q0 💲 | Brief da oferta: o quê, para quem, preço, o que NÃO se promete, a voz | O brief na mensagem (`brief-angulo-oferta`) |
| Q1 | O ângulo, com a voz do cliente e a análise de um quiz que já funciona na sua área | 5 linhas e o arquivo |
| Q2 | O roteiro das telas, em texto | `trabajos/<quiz>/guion.md` |
| Q3 | As telas vistas na largura do celular, por movimento | Capturas ou PDF |
| Q4 | As imagens das opções: uma de amostra, depois todas | Imagem e folha |
| Q5 💲 | A oferta alinhada com o pagamento: nomes, bônus, garantia e preço iguais no quiz e no checkout | Tabela curta |
| Q6 | O teste de ponta a ponta | Relatório com 🟢 e 🔴 |
| Q7 | Publicar | Com ordem explícita |

## Os sete movimentos do roteiro (vale a ordem, não o número de telas)

1. **Entrada:** a promessa do anúncio repetida na tela 1 («Descubra em 2 minutos qual…»). Um botão «Começar».
2. **Segmentação:** de 1 a 3 perguntas sobre quem é (idade, situação, profissão). Uma pergunta mental por tela, no máximo 6 opções, cada opção com uma imagem que se entende sozinha.
3. **Dores:** de 3 a 5 perguntas sobre o que acontece com a pessoa. A cada 3, uma tela curta de alívio («Fique tranquilo: 70 % de quem responde isto está no mesmo lugar, e há solução»). Nunca afirme algo médico ou pessoal como diagnóstico real.
4. **Desejo:** 1 ou 2 perguntas sobre aonde a pessoa quer chegar.
5. **Autoridade e prova:** só com credenciais verificáveis e depoimentos reais com permissão. Sem isso, fica de fora.
6. **Carregamento e diagnóstico:** uma tela de «juntando as suas respostas» (nunca «analisando»: não é uma análise clínica), e o resultado com nome próprio («O seu perfil: a pessoa organizada que trava com a tecnologia»), explicado como fruto das respostas.
7. **Oferta:** o que inclui, para que perfil, o preço lido do seu checkout (não digitado à mão), garantia, um único botão.

Textos: um único dado de prova social, e real; sem emojis na autoridade, no diagnóstico e no preço; um único registro; o gênero conforme a resposta quando o idioma pedir.

## Parte técnica (o que faz funcionar)

- Cada tela com um único botão para avançar. Dois jeitos de avançar fazem pular telas.
- As respostas ficam guardadas na sessão do navegador e o resultado se calcula a partir delas, não ao acaso.
- **O preço se lê da página de pagamento**, não se escreve no quiz: assim muda num lugar só.
- Os parâmetros do anúncio (de onde a pessoa veio) passam até o botão final: sem isso você não sabe que anúncio vendeu.
- Imagens das opções: fotos que se entendem sozinhas, sem texto nem interface, subidas onde o quiz estiver hospedado, nunca puxadas de outro site.
- Se você montar com uma ferramenta de quiz (há várias sem código), siga o construtor dela; se o assistente montar em HTML, um arquivo por tela e um teste automático que percorra todos os caminhos.

## Q6 · O teste antes de publicar

- Percorra o quiz inteiro por 3 caminhos diferentes no celular: sem erros, sem botões mortos, o resultado muda com as respostas.
- Tela de preço: o número certo e na moeda do país; com um nome com acentos e aspas nos campos; voltar e recarregar não quebra nada.
- Uma compra ou envio de teste real de ponta a ponta (com o seu cartão ou um cupom de 100 %).

## Medir e iterar (o que quase ninguém faz)

| Etapa | Meta aproximada |
|---|---|
| Chega → começa | ≥ 60 % |
| Completa o quiz | ≥ 50 % |
| Deixa o e-mail (se for pedido) | ≥ 40 % de quem termina |
| Resultado → botão de pagamento | ≥ 25 % |
| Pagamento → compra | ≥ 10 % |

Regras de decisão, em ordem: otimizar vendas por visita, não o término · queda na tela 1 → reescrever a tela 1 · queda no meio → essa pergunta sobra · término alto e venda baixa → diagnóstico e oferta · do e-mail à compra abaixo de 3 % → a oferta, não o tráfego. **Uma variável por teste**, anotada em `trabajos/<quiz>/pruebas.csv` (data, o que é A, o que é B, métrica, resultado, decisão). Espere 2 ou 3 dias de tráfego antes de mexer em qualquer coisa.
