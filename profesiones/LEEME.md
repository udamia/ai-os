# Skillek szakmák szerint

Minden szakmának saját Skillje van. Benne van minden, amit az adott szakember nap mint nap az asszisztensével csinál: üzenetek, árajánlatok, időpontok, beérkező fizetések, a jellemző dokumentumok, és az is, mit nem szabad megtenni törvény vagy etika miatt. Egyetlen egyszer kapcsolod be az `empezar` paranccsal (feljegyződik a `contexto/profesion.md` és az `AGENTS.md` fájlba). Utána az asszisztens mindig elolvassa, ha a kérésed a napi munkádhoz kapcsolódik.

Mindegyik itt található: `.claude/skills/profesion-<nombre>/SKILL.md` (a Codex másolata pedig a `.agents/skills/` mappában van). Ha a szakmád nincs a listán, válaszd a hozzá legközelebb állót. Ami rád nem vonatkozik, azt egyszerűen figyelmen kívül hagyja. Az `entrevistame` paranccsal pedig az asszisztens kikérdez, és kiegészíti, ami hiányzik.

| # | Szakma | Skill | Kinek szól |
|---|---|---|---|
| 1 | Könyvelő, könyvelőiroda | `profesion-contador` | könyvelők, bérszámfejtők, adótanácsadók |
| 2 | Ügyvéd, ügyvédi iroda | `profesion-abogado` | ügyvédek, közjegyzők, mediátorok |
| 3 | Orvos, egészségügyi szakember | `profesion-medico` | orvosok, gyógytornászok, ápolók, rendelők |
| 4 | Pszichológus, terapeuta | `profesion-psicologo` | pszichológusok, fejlesztőpedagógusok, végzettséggel rendelkező coachok |
| 5 | Fogorvos | `profesion-odontologo` | fogorvosok, fogszabályozó szakorvosok, fogászati klinikák |
| 6 | Dietetikus | `profesion-nutricionista` | dietetikusok, táplálkozási tanácsadók |
| 7 | Építész, kivitelező | `profesion-arquitecto` | építészek, építésvezetők, belsőépítész-irodák |
| 8 | Kereskedő, üzlet | `profesion-comerciante` | üzletek, webshopok, nagykereskedők |
| 9 | Ingatlaniroda, ingatlanközvetítő | `profesion-inmobiliaria` | ingatlanirodák, ingatlanközvetítők, bérbeadás-kezelők |
| 10 | Vendéglátás | `profesion-gastronomia` | éttermek, kávézók, cukrászdák, catering, ételkiszállítás |
| 11 | Tanár, oktató | `profesion-docente` | tanárok, magántanárok, trénerek, oktatóközpontok |
| 12 | Tervező, kreatív szakember | `profesion-disenador` | grafikai és webdizájn, fotózás, videó, közösségi média |
| 13 | Tanácsadó | `profesion-consultor` | tanácsadók, szakértők, mentorok, projektalapú szolgáltatások |
| 14 | Marketing és közösségi média | `profesion-marketing` | közösségimédia-kezelők, kis ügynökségek, szabadúszó marketingesek |
| 15 | HR | `profesion-recursos-humanos` | toborzás, HR-tanácsadó cégek, HR-osztályok |
| 16 | Szakiparosok | `profesion-oficios` | villanyszerelők, vízszerelők, gázszerelők, festők, szerelők, kertészek |
| 17 | Vállalkozó, kisvállalkozás | `profesion-emprendedor` | akik mindent maguk csinálnak: értékesítés, adminisztráció, ügyfélszolgálat, tartalom |
| 18 | Állatorvos | `profesion-veterinario` | állatorvosi rendelők, kutyakozmetikák, rendelővel működő állateledel-boltok |

**Ami mindegyikben közös:** az ügyfelek vagy betegek adatait anonimizálod, mielőtt átadod az asszisztensnek (kitalált nevek, átírt összegek, ha nem fontosak). Az asszisztens piszkozatokat és anyagokat készít, de **a szakmai döntés és az aláírás a tiéd**. Ami pedig törvényben vagy a szakmai kamarád szabályaiban szerepel (titoktartás, hozzájárulás, reklám, diagnózis, számlázás), az minden kérésnél erősebb.
