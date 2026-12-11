---
name: configurar-meta
description: Cria com a pessoa o aplicativo da Meta dela, o que une o WhatsApp e o Instagram a este Segundo Cérebro, com permissões, chaves e teste. Usa-se somente quando escrevem o comando /configurar-meta (no Codex, $configurar-meta). Mencionar a Meta em uma conversa não ativa esta Skill.
disable-model-invocation: true
---

# O seu aplicativo da Meta

É um passe próprio, em nome do negócio dela, para as suas ferramentas falarem com o WhatsApp e com o Instagram. Monta-se uma vez e serve para os dois. Criar é grátis.

**Como você trabalha:** um passo por mensagem. Você diz em que endereço entrar, o nome do botão e o que ela precisa ver quando deu certo. Explique cada botão em palavras simples, um por um. Se a tela mostrar algo diferente, que ela conte o que diz ou mande uma captura sem chaves à vista.

Pergunte uma coisa só: «Você quer para o WhatsApp, para o Instagram ou para os dois?» e faça só o que corresponder. O avanço, em `contexto/mi-app-de-meta.md`: nome do aplicativo, App ID, identificadores e passos feitos. As chaves não vão ali.

## Passo 1 · A conta de desenvolvedor dela
1. https://developers.facebook.com > **Get Started** (ou **My Apps**, se já tiver), com o Facebook de sempre.
2. Aceita os termos, confirma o telefone e escolhe uma função qualquer.

## Passo 2 · O negócio dela na Meta
https://business.facebook.com > **Criar conta**: nome do negócio, o nome dela e o e-mail. Se já faz anúncios ou cuida de uma página, provavelmente já existe: usa-se essa.

## Passo 3 · O aplicativo
1. https://developers.facebook.com/apps > **Create app**. Nome («Assistente de [negócio]») e e-mail.
2. Para que se usa (**Use cases**): **Connect with customers through WhatsApp** e, se quiser o Instagram, o do Instagram (publicar conteúdo e mensagens). Se o segundo aparecer em cinza, se adiciona depois em **Use cases > Add use case**; e se não constar, se faz um segundo aplicativo com **Other > Business** e ali se adiciona o produto **Instagram**.
3. Escolhe o negócio (Passo 2) > **Create app**.
4. Anote o **App ID** em `contexto/mi-app-de-meta.md`.

## Passo 4 · Publicar
Para receber mensagens dos clientes, o aplicativo precisa estar publicado. A Meta pede uma página com a política de privacidade, os termos e um ícone.
1. Monte `trabajos/landing/privacidad.html` com `landing/privacidad.html` e os dados da ficha. Mostre e publique igual à página de vendas (`landing/publicar.md`).
2. **App settings > Basic:** **Privacy Policy URL** e **User data deletion** com esse endereço; **Terms of Service URL**, o mesmo terminado em `#terminos`; **App icon**, um quadrado de 1024 × 1024 com o logo; **Category**, a do ramo dela. **Save changes**.
3. Menu **Publish > Go live**. Se a Meta pedir para verificar o negócio, o próprio painel diz quais documentos somar; enquanto analisa, dá para ir testando tudo com o número de teste.

## Passo 5 · WhatsApp
1. No aplicativo: **WhatsApp > API Setup**. A Meta cria um número de teste. Somar o celular dela em **To**, tocar em **Send message**: chega uma mensagem.
2. O número dela: **Add phone number**, com um que receba SMS ou ligação e que não esteja em um aplicativo do WhatsApp. Nome do negócio e código que chega.
3. Anote em `contexto/mi-app-de-meta.md` o **Phone number ID** e o **WhatsApp Business Account ID** (pode aparecer como **Messaging account ID**).
4. O cartão: https://business.facebook.com/latest/billing_hub > a conta do WhatsApp > adicionar forma de pagamento. Valores atuais: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
5. A chave permanente: https://business.facebook.com/settings > **Usuários do sistema > Adicionar** (função administrador) > **Atribuir ativos**: o aplicativo, a conta do WhatsApp e, se aparecer à parte, a conta de mensagens, com controle total > **Gerar token** com as permissões `business_management`, `whatsapp_business_messaging` e `whatsapp_business_management`, e validade **Nunca**. Ela copia e cola direto no n8n (`/configurar-whatsapp`, passo 3d).
6. Rode `python whatsapp/revisar_conexion.py --abrir`: em uma janela à parte ativa o número (pede para escolher um PIN de 6 números), confere se tudo está ligado e completa o que faltar.

## Passo 6 · Instagram
1. No aplicativo: **Instagram > API setup with Instagram login**. Na parte 1 precisam estar as permissões de publicar conteúdo (`instagram_business_content_publish`).
2. **Add account**: entra com o Instagram profissional e aceita. A conta precisa ser pública.
3. **Generate token**: com essa chave segue `/configurar-instagram`, passo 3.

## Passo 7 · Mensagens do Instagram e do Messenger
Configuram-se em **Meta Business Suite > Caixa de Entrada > Automações**: resposta à primeira mensagem e perguntas frequentes, com os textos de `whatsapp/mis-respuestas.md`. Guia oficial: https://www.facebook.com/business/help/318238182723007

## No final
Mostre o que ficou ligado, em três linhas. Some `- [x] /configurar-meta` em `contexto/mis-opciones.md` e anote em `decisiones/registro.md`: «[data] · Aplicativo da Meta criado».

Guias oficiais: https://developers.facebook.com/documentation/development/create-an-app · https://developers.facebook.com/documentation/business-messaging/whatsapp/get-started · https://developers.facebook.com/documentation/instagram-platform/overview
