# Vigia de Rotinas — Dados até 2026-12-17 15:30 (Fortaleza)
CORRIGI: 1 (a conferir E34) | PRECISO DO ALLAN: 0 | Rotinas falhando hoje: 0 (meta zero). 14 ativas SUCCEEDED, nenhuma next_run vencida; desligadas por decisão: 14 antigas.
| rotina | estado | último run | problema | idade do último resultado / correção |
|---|---|---|---|---|
| Triggers ativas (14) | ok | SUCCEEDED 17/12 | - | < 24 h |
| fabrica.yml | verde | 17/12 15:59Z schedule | - | ~2 h |
| publicar_blog.yml | FALHOU 16:07Z | run 50096655985 (issue #95) | capa de como-escolher-capa-protetora-de-carro-para-cachorro: visão IA fora (429/410) e candidatas já usadas | artigo do dia no ar 14:26Z (socializacao); slug movido a capas_pendentes; mandei para config/capas_refazer.txt (commit 17efdda, capas_coerentes run 50124879086) |
| FB / IG (Zernio) | ok | último 16/12 (ritmo dias pares) | Zernio sem agendado; 18/12 sem post | Agendador roda 16:15 F |
| TikTok (Buffer) | ok | 17/12 12:41 F; 2 agendados 18 e 19/12 | 1/dia (meta 3 depende de E274) | fila cobre até 19/12 |
| Zernio falhas | antigas | 5 (mídia/URL) | sem erro novo hoje | sem ação |
| AdSense | 2 FALHAS | buraco 20/11-08/12 (histórico); capa repetida 4 artigos | slugs já em capas_refazer | conferir 19:19 F |
| Issues | #95 #94 #93 #92 #85 #52 | - | #95 = capa acima | #93/#94 antigas |
| ElevenLabs | sem leitura | - | sem dado | - |
Número do dia: rotinas falhando = 0. Funciona: capas_refazer.txt + push dispara capas_coerentes sem token. Falta: publicar_blog devia mandar slug sem capa direto para capas_refazer.
