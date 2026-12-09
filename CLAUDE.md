@AGENTS.md

## Yalnızca Claude Code için

- Skill'ler `.claude/skills/` içinde, alt ajanlar `.claude/agents/` içinde. Aynı Skill'ler Codex için `.agents/skills/` içine kopyalanmış durumda: birini değiştirirsen ikisi aynı kalsın diye `python herramientas/sincronizar_skills.py` komutunu çalıştır.
- `contexto/ficha-del-negocio.md` içinde hâlâ [köşeli parantez] varsa `/empezar` ile başla.
- İlk haftalarda Manual veya Plan modunda çalış: dosya düzenlemeden ya da komut çalıştırmadan önce bana sor.
- Commit'ten önce `herramientas/revisar_repo.py` dosyasını Python ile çalıştır (Mac'te `python3`) ve sonucu bana göster. Python yüklü değilse söyle ve python.org'dan kurmam için bana yol göster.
- Belirli bir saatte kendiliğinden çalışması gereken her şey için: önce elle bir deneme, sonra zamanlanmış görev (`tareas-programadas/LEEME.md`). İlk çalışmanın sonucunu ben okumadan hiçbir şeyi kendi başına çalışır halde bırakma.
