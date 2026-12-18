# Vigia de Rotinas — Dados até 2026-12-18 19:20 (Fortaleza)
CORRIGI: 1 | PRECISO DO ALLAN: 1 | Rotinas falhando: 0 (meta zero). 14 ativas, todas SUCCEEDED, nenhuma next_run vencida (esta rodada = PENDING normal).
| rotina | estado | último run | problema | idade / correção |
|---|---|---|---|---|
| Triggers ativas (14) | ok | SUCCEEDED 14-18/12 | - | Agendador 16:15 F ok; Estrategista seg 14/12 |
| fabrica.yml | verde | 18/12 15:54Z (cron) | - | ~6 h (<30 h) |
| publicar_blog.yml | verde | 18/12 18:27Z | falha 17/12 superada | issues abertas: só SAUDE #85 #52 (automáticas, antigas) |
| Blog | ok | 2 artigos 18/12 (14:08Z e 18:29Z), site 200 | - | ~4 h; piso 1/dia cumprido |
| Estoque media | 7 pacotes | 2 aprovados sem artigo (capa-protetora, exercicios-idosos) | não promovidos: dia já fechado (V2.2) | fila 1/dia |
| FB / IG (Zernio) | ok | publicado 18/12 12:32 F | 0 agendados nas próx. 24 h; 5 falhas antigas de mídia | Agendador 08:15 F cobre 19/12; 1 post/dia ok |
| TikTok (Buffer) | ALERTA 1/3 | 18/12 10:21 F | 1 publicado hoje + 1 agendado 19/12 10:20 F; Buffer balance 0 | E274 (Allan): créditos Buffer |
| AdSense | 2 FALHAS | auditoria 18/12 19:20 | buraco histórico 20/11-08/12 (sai da janela ~08/01); capa repetida (3 artigos) persistiu após capas_coerentes 50359470306 | slugs quais-espacos e castracao-gratuita em capas_refazer.txt (push dispara capas_coerentes) |
| ElevenLabs | sem leitura | creditos_eleven.yml 28/10 | sem dado recente | - |
Número do dia: rotinas falhando = 0. Funciona: dispatch REST + fábrica verde + 2 artigos/dia. Falta: volume TikTok 3/dia (Buffer sem crédito).
Conferir 07:19 F: capas_coerentes verde e auditoria capa PASSA (E34).
