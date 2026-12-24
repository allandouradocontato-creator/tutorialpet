# Vigia de Rotinas — Dados até 2026-12-24 11:50 (Fortaleza)
CORRIGI: 1 (artigo do dia no ar, curl 200) | PRECISO DO ALLAN: 0 | rotinas falhando: 0.
| rotina / engrenagem | estado | último resultado | problema | correção / idade |
|---|---|---|---|---|
| Triggers (14 ativas) | ok | todas SUCCEEDED; só esta PENDING (em curso) | - | sem fire_trigger necessário |
| Blog | corrigido | 7018a29 em 24/12 11:2x F; comedouro-interativo no ar (200) | publicar_blog 51577537372 (08:41 F) falhou: capa de regras-de-convivencia sem foto válida (Gemini 503/429, Cloudflare 429); issue #102 | promovi 1 aprovado com candidatas (44f0c99); run 51603610595 verde. Idade do último: 0 h |
| fabrica.yml | verde | 51564503960 success 24/12 07:21 F | - | ~4 h |
| publicar_blog.yml | verde | 51603610595 success 24/12 | falha das 08:41 F resolvida | 0 h |
| AdSense (auditoria) | 2 FALHA | buraco nov/dez (histórico), capa repetida (2 artigos, 1 grupo) | capas_refazer já tem slugs (fogos, plantas, seniores) | capas_coerentes depende de cota Gemini; conferir 15:19 F |
| FB / IG | ok | 24/12 (par) agendado Zernio; 1 agendado à frente (26/12) | 8 posts antigos em erro de mídia (nov-dez) | não reenviar; 25 ímpar vazio é o certo |
| TikTok (Buffer) | ok | 4 agendados: 24/12 14:20 e 20:20, 25/12 10:20, 26/12 10:20 | 4 erros antigos (conta banida, 10-13/11); créditos API Buffer 0 (não bloqueia create_post, E327) | estoque cobre até 26/12 |
| Créditos ElevenLabs | sem dado | - | - | - |
Número do dia: rotinas falhando = 0. Funciona: fábrica verde, publicar_blog verde, TikTok 4 agendados. Falta: capas repetidas (cota Gemini); teste grátis: conferir 15:19 F o run de capas_coerentes e a auditoria.
