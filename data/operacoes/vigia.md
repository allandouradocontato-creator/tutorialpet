# Vigia de Rotinas — Dados até 2026-12-16 15:35 (Fortaleza)
CORRIGI: 1 | PRECISO DO ALLAN: 0 | Rotinas falhando/suspensas hoje: 0 (meta zero). Triggers ativas todas SUCCEEDED; nenhuma next_run vencida.
| rotina | estado | último run | problema | idade do último resultado / correção |
|---|---|---|---|---|
| Rotinas ativas (Diretores, Segurança, 1+1, Operador, Agendador, Vigia FB/comentários, Medidor, Estrategista) | ok | SUCCEEDED 14-16/12 | - | < 24 h (conforme cron) |
| Clipes E1 E2 E9 (lembrete, PC do Allan) | agendado 15:21 | - | depende do Chrome do Allan | sem ação |
| fabrica.yml | FALHOU 16/12 12:18 (run 49830959173), issue #94 | última verde 16/12 01:29 | passo 'Entregar pacote (media)': rebase com conflito modify/delete (clips_usados.json, estado_duda/*) por corrida com push do Agendador; fallback `merge -X ours` deixa índice sujo e as 5 tentativas falham | ~14 h (limite 30 h). CORRIGI: dispatch run 49870732527 (15:21); conferir na ronda das 19:19 (E34) |
| publicar_blog.yml | verde | 16/12 07:23 | - | artigo no ar 16/12 (1/dia ok) |
| FB / IG | ok | FB 13:03Z, IG 14:02Z | - | ~1 h |
| TikTok (Buffer) | ok | 16/12 13:23Z; agendados 17/12 e 18/12 | 1/dia (meta 3, ver Operador) | ~2 h |
| Zernio falhas / Buffer erro | antigas | 8 Zernio (mídia/URL) + 4 TikTok ban 10-13/11 | sem erro novo | sem ação |
| Issues | #94 nova; #92 #93 #85 #52 antigas | - | #94 = fabrica acima | fecha após rodada verde |
| AdSense | 1 FALHA | buraco histórico 20/11-08/12 | não corrigível | demais itens PASSAM |
| ElevenLabs / home do blog | sem leitura | - | sem dado | - |
Número do dia: rotinas falhando = 0. Funciona: dispatch após falha. Falta: push da media robusto (ficha V-media em execucao.md: trocar fallback por `git reset --hard origin/media` + recopiar pacote).
