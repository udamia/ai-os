---
name: configurar-copia
description: Guarda una copia privada de esta carpeta en GitHub y enseña a traerla en otra computadora. Se usa solamente cuando escriben el comando /configurar-copia (en Codex, $configurar-copia).
disable-model-invocation: true
---

# Tu copia de seguridad

1. Que cree su cuenta gratis en **github.com**, instale **GitHub Desktop** (desktop.github.com) y entre con esa cuenta.
2. Corré `python herramientas/revisar_repo.py` (en Mac, `python3`): tiene que decir **TODO BIEN**. Lo que marque, arreglalo con ella.
3. En GitHub Desktop: **File > Add local repository** > esta carpeta. Si dice que todavía no es un repositorio, que toque **create a repository** y confirme. Si la carpeta ya estaba unida a otro repositorio (se bajó con git), en **Repository > Repository settings > Remote** que quite el que figura.
4. **Publish repository**, con la casilla **Keep this code private** marcada.
5. Que entre a github.com y vea su carpeta con el cartelito **Private**.

Las claves y `clientes-privado/` quedan solamente en su computadora, por diseño. Para tener copia también de sus clientes: una vez por semana, copiar la carpeta `clientes-privado` a un pendrive o a su nube personal.

Desde ahí, `/ordenar` guarda lo del día. En otra computadora: GitHub Desktop > **File > Clone repository**.

Sumá `- [x] /configurar-copia` en `contexto/mis-opciones.md`.
