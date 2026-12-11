---
name: configurar-recordatorios
description: Zapíše připomínky plateb, telefonátů a termínů, aby se objevily v ranním upozornění nebo v kalendáři v telefonu. Použije se jen tehdy, když někdo napíše příkaz /configurar-recordatorios (v Codexu $configurar-recordatorios).
disable-model-invocation: true
---

# Vaše připomínky

1. Ptej se po jednom: „Jaké platby máte každý měsíc a který den?“, „Komu máte v těchto dnech zavolat?“, „Co vám letos končí? (pojištění, STK, smlouva, daně)“. Pokud je už máš ve složce, ukaž je místo ptaní.
2. Každou zapiš (na Macu `python3`):
   ```
   python herramientas/recordatorios.py agregar "Zaplatit nájem" 2026-03-10 --repite mes --antes 2
   python herramientas/recordatorios.py agregar "Zavolat Martě" 2026-03-12 --hora 15:00
   ```
   Jsou v `clientes-privado/recordatorios.csv`, který patří jen jemu a otevře se v Excelu.
3. Ukaž mu seznam (`python herramientas/recordatorios.py todos`) a spusť `python herramientas/aviso_manana.py`: tam je vidí tak, jak je uvidí každé ráno.
4. Jak mu chodí:
   - **Každé ráno s upozorněním:** `tareas-programadas/aviso-de-la-manana.md` to nastaví automaticky. S `/configurar-telegram` přijde do telefonu.
   - **V přesnou hodinu:** pokud má připojený Kalendář Google (`/configurar-correo`), s jeho OK vytvoř událost s upozorněním. Telefon ho upozorní i s vypnutým počítačem.

Od toho dne stačí to říct: „připomeň mi 10. zaplatit nájem“, „už je to zaplacené“.
