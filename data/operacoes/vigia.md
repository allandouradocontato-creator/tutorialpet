# Vigia de Rotinas — Dados até 2026-12-23 19:30 (Fortaleza)
CORRIGI: 0 confirmados (2 em curso, E34: conferir 23:19) | PRECISO DO ALLAN: 1 (TikTok abaixo de 3/dia e fire_trigger do Operador bloqueado pelo modo auto) | rotinas falhando: 0.
| rotina / engrenagem | estado | último resultado | problema | correção / idade |
|---|---|---|---|---|
| Triggers (40; 15 ativas) | ok | todas SUCCEEDED; só esta PENDING (em curso) | desligadas por decisão de 22/10 e 02/11 | sem fire_trigger necessário |
| Blog | ok | 2 artigos hoje (07:29 e 14:34 F) | issue #101 ainda aberta (falha 14:29 já corrigida, run 51405336397 verde) | idade ~5 h |
| fabrica.yml | verde | 51386482569 success 13:49 F | - | ~5,5 h |
| publicar_blog.yml | verde | 51405336397 success 15:20 F | - | ~4 h |
| AdSense (auditoria) | 3 FALHA | buraco 20/11-08/12 (histórico, não corrigível), capa repetida, 1 artigo sem fonte | capa: plantas-de-natal = seniores; sem fonte: casas-alugadas | slug seniores em capas_refazer (commit 9674717, capas_coerentes run em curso) + reforco_blog.yml disparado 22:21Z (em curso); conferir 23:19 |
| FB / IG | ok | 22/12 publicado; 24/12 (par) agendado no Zernio | 8 posts antigos em erro de mídia (nov-dez) | não reenviar; 23 ímpar vazio é o certo |
| TikTok (Buffer) | ALERTA | 3 agendados: 2 em 24/12, 1 em 25/12; 4 erros antigos (conta banida, 10-13/11) | abaixo de 3/dia (V2.3); fire_trigger do Operador negado pelo modo auto | Allan: autorizar disparo do Operador ou repor 24-25/12 (E326) |
| Créditos ElevenLabs | sem dado | - | - | - |
Número do dia: rotinas falhando = 0. Funciona: blog 2 artigos hoje, fábrica e publicação verdes. Falta: TikTok 3/dia; teste grátis: repor pelo create_post com video.url público.
