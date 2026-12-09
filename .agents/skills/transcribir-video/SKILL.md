---
name: transcribir-video
description: Transforma um vídeo ou um áudio (uma reunião gravada, uma mensagem de voz, um vídeo de referência, um depoimento) em texto para resumir, tirar o roteiro ou traduzir. Use quando compartilharem um arquivo de áudio ou vídeo e pedirem «transcreva isto», «o que diz?», «tire o roteiro», «resuma a reunião», «traduza este vídeo». Usa o Whisper no seu computador se estiver instalado; se não, ajuda a instalar ou a usar a transcrição do próprio aplicativo.
---

# Transcrever um vídeo ou um áudio

O assistente não escuta o áudio sozinho: um programa de reconhecimento de fala transforma em texto e depois ele trabalha com o texto.

## Passo 1 · O arquivo

- Um arquivo no seu computador (`.mp4`, `.mov`, `.m4a`, `.mp3`, `.ogg`, `.wav`): passe o caminho.
- Uma mensagem de voz do WhatsApp: exporte para o celular ou para o computador (compartilhar → salvar).
- Um vídeo da internet: se for seu ou público, baixe com `yt-dlp` (peça ao assistente para instalar: `pip install yt-dlp`); nunca com o login das suas redes.
- Uma reunião por videochamada: quase todos os aplicativos (Meet, Zoom, Teams) já transcrevem sozinhos; cole essa transcrição aqui e pule o Passo 2.

## Passo 2 · Transcrever

**Opção A · Whisper no seu computador (grátis, privado, instala-se uma vez só):**

```
pip install faster-whisper
```

e o assistente escreve `herramientas/transcribir.py` na sua pasta (20 linhas: abre o arquivo, escolhe o modelo `small` ou `medium`, o idioma, e escreve o texto com marcas de tempo). Lê áudio e vídeo diretamente. Na primeira vez ele baixa o modelo (alguns minutos).

- **Sempre o idioma real do áudio** (para português, `pt`). Com outro idioma, o programa traduz ou se confunde.
- `small` basta para saber o que diz; `medium` para um roteiro que vai ser reaproveitado ou se houver música alta ou várias vozes (é 3 vezes mais lento).
- Tempos aproximados: uns 20 segundos por minuto de áudio com `small` num computador comum.

**Opção B · Sem instalar nada:** o aplicativo de notas do celular ou o gravador do computador muitas vezes transcrevem; o ditado do sistema também. Cole o texto.

**Opção C · Um serviço on-line:** sobe o arquivo para um terceiro; não use para reuniões com dados de clientes.

## Passo 3 · Limpar antes de usar

O reconhecimento de fala erra nomes, marcas e jeitos regionais de falar. Corrija antes de mostrar:

- Nomes próprios e marcas (compare com o que você sabe do tema).
- Palavras mal ouvidas ou grudadas.
- Jeitos regionais: em português, gírias e sotaques de cada região saem trocados («tá», «pra», «cê» viram outras palavras); se a pessoa fala assim, mantenha o jeito dela. O mesmo texto não mistura formas. Em espanhol, o voseo argentino sai sem acento («toca», «haces»); se a pessoa usa voseo, é «tocá», «hacés».
- O que não for óbvio não se adivinha: fica como saiu, com `[?]`.
- Com marcas de tempo, junte trechos cortados no meio de uma frase.
- Frases que o programa inventa sobre música ou silêncio («obrigado por assistir»): fora.

## Passo 4 · Trabalhar com o texto

- **Reunião:** `resumen-de-reunion` → ata com decisões e tarefas (`plantillas/acta-de-reunion.md`).
- **Vídeo de referência:** `viralidad` (desmonte) ou `guiones-y-copys` (molde).
- **Traduzir:** primeiro transcreva no idioma original e limpe; depois traduza o texto. Nunca peça ao programa o idioma de destino. Para português, conforme o mercado: do Brasil ou de Portugal; para espanhol, voseo, tuteo neutro ou da Espanha; para inglês, dos EUA ou do Reino Unido.
- **Mensagem de voz com um pedido:** responda o pedido, não mostre a transcrição inteira.

## Passo 5 · Entregar

- Curto (um vídeo de um minuto): o texto limpo, direto.
- Longo (mais de uma página): para `trabajos/transcripciones/AAAA-MM-DD-<tema>.txt`, e no chat a conclusão e as primeiras linhas.
- Se o áudio tiver dados de clientes (uma reunião com nomes e valores): o arquivo vai para `clientes-privado/` e não se manda por Telegram nem por e-mail.
