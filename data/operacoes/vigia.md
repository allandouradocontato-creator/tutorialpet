# Vigia de Rotinas — Dados até 2026-12-28 07:30 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 0 (14 ativas, todas SUCCEEDED; nenhuma vencida). Vigia 07:19 = esta rodada (PENDING até fechar).
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| Rotinas na nuvem | ok | todas SUCCEEDED | — | sem fire_trigger necessário |
| fabrica.yml | ALERTA (cron 06:07 F perdido de novo) | último verde 27/12 13:30 F (~18 h) | blog 0 hoje | CORRIGI: dispatch 52274676598 (10:20Z), em execução; conferir 11:19 F (E34) |
| publicar_blog.yml | ok | verde 27/12 07:45 F | — | dispara sozinho após a fábrica |
| Blog | 0 artigos hoje | último 27/12 07:47 F (~23,7 h) | abaixo do piso 1/dia | fábrica disparada; sem aprovado pendente em blog_aprovados.txt (todos já no ar) |
| AdSense | 1 FALHA | buraco 25/11-08/12 (histórico, irreparável) | — | sem FALHA de capa/fonte |
| FB/IG (Zernio) | ok | hoje (dia par): 1 par agendado (cachorro gigante) | 5 posts em erro antigos (mídia 422) | já tratados |
| TikTok (Buffer) | ATENÇÃO | 27/12 10:20 publicado; agendados 28/12 10:20 e 29/12 10:20 | hoje 1 de 3; 20:20 vazio; créditos API Buffer = 0 (E339/E342 abertas); 4 erros antigos de nov (conta banida na época) | Agendador roda 08:15 F (E342); Operador de Audiência roda 07:41 F; sem fire_trigger extra |
| Issues abertas | 0 | — | — | — |
| ElevenLabs | sem dado | — | — | — |
Idade do último resultado: artigo ~23,7 h | FB/IG 26/12 | fábrica verde ~18 h | TikTok 27/12 10:20.
E34: conferir 11:19 F: fabrica 52274676598 verde, artigo 28/12 no ar (curl 200), AdSense sem FALHA de capa.
