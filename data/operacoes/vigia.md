# Vigia de Rotinas — Dados até 2026-12-27 07:35 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 1 (Garimpo IG: FAILED USAGE_LIMIT 26/12 15:23 F; roda hoje 15:23 F). 14 ativas; Vigia 07:19 = esta rodada (PENDING).
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| Rotinas na nuvem | ok (exceto Garimpo IG) | todas SUCCEEDED; nenhuma vencida | Garimpo IG: limite de uso | sem fire_trigger (mesmo erro); roda 27/12 15:23 F |
| fabrica.yml | cron 06:07 F perdido de novo; última verde 26/12 12:50 F (~18,5 h) | 27/12 sem artigo às 07:20 | schedule não disparou | dispatch REST run 52094053272 (07:20 F, in_progress) |
| publicar_blog.yml | ok | verde 26/12 07:21 F | — | dispara por push da fábrica |
| Blog | home 200; 0 artigos 27/12 (cedo) | último 26/12 (3) | depende da fábrica | E34: conferir 11:19 F |
| AdSense | 1 FALHA histórica | buraco 25/11-08/12 irreparável; capas/fontes PASSA | — | — |
| FB/IG (Zernio) | ok (dia ímpar sem post é o certo) | 28/12 par agendado | 8 posts em erro antigos (mídia 422) | já tratados |
| TikTok (Buffer) | ATENÇÃO | leitura voltou; créditos API = 0 | 27/12 e 28/12 10:20 só (1 de 3); sem agendar além | E339/E340 (compra de créditos = Allan) |
| Issues abertas | 0 | — | — | — |
| ElevenLabs | sem dado | — | — | — |
Idade do último resultado: artigo 26/12 (~20 h) | FB/IG 26/12 | fábrica ~18,5 h | TikTok 26/12.
E34: conferir 11:19 F: run 52094053272 verde + artigo 27/12 no ar.
