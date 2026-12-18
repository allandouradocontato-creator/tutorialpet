# Vigia de Rotinas — Dados até 2026-12-18 15:45 (Fortaleza)
CORRIGI: 2 | PRECISO DO ALLAN: 2 | Rotinas falhando: 0 (meta zero). 14 ativas, todas SUCCEEDED, nenhuma next_run vencida (esta rodada = PENDING normal).
| rotina | estado | último run | problema | idade / correção |
|---|---|---|---|---|
| Triggers ativas (14) | ok | SUCCEEDED 14-18/12 | - | < 24 h (Estrategista seg 14/12, Seguranca qua 16/12) |
| fabrica.yml | verde | 18/12 15:54Z (cron) | - | ~0 h |
| publicar_blog.yml | verde | 18/12 14:00Z | falha de 17/12 16:07Z superada | issues #92 #93 #94 (falha 12-16/12) FECHADAS: runs seguintes success |
| Blog | ok | artigo 18/12 11:08 F (commit 14:08Z), site 200 | - | ~4 h; 1/dia cumprido |
| Estoque media | 7 pacotes | 3 aprovados sem artigo | gatos-curiosos já em aprovados; capa-protetora e exercicios-idosos fora (sem necessidade hoje, V2.2) | fila 1/dia; capas_coerentes disparado (run 50359470306) p/ capa-protetora travada por 429 |
| FB / IG (Zernio) | ok | publicado 18/12 12:17 F | 0 agendados nas próx. 24 h; 8 falhas antigas de mídia (24/10-14/12) | Agendador 16:15 F no cron; V32 resolvida (post saiu) |
| TikTok (Buffer) | ALERTA 1/3 | 18/12 10:21 F | 1 publicado hoje + 1 agendado 19/12 (meta V2.3 = 3/dia); Buffer API balance 0 | E274 (Allan): créditos/upload Buffer |
| AdSense | 2 FALHAS | auditoria 18/12 | buraco histórico 20/11-08/12 (sai da janela ~08/01); capa repetida 1 grupo | dispatch capas_coerentes 18/12 15:21 F; buraco sem ação possível |
| ElevenLabs | sem leitura | creditos_eleven.yml 28/10 | sem dado recente | - |
Número do dia: rotinas falhando = 0. Funciona: dispatch REST (capas, publicar_blog, fabrica) e Agendador gravando FB/IG de novo. Falta: volume TikTok 3/dia (limite Buffer: balance 0).
