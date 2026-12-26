# Vigia de Rotinas — Dados até 2026-12-26 11:30 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 0 (14 ativas, todas SUCCEEDED, nenhuma vencida; Vigia 11:19 PENDING = esta rodada).
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| fabrica.yml / publicar_blog.yml | ok | verdes 07:21 F (~4 h) | — | — |
| Blog (idade) | 1 artigo hoje (07:55 F, piso 1 ok) | 3,5 h | capa-protetora segue 404 (sem capa: Pexels sem tema, Gemini timeout/503, Cloudflare 429) | dispatch capas_coerentes run 51960345168 |
| AdSense | 3 FALHA | buraco 25/11-08/12 (histórico); capa agressiva em como-tirar-nos-do-pelo; 1 artigo sem Fontes (quais-espacos-da-casa...) | capas: mesma causa 429 | dispatch reforco_blog run 51960343017 (fontes) + capas_coerentes |
| FB/IG (Zernio) | ok | 26/12 (par) publicados; 27 ímpar vazio é o certo | E338 (carrossel) cobre 27/12 | — |
| TikTok (Buffer) | ATENÇÃO | hoje 1 de 3 (10:20 F); 14:20/20:20 vazios; 27 e 28/12 só 10:20 | créditos API = 0; E336/E337 abertas | Agendador roda 12:15 F; sem fire_trigger (já rodou 08:15, Operador 07:41) |
| Issues abertas | 0 | — | — | — |
| ElevenLabs | sem dado | — | — | — |
Idade do último resultado: artigo 3,5 h | TikTok 1 h (10:20 F) | FB/IG 26/12 | fábrica verde 4 h.
E34: conferir 15:19 F capas_coerentes/reforco verdes + commit + AdSense sem FALHA de capa/fonte.
