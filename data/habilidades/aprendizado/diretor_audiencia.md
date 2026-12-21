# Aprendizado: diretor_audiencia

Agente: data/painel/agentes/diretor_audiencia.md (contrato de 22/10/2026). Uma linha por rodada. Número ruim = troca de jogada na mesma rodada.

| data | jogada | resultado (n, métrica) | mantém/altera/descarta |
|---|---|---|---|
2026-11-08 | decisão: nuvem tenta antes de pedir PC; E213 -> E218 por clone parcial | n=1 bloqueio técnico | mantém decisão, troca método
2026-11-09 | decisão: dado novo (atum gato) vira T2; recortes medem em 24 h | n=3 sync | mantém
2026-11-10 | decisão: recorte legenda queimada PERDEU, T2 gato único teste | n=4 sync | mantém método
2026-12-15 | regra aplicada: corte com critério fixo da ficha (FB >= 21 ou terceiro 1), sem mudar rota no corte | FB 20, IG 10, terceiro 0 (n=1 follow) | NEUTRO; mantém v2, altera fechamento (pergunta de 1 palavra, E292); ler 17/12
2026-12-16 | regra aplicada: economia (diretor_base 8): nada mudou desde a ficha de 15/12, só leitura de Zernio e linha no log | FB 20, IG 10, terceiro 0, DM 0 (n=0 mudanças) | mantém; corte 17/12
2026-12-17 | diretor_audiencia: corte 17/12 NEUTRO, v2 segue, plano B 19/12 | FB 20, IG 10 | mantém
2026-12-18 | diretor_audiencia: corte 19/12 vira NEUTRO sem teste (sem pacote FB/IG), corte válido 21/12, E304/E305 | FB 20, IG 10 | mantém
2026-12-21 | corte 21/12 NEUTRO: a enquete aprovada em 19/12 não entrou na legenda; aprovar o texto ANTES de o post ser criado (E318), não depois | FB 20, IG 10, terceiro 0 | altera
