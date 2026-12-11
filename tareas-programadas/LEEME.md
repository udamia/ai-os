# Ütemezett feladatok: sablonok

Egy jó feladat képlete: **mikor + mit szeretnél + kinek + milyen formában + hová teszi le neked.**

## Hol állíthatod be az egyes feladatokat

| Alkalmazás | Hogyan | Akkor is fut, ha ki van kapcsolva a gép? |
|---|---|---|
| Claude (alkalmazás, bármelyik fizetős csomag) | Egy beszélgetésben: „Hétfőtől péntekig 7:30-kor csináld ezt: …”, majd **Ütemezés**. Vagy **Ütemezett > Új feladat > Kézi beállítás** | Igen, a felhőben fut (kivéve, ha a saját gépeden lévő mappát választasz) |
| Claude Code, a felhőben (ütemezett feladatok, régebben „routines”) | `/schedule` a terminálban, vagy claude.ai/code/routines > New task. A GitHub-tárolód egy másolatán dolgozik, ezért nem látja a `clientes-privado/` mappát | Igen |
| Claude Code, a saját gépeden | Code fül > **Scheduled > New task > Set up manually** > Advanced settings > **Only on this computer** | Nem: az alkalmazásnak nyitva kell lennie, a gépnek pedig ébren |
| ChatGPT | Egy új beszélgetés, az időpontot beleírod a kérésbe. A **Programadas** részben látod őket | Igen |
| ChatGPT, amikor e-mail érkezik (Plus csomagtól) | **Work**, összekapcsolt Gmaillel: nézd át az indítót, a feltételt és a kérést | Igen |
| Gemini | Kérés nappal és időponttal (ütemezések), vagy **Tarea** a beviteli mező alatt | Igen, kivéve, ha a Tarea a gépeden lévő Chrome-ot használja |
| Grok | grok.com/automations | Igen |

## A sablonok

| Feladat | Mikor | Hol érdemes |
|---|---|---|
| [A reggeli összefoglaló](aviso-de-la-manana.md) | Hétfőtől péntekig 7:30-kor | Claude Code, asztali feladat a mappádon (látja a `clientes-privado/` mappát); a `manana` Skill |
| [Jó reggelt](buenos-dias.md) | Hétfőtől péntekig 7:30-kor | Claude (ütemezett feladat a beszélgetésből, a felhőben) vagy ChatGPT/Gemini az összekapcsolt alkalmazásaiddal |
| [Elintézetlen papírok](papeles-pendientes.md) | Minden hétfőn 8-kor | Claude a Google-összekapcsolással (Drive és Gmail) |
| [A hétfői összefoglaló](resumen-del-lunes.md) | Minden hétfőn 8-kor | Claude Code, asztali feladat a mappádon (a gépnek ébren kell lennie) |
| [A reggeli e-mailek](correos-de-la-manana.md) | Munkanapokon 8-kor | Claude, ütemezett feladat a Gmail-összekapcsolással |
| [A hónap zárása](cierre-del-mes.md) | Minden hónap 1-jén | Claude Code, asztali feladat a mappádon |
| [Váltás 1 · A pénteki e-mail](relevo-viernes-1-correo.md) | Pénteken 16-kor | Fizetős Claude vagy ChatGPT, Gmaillel |
| [Váltás 2 · Kész a hétfő](relevo-viernes-2-lunes-listo.md) | Pénteken 17-kor (egy órával az 1. váltás után) | Claude Code, asztali feladat a mappádon |

**Váltás:** a két pénteki feladat egymás után dolgozik. Az első letesz egy fájlt, a második pedig elolvassa. Az első hetekben nézd át mindkét eredményt.
