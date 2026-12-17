# Vigia de Rotinas — Dados até 2026-12-17 11:30 (Fortaleza)
CORRIGI: 2 (a conferir E34 às 15:19) | PRECISO DO ALLAN: 0 | Rotinas falhando hoje: 0 (meta zero). 14 triggers ativas SUCCEEDED; nenhuma next_run vencida; suspensas por PC ausente (desligadas): Vigia comentários, Vigia FB semanal.
| rotina | estado | último run | problema | idade do último resultado / correção |
|---|---|---|---|---|
| Triggers ativas (14) | ok | SUCCEEDED 14-17/12 | - | < 24 h |
| fabrica.yml | verde | 17/12 10:21Z (dispatch das 07:19) | - | ~4 h; rascunho do dia gerado |
| publicar_blog.yml | corrigido | run 50074274327 success 14:26Z | às 11:19 o dia tinha 0 artigo (aprovado sem página: socializacao-de-filhote) | dispatch REST feito por mim; artigo no ar (commit 33f5b61); antes ~16,5 h |
| FB / IG (Zernio) | ok (ritmo v2: dias pares) | último 16/12 | 17/12 ímpar = sem post; 18/12 sem pacote na fila | ~25 h por desenho; Agendador roda 12:15 e 16:15 |
| TikTok (Buffer) | ok | 17/12 10:20; agendado 18/12 | 1/dia (meta 3 depende de E274, upload Buffer) | fila acaba 18/12 |
| Zernio falhas | antigas | 8 posts (mídia/URL) | sem erro novo | sem ação |
| AdSense | 2 FALHAS | buraco 20/11-08/12 (histórico, não corrigível); capa repetida 4 artigos/2 grupos | slug socializacao enfileirado em capas_refazer.txt (push dispara capas_coerentes) | conferir 15:19 |
| Issues | #94 #93 #92 #85 #52 | - | antigas; rodadas verdes depois | sem ação |
| ElevenLabs | sem leitura | - | sem dado | - |
Número do dia: rotinas falhando = 0. Funciona: dispatch REST do publicar_blog quando há aprovado sem página. Falta: publicação automática após a fábrica (bot não dispara workflow, repete #93).
