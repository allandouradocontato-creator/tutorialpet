# Vigia de Rotinas — Dados até 2026-12-27 11:30 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 1 (Garimpo IG: FAILED USAGE_LIMIT 26/12 15:23 F; próxima 27/12 15:23 F). 14 ativas; Vigia 11:19 = esta rodada.
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| Rotinas na nuvem | ok (exceto Garimpo IG) | todas SUCCEEDED; nenhuma vencida | Garimpo IG: limite de uso (1 dia) | sem fire_trigger; roda hoje 15:23 F |
| fabrica.yml | ok | run 52094053272 verde (dispatch 07:20 F) | cron 06:07 F segue perdido | E34 OK: verde + artigo no ar |
| publicar_blog.yml | ok | run 52096848606 verde 07:45 F | — | E34 OK |
| Blog | 1 artigo hoje (commit 5966b27, home 200) | 27/12 07:47 F (~3,5 h) | plano 1/dia cumprido | — |
| AdSense | 2 FALHA | buraco 25/11-08/12 (irreparável); capa proibida em brinquedos-de-enriquecimento | capa agressiva | slug em capas_refazer.txt (c346d39) -> dispara capas_coerentes.yml |
| FB/IG (Zernio) | ok (dia ímpar sem post é o certo) | 28/12 par agendado (FB+IG) | 5 posts em erro antigos (mídia 422) | já tratados |
| TikTok (Buffer) | ATENÇÃO | leitura ok; créditos API = 0 | só 1 agendado (28/12 10:20); 27/12 sem 14:20/20:20 | E339/E341 abertas (compra de créditos = Allan) |
| Issues abertas | 0 (consulta feita) | — | — | — |
| ElevenLabs | sem dado | — | — | — |
Idade do último resultado: artigo 27/12 (~3,5 h) | FB/IG 26/12 | fábrica verde 27/12 07:20 F | TikTok 27/12 10:20.
E34: conferir 15:19 F: capas_coerentes verde + AdSense sem FALHA de capa.
