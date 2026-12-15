# Aprendizado: agendador

Formato: 1 linha por rodada.

| data | jogada | resultado (n/métrica) | mantém/altera/descarta |
|---|---|---|---|
2026-10-23 | agendar pacote velho 'ok' sem uso (sinais-de-envelhecimento) quando fabrica nao entrega | 3 redes 26/10 10:00-11:00, n=1, sem metrica ainda | mantem
2026-10-24 | agendar 4 pacotes aprovados parados (ate 28/10) + gancho banido barrado (gato-morde); TikTok limitado pelo Buffer 10/10 | FB/IG 8 posts ok, TikTok 2 de 5 (3 pendentes), n=4 | mantem; proxima rodada completa TikTok quando a fila liberar
2026-10-26 16:20 | rodada C: estoque ja cobre ate 29/10 A (FB/IG 8 cada, TikTok 8/10); 2 candidatos aprovados barrados pelo portao de gancho (gato-cachorro-convivencia, fonte-agua-medo) | n=2 barrados | mantem
2026-10-28 | 16:3x ciclo C: 0 pacote liberado (2 ok barrados pelo portão; 5 com portão ok mas guardião revisar por clipe repetido/espécie errada/CTA igual) e evergreen sem vídeo na media (purgado) | n=0 agendados | altera: reposição só com pacote novo; fábrica disparada
2026-10-30 | Rodada 12:15: portao de gancho barrou os 2 pacotes ok (agent.py: GANCHO BANIDO); estoque sem reposicao | n=2 pacotes barrados | altera: fabrica disparada via fabrica_disparo.txt
2026-11-01 | Rodada 12:15: estoque FB/IG/TikTok cobre hoje (2 publicados + 2 agendados por rede) e 02-03/11 (3/dia); único pacote ok (gato-morde-carinho) barrado pelo portão (roteiro ainda com gancho banido); fábrica já disparada 08:25 e 11:19, não repetida | n=0 agendados novos | mantém: aguardar fábrica
2026-11-12 | rodada 12:15: pacote direitos-do-consumidor aprovado mas artigo 404 (publicador 13:10 ainda nao rodou) -> nao agendado; TikTok banido (3 posts em erro) | n=1 rodada | mantem: so agendar com artigo 200; tratar TikTok como fora ate Allan resolver
2026-12-08 | clone da branch media falha por disconnect (usar gh api contents) | TikTok de hoje agendado no Buffer 6b1819a73ae66cad92844fbb; FB/IG de hoje ja estavam no Buffer (Zernio vazio) | mantem
2026-12-11 | rodada 08:15 conferencia: FB/IG/TikTok com 2 videos/dia agendados de 11 a 13/12 (estoque >= 2 dias, ok); 3 pacotes aprovados sem pedido ficam de reserva (rotina-de-exercicios-mentais-para-caes-de-raca-gigante primeiro) | n=3 redes ok | mantem; nada novo agendado, sem duplicar slot
2026-12-11 | rodada 16:15 conferencia: Zernio FB/IG e Buffer TikTok (canal ativo, nao desconectado) com hoje 18:58/19:58/19:30 + 12 e 13/12 (2 videos/dia por rede), ganchos ok, artigos 200; estoque >= 2 dias, nada novo agendado, sem duplicar slot | n=3 redes ok | mantem; clone cheio da media estoura timeout (usar --filter=blob:none --no-checkout)
2026-12-14 16:15 | agendador: hoje FB 10:05, IG 10:03(11h), TikTok 10:29 publicados; FB/IG à frente: só 16/12 (15/12 ímpar existente, intocado); TikTok 15 e 16/12 (estoque 2 dias ok); 18/12 FB/IG sem pacote v2 aprovado (EP1 Thor ainda em iteração) e evergreen só vale se faltar o dia par | n=9 posts Zernio+Buffer | mantém; nada agendado nesta rodada, conferir de novo 08:15 de 16/12 e 18/12
- 2026-12-15 08:30 | hipótese: dia ímpar sem post novo FB/IG (adendo 14/12) e TikTok 1/dia com estoque 2 dias | resultado n=1: hoje FB 10:00, TikTok 10:20 e IG 11:00 já agendados (cachorro-gigante, reagendado em dia ímpar fora da ordem do adendo; não mexi); 16/12 coberto nas 3 redes; pacote novo como-ajudar-cachorro-resgatado ficou fora (artigo 404 às 08:30, formato Duda fora do padrão v2 para FB/IG; vira TikTok de 17/12 na rodada 16:15 se o artigo subir); 18/12 FB/IG sem pacote v2 aprovado (EP2 Thor sem áudio) | mantém
