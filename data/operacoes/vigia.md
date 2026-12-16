# Vigia de Rotinas — Dados até 2026-12-16 19:30 (Fortaleza)
CORRIGI: 1 | PRECISO DO ALLAN: 0 | Rotinas falhando/suspensas hoje: 0 (meta zero). 14 triggers ativas, todas SUCCEEDED; nenhuma next_run vencida.
| rotina | estado | último run | problema | idade do último resultado / correção |
|---|---|---|---|---|
| Triggers ativas (Diretores, Segurança, 1+1, Operador, Agendador, FB, comentários, Medidor, Estrategista) | ok | SUCCEEDED 14-16/12 | - | < 24 h (conforme cron) |
| fabrica.yml | verde | 16/12 19:35Z (2 verdes após a falha 15:18Z) | issue #94 aberta (já resolvida; E34 ok: rodada verde + dispatch 49870732527) | ~3 h |
| publicar_blog.yml | verde | 16/12 21:49Z | - | 2 artigos no ar hoje (10:32Z e 21:51Z) |
| FB / IG | ok | FB 13:03Z, IG 14:02Z | - | ~9 h; próximo agendado pelo Agendador |
| TikTok (Buffer) | ok | 16/12 13:23Z; agendados 17/12 13:20Z e 18/12 13:20Z | 1/dia (meta 3, Operador) | ~9 h |
| Zernio falhas | antigas | 8 posts (mídia/URL) de 10-13/11 e 14-15/12 | sem erro novo | sem ação |
| AdSense | 2 FALHAS | buraco histórico 20/11-08/12 (não corrigível); capa repetida em 2 artigos | CORRIGI: slug como-organizar-o-espaco... em config/capas_refazer.txt (push dispara capas_coerentes.yml); conferir 11:19 | - |
| Issues | #94 #93 #92 #85 #52 | - | todas antigas/resolvidas por rodada verde | sem ação |
| ElevenLabs | sem leitura | - | sem dado | - |
Número do dia: rotinas falhando = 0. Funciona: dispatch da fábrica após falha de push da media. Falta: push da media robusto (ficha V-media em execucao.md).
