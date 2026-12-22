# Vigia de Rotinas — Dados até 2026-12-22 19:21 (Fortaleza)
CORRIGI: 2 (fire_trigger Operador de Audiência trig_01MZ... às 19:21 F, session cse_011qs3CswpBU7NvoHfe8XMUH; issue 99 fechada) | PRECISO DO ALLAN: 1 (E325, créditos de API do Buffer) | V37 aberta (3 pacotes sem artigo por cota Gemini 429). Rotinas falhando: 0 (14 ativas SUCCEEDED; esta PENDING em curso).
| rotina / engrenagem | estado | último resultado | problema | correção / idade |
|---|---|---|---|---|
| Triggers ativas | ok | todas SUCCEEDED; 0 vencidas | - | Agendador 16:15 F ok |
| Blog | ok | 3 artigos hoje (piso 1); último commit 16:45 F | publicar_blog 51151954525 vermelho: slug "espaco-seguro...casas-alugadas" sem capa (Gemini 429 + Cloudflare 429) | workflow já removeu o slug dos aprovados; issue 99 fechada; V37 (retomar após reset da cota) ; idade ~2,5 h |
| publicar_blog.yml | vermelho 16:41 F (parcial: publicou os outros) | último verde 13:57 F | cota de visão/capa | não redisparei (mesma cota) |
| fabrica.yml | verde | 51146701041 success 16:16 F | - | ~3 h |
| FB / IG | ok | 22/12 publicado | - | 24/12 agendado (Zernio); 26/12 vazio (ímpar/par ok, alerta só 25/12 após 16:15 F) |
| TikTok (Buffer) | aviso | 22/12: 10:20 e 14:20 F enviados | 3º (20:20 F) vazio; fila: 23/12 10:20 e 24/12 10:20 F, depois vazia | E325 (PRECISO DO ALLAN); Operador disparado 19:21 F |
| Posts em erro | aviso | 8 Zernio antigos (nov) | mídia inacessível | não reenviar |
| Aprovados sem artigo | atenção | 3 (adotado-adulto, capa-protetora, espaco-seguro-alugadas) | capa bloqueada por cota Gemini | V37 |
| AdSense (auditoria) | 3 FALHA | buraco 20/11-08/12 (histórico), capas repetidas (2 grupos), abrigo com capa proibida | mesma cota Gemini impede refazer | capas_refazer já tem slugs; V37 |
| Créditos ElevenLabs | sem dado | - | - | - |
Número do dia: rotinas falhando = 0. Funciona: 3 artigos/dia com fila urgente (Natal e fogos no ar, 200). Falta: 3º TikTok/dia e capas sob cota; teste grátis: Operador agendar via Buffer com URL pública (E316).
