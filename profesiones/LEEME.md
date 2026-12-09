# Mesleğe göre Skill'ler

Her meslek için, o kişinin asistanıyla her gün yaptıklarını içeren bir Skill: mesajlar, fiyat teklifleri, randevular, tahsilatlar, tipik belgeler ve yasa ya da meslek ahlakı gereği yapılmaması gerekenler. `empezar` ile yalnızca bir kez devreye girer (`contexto/profesion.md` ve `AGENTS.md` içine yazılır) ve istek günlük işle ilgili olduğunda asistan onu okur.

Her biri `.claude/skills/profesion-<nombre>/SKILL.md` içinde durur (Codex için kopyası `.agents/skills/` içinde). Mesleğiniz burada yoksa en yakın olanı seçin: uymayan kısımlar yok sayılır ve `entrevistame` ile asistan eksikleri tamamlar.

| # | Meslek | Skill | Kimin için |
|---|---|---|---|
| 1 | Muhasebeci, muhasebe bürosu | `profesion-contador` | serbest muhasebeci mali müşavirler, bordro uzmanları, vergi danışmanları |
| 2 | Avukat, hukuk bürosu | `profesion-abogado` | avukatlar, noterler, arabulucular |
| 3 | Doktor, sağlık profesyoneli | `profesion-medico` | doktorlar, fizyoterapistler, hemşireler, klinikler |
| 4 | Psikolog, terapist | `profesion-psicologo` | psikologlar, psikolojik danışmanlar, sertifikalı koçlar |
| 5 | Diş hekimi | `profesion-odontologo` | diş hekimleri, ortodontistler, diş klinikleri |
| 6 | Diyetisyen | `profesion-nutricionista` | diyetisyenler, beslenme uzmanları |
| 7 | Mimar, müteahhit | `profesion-arquitecto` | mimarlar, yapı müteahhitleri, iç mimarlık stüdyoları |
| 8 | Esnaf, mağaza | `profesion-comerciante` | dükkânlar, online mağazalar, toptancılar |
| 9 | Emlak ofisi, emlak danışmanı | `profesion-inmobiliaria` | emlak ofisleri, emlak danışmanları, kiralama yöneticileri |
| 10 | Yeme içme işletmesi | `profesion-gastronomia` | restoranlar, kafeler, fırınlar, catering, paket yemek |
| 11 | Öğretmen, eğitmen | `profesion-docente` | öğretmenler, özel ders verenler, eğitmenler, kurslar |
| 12 | Tasarımcı, yaratıcı meslekler | `profesion-disenador` | grafik tasarım, web, fotoğraf, video, sosyal medya |
| 13 | Danışman | `profesion-consultor` | danışmanlar, mentorlar, proje bazlı hizmetler |
| 14 | Pazarlama ve sosyal medya | `profesion-marketing` | sosyal medya yöneticileri, küçük ajanslar, serbest pazarlamacılar |
| 15 | İnsan kaynakları | `profesion-recursos-humanos` | işe alım, İK danışmanlık firmaları, İK ekipleri |
| 16 | Ustalar ve zanaatkârlar | `profesion-oficios` | elektrikçiler, tesisatçılar, doğalgazcılar, boyacılar, teknisyenler, bahçıvanlar |
| 17 | Girişimci, küçük işletme | `profesion-emprendedor` | her şeyi kendisi yapanlar: satış, yönetim, müşteri hizmetleri, içerik |
| 18 | Veteriner | `profesion-veterinario` | veteriner klinikleri, pet kuaförleri, kliniği olan pet shoplar |

**Hepsinin ortak noktası:** müşteri ya da hasta bilgileri asistana verilmeden önce anonim hale getirilir (uydurma adlar, gerekmiyorsa değiştirilmiş tutarlar; KVKK'yı unutmayın); asistan taslak ve malzeme hazırlar, **mesleki karar ve imza sizindir**; yasanın ya da meslek kuruluşunuzun düzenlediği her şey (gizlilik, açık rıza, reklam, teşhis, fatura) her istekten önce gelir.
