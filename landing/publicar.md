# Publique a sua página de graça

Três jeitos. Todos grátis para uma página como a sua e todos com cadeado (https). Conferido em 30/11/2026; se um botão mudou de nome, procure o mais parecido.

## Opção 1 · Netlify Drop (a mais fácil, 1 minuto)

1. No seu computador, deixe a sua página numa pasta sozinha, com o arquivo chamado **`index.html`** (é assim que o seu assistente deixa em `trabajos/landing/`).
2. Entre em **app.netlify.com/drop**.
3. **Arraste a pasta inteira** para a área pontilhada. Pronto: ela dá um endereço tipo `nome-estranho-123.netlify.app`. Teste no celular.
4. Para não ser apagada e para poder mudar o nome: **crie uma conta** (com o seu e-mail ou com o Google) quando ele oferecer. Em **Site configuration > Change site name** dê um nome seu: `seunegocio.netlify.app`.
5. **Atualizar a página:** no painel do site, aba **Deploys**, arraste a pasta de novo.

Se você não mexer no site por muito tempo, o Netlify pode pausar: você entra no painel e liga de novo. Com um negócio ativo isso não acontece.

## Opção 2 · GitHub Pages (se você já usa o GitHub para o seu cérebro)

Vantagem: o seu assistente pode atualizar sozinho, com um commit.

1. No GitHub, crie um repositório novo **público** chamado `mi-pagina` (a página é pública de qualquer jeito; o seu cérebro continua privado em outro repositório).
2. Suba o `index.html` (botão **Add file > Upload files**) ou peça ao seu assistente para fazer isso a partir da pasta `trabajos/landing/`.
3. No repositório: **Settings > Pages > Build and deployment > Source: Deploy from a branch > Branch: main / (root) > Save**.
4. Em um ou dois minutos a página fica em `https://seu-usuario.github.io/mi-pagina/`.

Cada mudança no `index.html` é publicada sozinha.

## Opção 3 · Vercel ou Cloudflare Pages (se alguém da área técnica ajudar você)

Funcionam conectando o repositório do GitHub da opção 2. São excelentes, mas pedem uns passos a mais, e a Vercel considera qualquer página de negócio como «uso comercial» (pode pedir um plano pago). Para começar, as opções 1 ou 2 bastam.

## O seu próprio domínio (seunegocio.com.br)

1. Compre o domínio onde preferir. Os `.com.br` são registrados pelo Registro.br ou por empresas parceiras dele, e custam pouco por ano (você precisa de CPF ou CNPJ).
2. No Netlify: **Domain management > Add a domain**. Ele mostra quais dois registros DNS acrescentar onde você comprou o domínio (quase sempre um registro `A` e um `CNAME` para o `www`). No GitHub Pages: **Settings > Pages > Custom domain**, e os registros que ele mostrar.
3. Cole esses registros no painel do domínio (procure «DNS» ou «Zona DNS»). Leva de alguns minutos a um dia para começar a funcionar.
4. Ligue o cadeado (**HTTPS**): no Netlify é automático; no GitHub Pages, marque **Enforce HTTPS** quando aparecer.

Peça ao seu assistente «me guie para conectar o meu domínio no [Netlify / GitHub Pages]»: ele diz qual registro vai em cada campo, lendo o seu painel a partir da tela que você descrever. Nunca passe para ele a senha de onde você registrou o domínio.

## Antes de publicar, sempre

```
python herramientas/revisar_landing.py trabajos/landing/index.html
```

(No Mac, `python3`.) Tem que dizer **APROVADA**. Se disser REPROVADA, a lista mostra o que arrumar (um campo sem preencher, um botão sem destino, um link do WhatsApp escrito errado). E o `revisor-de-landing` olha com olhos humanos antes de você enviar para alguém pela primeira vez.

## Medir (opcional, grátis)

- **Cliques no WhatsApp:** o botão já leva um texto pronto («Oi, vi a sua página…»): toda mensagem que começa assim veio de lá.
- **Visitas:** o Netlify mostra uma contagem básica no painel. Se quiser mais (de onde vêm, o que olham), peça ao seu assistente «coloque o Google Analytics ou o Clarity na landing»: ele ajuda você a criar a conta e cola o código. Como esses medidores usam cookies, a LGPD pede que a página avise isso aos visitantes (um aviso de cookies simples resolve).
