# Vigia de Rotinas — Dados até 2026-12-17 19:30 (Fortaleza)
CORRIGI: 0 | PRECISO DO ALLAN: 2 | Rotinas falhando: 0 (meta zero). 14 ativas SUCCEEDED, nenhuma next_run vencida; 14 antigas desligadas por decisão.
| rotina | estado | último run | problema | idade / correção |
|---|---|---|---|---|
| Triggers ativas (14) | ok | SUCCEEDED 17/12 | - | < 24 h |
| fabrica.yml | verde | 17/12 15:59Z | - | ~6 h |
| publicar_blog.yml | FALHOU 16:07Z | run 50096655985 (issue #95 aberta) | como-escolher-capa-protetora: capa sem candidata e IA 429 (quota Gemini/imagem) | capas_coerentes 50124879086 verde mas sem capa nova; ficha V-capa-ia |
| Blog | ok | 2 commits 'publica artigo' hoje | AdSense: capa repetida (2 artigos), buraco histórico | 1/dia cumprido |
| FB / IG (Zernio) | ALERTA | último 16/12 | 0 agendados; 18/12 (dia par) sem pacote | fire_trigger do Agendador BLOQUEADO pelo modo automático; ficha |
| TikTok (Buffer) | ok | 17/12 | 2 agendados (18 e 19/12); erros só antigos (nov, ban) | cobre até 19/12 |
| Zernio falhas | antigas | 5 (mídia/URL) | sem erro novo | - |
| ElevenLabs | sem leitura | - | sem dado | - |
Número do dia: rotinas falhando = 0. Funciona: capas_refazer + push dispara capas_coerentes. Falta: cota de IA de imagem (429) trava capa nova.
