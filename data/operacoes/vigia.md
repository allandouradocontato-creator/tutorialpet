# Vigia de Rotinas — Dados até 2026-12-18 07:30 (Fortaleza)
CORRIGI: 1 | PRECISO DO ALLAN: 1 | Rotinas falhando: 0 (meta zero). 14 ativas, todas SUCCEEDED, nenhuma next_run vencida; Vigia de comentários suspenso (device_absent, teste encerrado 16/11).
| rotina | estado | último run | problema | idade / correção |
|---|---|---|---|---|
| Triggers ativas (14) | ok | SUCCEEDED 17-18/12 | - | < 24 h |
| fabrica.yml | verde | 17/12 15:59Z | - | ~18 h |
| publicar_blog.yml | verde | 18/12 10:22Z (dispatch Vigia, run 50275138587) | #95 (capa-protetora, IA 429) não repetiu; nada pendente | redisparado, success |
| Blog | ok | último artigo 17/12 13:11 (Fortaleza) | 0 artigos hoje (07:30); piso 1/dia cabe à Rotina 1+1 12:17 | ~18 h (<30 h) |
| FB / IG (Zernio) | ALERTA | último 16/12 | 0 agendados; 18/12 sem post; 5 falhas antigas de mídia | fire_trigger do Agendador BLOQUEADO (auto mode) 2ª vez; Agendador roda sozinho 08:15; ficha V30 |
| TikTok (Buffer) | ok | 17/12 | 2 agendados (18/12 e 19/12 10:20); erros só de nov (ban) | cobre até 19/12 |
| AdSense | 2 FALHAS | auditoria 18/12 | buraco histórico (nov/dez) e capa repetida (1 grupo); capa-protetora em capas_refazer | slug já em capas_refazer; sem ação nova |
| ElevenLabs | sem leitura | - | sem dado | - |
Número do dia: rotinas falhando = 0. Funciona: dispatch REST do publicar_blog (green em 1 min) e capas_refazer. Falta: cota de IA de imagem (429) para capa nova.
