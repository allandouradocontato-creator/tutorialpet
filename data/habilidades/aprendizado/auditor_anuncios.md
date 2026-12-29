# Aprendizado: auditor_anuncios

Agente: data/painel/agentes/auditor_anuncios.md (contrato de 22/10/2026). Uma linha por rodada. Número ruim = troca de jogada na mesma rodada.

| data | jogada | resultado (n, métrica) | mantém/altera/descarta |
|---|---|---|---|
2026-10-29 | auditoria da campanha VSL v12 ativa (teto R$30/dia) | n=2 anúncios, gasto R$19,31, B lidera CTR/checkout | mantém
2026-10-31 | auditoria 28-31/10 (Windsor + decisão) | n=159 cliques, 9 checkouts, R$ 8,03/checkout, 0 compras conhecidas; C mulheres R$ 4,86 vs B R$ 7,55; gasto R$ 72 > R$ 54 | altera: decisão passa de manter para pausar B (campanha acaba hoje)
2026-11-03 | auditoria 28/10-03/11 (Windsor) | gasto R$177,65, 31 inícios (R$5,73), 0 compras pixel; conjunto DIRETO CHECKOUT B não documentado | altera: conferir toda criação de conjunto novo contra 05 Decisões na leitura
2026-11-06 | auditoria 28/10-06/11 (Windsor) | total R$210,01 inalterado, 45 inícios, 0 compras pixel; campanha estranha (Marketplace moto) apareceu na conta | mantém: listar campanha fora da holding como aviso, não alerta, se tiver data de término
2026-12-11 | auditoria 14/11-11/12 (Windsor, conta 1956794111415592) | 0 gasto, 2 linhas R$0, campanha PAUSED; EXTRA de 31/10 ainda no prompt (3º aviso); conta original segue fora | mantém: sem gasto não há perfil novo; Allan decide religar após cruzar vendas Kiwify
2026-12-17 | passo 4 (gasto/tráfego) | n=14 inícios, R$ 9,86/início; Windsor 14/11-17/12 só 2 linhas R$ 0,00, campanha PAUSED; decisão: pedir ao Allan confirmar pausa/religar, teto R$ 30 se religar | mantém
2026-12-20 | passo 2-4 (gasto/tráfego) | Windsor 14/11-20/12 igual a 19/12: 2 linhas R$ 0,00, campanha PAUSED, 14 inícios acumulados (R$ 9,86), 0 vendas; EXTRA de 31/10 ainda no prompt (12º aviso) | mantém: sem gasto não há leitura nova; Allan decide religar após cruzar vendas Kiwify
2026-12-29 | passo 2-4 (gasto/tráfego) | Windsor 01-29/12: 0 linhas, campanha PAUSED desde 13/11, 14 inícios acumulados (R$ 9,86), 0 vendas; EXTRA de 31/10 ainda no prompt (21º aviso) | mantém: sem gasto não há leitura nova; Allan decide religar após cruzar vendas Kiwify
