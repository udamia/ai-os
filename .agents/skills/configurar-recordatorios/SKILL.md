---
name: configurar-recordatorios
description: Deixa registrados os lembretes de pagamentos, ligações e vencimentos, para saírem no aviso da manhã ou no calendário do celular. Usa-se somente quando escrevem o comando /configurar-recordatorios (no Codex, $configurar-recordatorios).
disable-model-invocation: true
---

# Os seus lembretes

1. Pergunte, uma de cada vez: «Que pagamentos você tem todo mês e em que dia?», «Para quem você precisa ligar nestes dias?», «O que vence este ano? (seguro, carteira de motorista, contrato, impostos)». Se já estiverem na pasta, mostre em vez de perguntar.
2. Registre cada um (no Mac, `python3`):
   ```
   python herramientas/recordatorios.py agregar "Pagar o aluguel" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "Ligar para a Marta" 2026-03-12 --hora 15:00
   ```
   Ficam em `clientes-privado/recordatorios.csv`, que é só dela e abre com o Excel.
3. Mostre a lista (`python herramientas/recordatorios.py todos`) e rode `python herramientas/aviso_manana.py`: ali ela vê como vai ver toda manhã.
4. Como chegam:
   - **Toda manhã, com o aviso:** `tareas-programadas/aviso-de-la-manana.md` deixa automático. Com `/configurar-telegram`, chega ao celular.
   - **Em uma hora exata:** se ela tiver o Google Calendar conectado (`/configurar-correo`), com o OK dela crie o evento com alarme. O celular avisa também com o computador desligado.

Desse dia em diante basta dizer: «me lembre de pagar o aluguel no dia 10», «já paguei».
