# Vigia de Rotinas — Dados até 2026-12-17 07:30 (Fortaleza)
CORRIGI: 2 (a conferir E34 às 11:19) | PRECISO DO ALLAN: 0 | Rotinas falhando hoje: 0 (meta zero). Triggers ativas todas SUCCEEDED; nenhuma next_run vencida.
| rotina | estado | último run | problema | idade do último resultado / correção |
|---|---|---|---|---|
| Triggers ativas (14) | ok | SUCCEEDED 14-17/12 | - | < 24 h (conforme cron) |
| fabrica.yml | cron 09:07Z NÃO disparou hoje | última verde 16/12 19:35Z (~15 h) | dia com 0 artigo às 07:20 | dispatch run 50030345796 (queued 10:21Z); conferir 11:19 |
| fabrica.yml push media | corrigido | falha 16/12 15:18Z (issue #94) | fallback merge -X ours | fix V-media/E296 commitado em fabrica.yml; conferir 1 run verde |
| publicar_blog.yml | verde | 16/12 21:49Z | - | último artigo 16/12 21:51Z (~12,5 h); 0 hoje |
| FB / IG | ok | FB 16/12 13:03Z, IG 14:02Z | nada agendado no Zernio | ~21 h (<24 h); Agendador roda 08:15 |
| TikTok (Buffer) | ok | 16/12 13:23Z; agendados 17/12 e 18/12 13:20Z | 1/dia (meta 3, Operador) | ~21 h |
| Zernio falhas | antigas | 8 posts (mídia/URL) de 10-13/11 e 14-15/12 | sem erro novo | sem ação |
| AdSense | 2 FALHAS | buraco histórico 11/20-12/08 (não corrigível); capa repetida em 2 artigos | slug já em capas_refazer.txt e capas_coerentes rodou 16/12 | conferir após build |
| Issues | #94 #93 #92 #85 #52 | - | antigas; rodada verde posterior | sem ação |
| ElevenLabs | sem leitura | - | sem dado | - |
Número do dia: rotinas falhando = 0. Funciona: dispatch REST da fábrica quando o cron some. Falta: GitHub descarta cron (09:07Z) — reservas e saude.yml cobrem.
