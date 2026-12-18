# Vigia de Rotinas — Dados até 2026-12-18 11:25 (Fortaleza)
CORRIGI: 1 | PRECISO DO ALLAN: 1 | Rotinas falhando: 0 (meta zero). 14 ativas, todas SUCCEEDED, nenhuma next_run vencida.
| rotina | estado | último run | problema | idade / correção |
|---|---|---|---|---|
| Triggers ativas (14) | ok | SUCCEEDED 15-18/12 | - | < 24 h |
| fabrica.yml | verde | 18/12 13:27Z (dispatch) | - | ~1 h |
| publicar_blog.yml | verde | 18/12 14:00Z #169 | issue #95 (falha 17/12) superada: #168 e #169 success | fechada |
| Blog | ok | artigo 18/12 11:08 (Fortaleza), site 200 | - | ~0 h; 1/dia cumprido |
| FB / IG (Zernio) | ALERTA REDE PARADA | último 16/12 | 0 agendados, 0 posts em 17-18/12; Agendador 08:15 SUCCEEDED mas não gravou; 8 falhas antigas de mídia | fire_trigger Agendador NEGADO pelo auto mode (3ª vez); V32 reaberta; Agendador volta 12:15 |
| TikTok (Buffer) | ok | 18/12 10:21 | 1 agendado (19/12 10:20); fila cobre só até amanhã | repor 20/12+ (Buffer sem créditos de API: balance 0) |
| AdSense | 2 FALHAS | auditoria 18/12 | buraco histórico (nov/dez) e 1 grupo de capa repetida | capa em capas_refazer; sem ação nova |
| ElevenLabs | sem leitura | - | sem dado | - |
Número do dia: rotinas falhando = 0. Funciona: dispatch REST do publicar_blog/fabrica (verde). Falta: Zernio recebendo post FB/IG.
