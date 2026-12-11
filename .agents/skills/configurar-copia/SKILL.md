---
name: configurar-copia
description: Guarda uma cópia privada desta pasta no GitHub e ensina a trazer para outro computador. Usa-se somente quando escrevem o comando /configurar-copia (no Codex, $configurar-copia).
disable-model-invocation: true
---

# A sua cópia de segurança

1. Que ela crie a conta grátis em **github.com**, instale o **GitHub Desktop** (desktop.github.com) e entre com essa conta.
2. Rode `python herramientas/revisar_repo.py` (no Mac, `python3`): precisa dizer **TUDO CERTO**. O que ele marcar, arrume junto com ela.
3. No GitHub Desktop: **File > Add local repository** > esta pasta. Se disser que ainda não é um repositório, que toque em **create a repository** e confirme. Se a pasta já estava ligada a outro repositório (foi baixada com git), em **Repository > Repository settings > Remote** que tire o que aparecer.
4. **Publish repository**, com a caixa **Keep this code private** marcada.
5. Que entre em github.com e veja a pasta com a etiqueta **Private**.

As chaves e `clientes-privado/` ficam somente no computador dela, de propósito. Para ter cópia também dos clientes: uma vez por semana, copiar a pasta `clientes-privado` para um pendrive ou para a nuvem pessoal.

A partir daí, `/ordenar` guarda o trabalho do dia. Em outro computador: GitHub Desktop > **File > Clone repository**.

Some `- [x] /configurar-copia` em `contexto/mis-opciones.md`.
