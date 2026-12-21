Dados até 2026-12-21 07:15 (Fortaleza) — Zernio (FB, IG; sync 21/12 06:17) e Buffer (TikTok; agregado atualizado 20/12 14:08). 27ª edição (anterior 14/12). Amostra pequena: afirmo número, não causa. Posts <24h = parciais.
## 0. ERROS E ESTADO (topo)
- Zernio: 8 posts em erro antigos (mídia inacessível), nenhum novo. Buffer: 0 em erro na janela 07-22/12.
- FB/IG: 0 agendados agora; 21/12 é dia ímpar (certo). O 22/12 fica com o Agendador das 08:15 (E311).
- TikTok agendado: 21/12 10:20 (cachorro resgatado) e 22/12 10:20 (dois gatos comendo); mídias 200. Depois de 22/12: nada.
- Preço velho: 7 posts do FB de 26-30/11 com "9,90" seguem no ar (checado hoje no Zernio).
## 1. Nossos números
Desde 20/09 (Zernio, inclui comentários da própria página): FB 190 posts, 34.921 views, 455 curtidas, 99 comentários, 2 shares, 0 salvos, 211 cliques. IG 162 posts, 11.207 views, 199 curtidas, 92 comentários, 18 shares, 8 salvos.
TikTok (Buffer grátis só lê 31 dias; 21/11-21/12): 19 posts, 4.907 views, 323 curtidas, 1 comentário, 7 shares, tempo médio 2,86 s.
| Rede (posts ≥24h) | Views mediana | Retenção mediana | Interação | Seguidores |
|---|---|---|---|---|
| FB 14-18/12 (n4) | 131 (sem post de 14/12, anômalo: 223) | 3,2 s (sem o de 14/12) | 2 curtidas, 0 share | 20 (20 em 14/12) |
| IG 14-18/12 (n4) | 50 | skip 60% (os 2 últimos: 79%) | 3 curtidas, 1 share | 10 (10) |
| TikTok 14-19/12 (n6) | 154 | 1,96 s | 3 shares, 1 comentário | sem leitura |
- Parciais (~21h, 20/12): FB 208 views/3,7 s; IG 48/skip 77%; TikTok 65/2,0 s.
- Contra 08-12/12: views FB 223→131, IG 99→50, TikTok 269→154; TikTok 3,0→2,0 s. Menos posts em FB/IG, não dá para isolar causa.
- Tema/gancho: melhor TikTok do mês = cachorro gigante "quer gastar energia, assiste isso" (741 views, 2 shares, 2,3 s). Melhor IG de 14-20 = gato e plantas (108, skip 52%). Sem meme curto no período: vídeos de 36 a 57 s, CTA = artigo.
## 2. Gatilho: DISPAROU nas 3 redes
FB 3,7 e 3,2 s (<6) nos 2 posts de 18-20/12; IG skip 77% e 79% (>70); TikTok 18-20/12 com 1,7/2,5/2,0 s (<4) e 1 share em 3. Plano: data/social/plano_de_mudanca_2026-12-21.md (E312-E315).
Causa de processo achada: o gerador (agents/03_content_writer/roteiro_video.py) ainda pede vídeo de 30 a 45 s; a ordem de encurtar (16/10 e 27/10) não chegou a ele.
## 3. Horários (Fortaleza; mesma grade seg-dom: n por dia da semana é 1-9, ruído)
| Rede | Melhor 1 | Melhor 2 | Base (views, mediana) | Mudar? |
|---|---|---|---|---|
| FB | 10:00 | 14:00 | 10h 226 (n8), 14h 293 (n4), 19h 211 (n6) | Não: FB segue 10:00 em dia par |
| IG | 11:00 | 20:00 | 11h 69 (n7), 15h 115 (n4), 20h 121 (n6) | Não: 11:00 fixado pelo Allan |
| TikTok | 10:20 | 14:20 | 10-11h 170 (n10), 12-15h 341 (n3), 19-20h 152 (n5) | Sim, hipótese: 2º vídeo às 14:20 em vez de 20:20 |
- Nunca duas redes no mesmo minuto: 10:00 FB, 10:20 TikTok, 11:00 IG, 14:00 FB, 14:20 TikTok, 20:00 IG.
## 4. Hashtags e legenda
- IG 3-5 (limite 5: https://tecnoblog.net/noticias/instagram-limita-numero-de-hashtags-em-posts/), TikTok 3-5, FB 0-3 (https://metricool.com/how-many-hashtags-to-use/).
- Público (global, não é Brasil): FB ter/qua 12-20h, IG ter 13-19h e qua 12-21h, TikTok ter 14-18h e qua 13-20h (https://sproutsocial.com/insights/best-times-to-post-on-social-media-pt_br/). Sem fonte nova com número sobre páginas pet BR.
- 3 modelos por rede em config/estrategia_social.yaml, com @vetnatasha (regra de ouro 50) e o CTA fixo do artigo.
## 5. Interação e isca (estado, nada a criar)
- Publicado: landing 200 com R$ 27 (âncora R$ 97); /7-erros.pdf 200 (PDF); /guia.html 200 (o caminho /captura/guia.html dá 404).
- ManyChat GUIA: suspenso por decisão do Allan (21/10, isca descartada). Fluxo e texto da DM sem teste daqui (sem PC). Upsell R$ 47 não conferido.
- Brevo transacional: 17 Retomada diz que não há; sem teste daqui. Não é pendência enquanto a isca estiver suspensa.
- 5 perguntas por tema do lote (21-22/12): config/estrategia_social.yaml, perguntas_lote_2026_12_21.
## 6. Painel (meta até 04/01; hipótese, sem promessa)
FB: views ≥220, tempo ≥5 s, 1 share/semana, 1 comentário de terceiro/semana, 23 seguidores.
IG: views ≥100, skip ≤65%, 1 share ou salvo/semana, 1 comentário de terceiro/semana, 13 seguidores.
TikTok: views ≥200, tempo ≥3 s, 1 share a cada 4 posts, 1 comentário/semana, seguidores (ler no TikTok Studio).
Troca de gancho/CTA/horário: regra_mudanca_rapida.md (teste ≤3 dias, leitura 24h).
## 7. Decisões do Allan (reais)
1) 7 posts do FB com R$ 9,90: apagar (recomendado; o checkout antigo foi desativado) ou editar.
2) Thor EP1 v8 (formato curto de FB/IG, parado esperando OK): aprovar, pedir ajuste, ou seguir com reaproveitados.
## 8. Sem dado
Seguidores e cliques do TikTok; ManyChat e Brevo ao vivo; cliques por UTM; melhor dia da semana; desempenho de vídeo curto (nenhum saiu).
