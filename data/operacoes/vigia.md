# Vigia de Rotinas — Dados até 2026-12-26 07:30 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 0 (Vigia 07:19 PENDING = esta rodada). 14 ativas, 26 desligadas desde 22/10 por decisão.
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| Rotinas ativas (14) | ok | todas SUCCEEDED, nenhuma vencida | — | — |
| fabrica.yml | disparada | verde 25/12 13:47 F (~17,5 h); cron 06:07 F de hoje NÃO rodou (de novo) | blog 0 hoje | dispatch run 51933955150 (em andamento às 07:30) |
| publicar_blog.yml | pendente na fila | verde 25/12 12:37 F; run 51933958000 pending | espera a rodada de capas (concorrência) | conferir 11:19 F (E34) |
| capas_coerentes.yml | em andamento | run 22:25Z de 25/12 "verde" mas Gemini 429 em tudo (nenhuma capa trocada) | capa proibida em como-tirar-nos-do-pelo... segue; AdSense 2 FALHA | refiz config/capas_refazer.txt só com 2 slugs, run 51933958055 (cota Gemini resetada) |
| Blog (idade) | 0 artigos hoje; último 25/12 (~15 h) | piso 1/dia | rascunhos sem página: vários, nenhum aprovado | promovi capa-protetora (commit d5e3440; fecha V37/E324, 404 há 4 dias) |
| Issues abertas | 0 | — | — | — |
| FB/IG (Zernio) | ok | 26/12 (par) agendado FB+IG; ímpar vazio é o certo | 8 erros antigos de mídia (nov) | nenhuma |
| TikTok (Buffer) | atenção | hoje 10:20 F agendado (1 de 3); 27 e 28/12 10:20 | 14:20/20:20 vazios; créditos API Buffer = 0 | E336 (Agendador 08:15 F) já cobre; sem fire_trigger (Agendador roda 08:15 sozinho) |
| Créditos ElevenLabs | sem dado | — | — | — |
| AdSense | 2 FALHA | buraco 25/11-08/12 (histórico, não corrigível); capa proibida | capa agressiva | ver capas_coerentes acima |
Idade do último resultado: artigo 15 h | TikTok 20 h (25/12 10:20 F) | FB/IG 24/12 | fábrica verde 17,5 h.
