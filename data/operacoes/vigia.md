# Vigia de Rotinas — Dados até 2026-12-25 07:25 (Fortaleza)
CORRIGI: 0 (1 disparo pendente de conferência, E34) | PRECISO DO ALLAN: 0 | rotinas falhando: 0.
| rotina / engrenagem | estado | último resultado | problema | correção / idade |
|---|---|---|---|---|
| Triggers (14 ativas) | ok | todas SUCCEEDED; só esta PENDING (em curso) | - | sem fire_trigger necessário |
| Blog | 0 artigos hoje (07:25 F) | último no ar: comedouro-interativo 24/12 (curl 200 na home) | cron 06:07 F da fabrica não rodou (2º dia seguido); issues #101/#102 ainda abertas (históricas) | dispatch fabrica.yml run 51769830178 (queued 07:22 F); conferir 11:19 F; idade ~20 h (<30 h) |
| fabrica.yml | disparada | última verde 24/12 16:17 F (push) | cron perdido | run 51769830178 queued; idade última verde ~15 h |
| publicar_blog.yml | verde | 51613823668 success 24/12 12:22 F | - | ~19 h |
| AdSense (auditoria) | 1 FALHA | buraco nov/dez (histórico, não corrigível) | capas repetidas sumiram da lista | seguir 1 artigo/dia |
| FB / IG | ok | Zernio: 1 agendado à frente (dia par 26/12) | 8 posts antigos em erro de mídia | 25 ímpar vazio é o certo (adendo 20/12) |
| TikTok (Buffer) | ok | 4 agendados: 25/12 10:20, 26, 27, 28 | 4 erros antigos (conta banida, nov); créditos API 0 não bloqueia (E327) | estoque cobre até 28/12 |
| Créditos ElevenLabs | sem dado | - | - | - |
Número do dia: rotinas falhando = 0. Funciona: TikTok com 4 dias de estoque, publicar_blog verde. Falta: artigo de hoje (fábrica em fila); teste grátis: se o cron 06:07 F falhar de novo amanhã, mover o slot para minuto fora de :07.
