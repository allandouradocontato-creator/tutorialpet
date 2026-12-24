# Vigia de Rotinas — Dados até 2026-12-24 07:25 (Fortaleza)
CORRIGI: 3 disparos (E34: conferir 11:19) | PRECISO DO ALLAN: 0 | rotinas falhando: 0.
| rotina / engrenagem | estado | último resultado | problema | correção / idade |
|---|---|---|---|---|
| Triggers (15 ativas) | ok | todas SUCCEEDED; só esta PENDING (em curso) | - | sem fire_trigger necessário |
| Blog | ATENÇÃO | 2 artigos em 23/12 (último 14:34 F); 0 hoje às 07:25 | fabrica.yml das 06:00 F não disparou (cron descartado); issue #101 aberta (corrigida, run 51405336397 verde) | dispatch fabrica.yml 10:21Z; idade do último ~17 h |
| fabrica.yml | disparada | último verde 23/12 13:49 F (~17,5 h) | cron 06:00 F perdido | dispatch REST feito |
| publicar_blog.yml | verde | 51405336397 success 23/12 15:20 F | - | ~16 h |
| AdSense (auditoria) | 3 FALHA | buraco nov/dez (histórico), capa repetida (plantas-de-natal = seniores), alugadas sem Fontes | Gemini 429 na noite de 23/12 (capas e reforço não aplicaram) | dispatch capas_coerentes + reforco_blog (slug alugadas) 10:22Z |
| FB / IG | ok | 22/12 publicado; 24/12 (par) agendado Zernio (2 posts) | 8 posts antigos em erro de mídia (nov-dez) | não reenviar; 25 ímpar vazio é o certo |
| TikTok (Buffer) | ok | 3 agendados nas próximas 24 h (24/12 10:20 e 14:20, 25/12 10:20) | fila acaba 25/12; 4 erros antigos (conta banida, 10-13/11) | E326/E329 abertas; Operador roda 07:41 F |
| Créditos ElevenLabs | sem dado | - | - | - |
Número do dia: rotinas falhando = 0. Funciona: publicar_blog verde, 15 rotinas SUCCEEDED, TikTok 3 em 24 h. Falta: artigo de hoje (fábrica redisparada); teste grátis: conferir 11:19 F o run da fábrica e a página no ar.
