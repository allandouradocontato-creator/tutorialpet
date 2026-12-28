Dados até 2026-12-28 07:10 (Fortaleza) — Zernio (FB, IG; sync 28/12 03:10) e Buffer (TikTok; agregado 28/12 06:59). 28ª edição (anterior 21/12). Amostra pequena: afirmo número, não causa. Posts <24h = parciais.
## 0. ERROS E ESTADO (topo)
- Zernio: 8 posts em erro, todos antigos (mídia inacessível, nenhum novo). Buffer: 0 em erro.
- Agendado FB/IG: 1 par para hoje 28/12 (FB 10:00 "Cachorro gigante cansa mais com a cabeça", IG 11:00); depois nada. 29/12 é dia ímpar (certo).
- Agendado TikTok: só 28/12 10:20 (cartório, 45 s) e 29/12 10:20 ("3 coisas que ninguém te conta", 42 s). 28/12 e 29/12 20:20 e 30/12+ VAZIOS (E342 aberta).
- Gancho "3 coisas" é reprovado (E335) e está agendado 29/12 10:20 (id 6b312bfecd21efd2629bc9dd): listado no plano para a sessão do Allan trocar.
- Preço velho: busca "9,90" no Zernio FB = 0 posts hoje (os 7 de 26-30/11 não aparecem mais). Landing ao vivo: R$ 27 e âncora R$ 97, sem 9,90.
- Buffer: créditos de API = 0, mas leitura e create_post com URL pública funcionam (E316). Não precisa comprar.
## 1. Nossos números
Desde 20/09 (Zernio): FB 193 posts, 35.623 views, 462 curtidas, 102 comentários (inclui da própria página), 2 shares, 213 cliques. IG 165 posts, 11.501 views, 206 curtidas, 95 comentários, 18 shares, 8 salvos.
TikTok (Buffer grátis só lê 31 dias; 28/11-28/12): 34 posts, 8.450 views, 576 reações, 2 comentários, 11 shares, 2,24 s de tempo médio.
| Rede (posts ≥24h) | Views mediana | Retenção | Interação | Seguidores |
|---|---|---|---|---|
| FB 20-26/12 (n4) | 221 | 3,7/7,3/3,6/5,1 s (mediana 4,4) | 1-3 curtidas, 0 share | 21 (20 em 21/12) |
| IG 20-26/12 (n4) | 86 | skip 73/52/58/66% (mediana 62%) | 0-5 curtidas, 0 share | 10 (10) |
| TikTok 21-26/12 (n13) | 158 (últimos 5: 289) | 1,86 s (melhor: 3,3 s) | 3 shares, 0 comentário | sem leitura |
- Parciais 27/12: TikTok gato adulto resgatado (21h) 300 views, 2,05 s; picolé de melancia (11h) 431 views, 1,87 s, 1 share.
- Melhor da semana: TikTok "aluguel com pet e caução" 404 views, 3,3 s, 1 share (vídeo de 51 s). Melhor FB: arranhador 244 views, 7,3 s. Melhor IG: ceia/flores 116 views, skip 58%.
- Contra 14-20/12: IG melhorou (skip 77-79% → 52-66%); FB e TikTok iguais. Views do TikTok subiram de ~143 para 300-435 nos 4 últimos. Sem manifest da branch media (o clone estoura na nuvem, E341): tema e gancho vêm do texto do post.
## 2. Gatilho (regra_mudanca_rapida.md): DISPAROU em FB e TikTok; IG não
FB 3,6 s (24/12) e 5,1 s (26/12) <6. TikTok 3,3/1,8/2,05 s (25-27/12) <4; compartilhamentos 1 em 4 posts = no limite. IG skip 58% e 66% ≤70: abaixo do limite, não dispara. Views acima da meta nas 3 (FB 221≥220, IG 86 mediana de 4, TikTok 289≥200; IG 113-116 nos 2 últimos).
Causa de processo AINDA aberta: roteiro_video.py segue pedindo 30 a 45 s e os vídeos agendados têm 42 e 45 s; E312-E315 vencidas há 6 dias sem evidência. Plano: data/social/plano_de_mudanca_2026-12-28.md (E343-E345, dono novo: Operação).
## 3. Horários (Fortaleza; grade igual seg-dom: n por dia da semana é 1-5, ruído)
| Rede | Melhor 1 | Melhor 2 | Mudar? |
|---|---|---|---|
| FB | 10:00 | 14:00 | Não (10:00 em dia par; Zernio best_time n≤2, inconclusivo) |
| IG | 11:00 | 20:00 | Não (11:00 fixado; Zernio n≤5, inconclusivo) |
| TikTok | 10:20 | 14:20 (20:20 como 3º) | Não: 27/12 20:21 teve 431 views em 11h contra 300 do 10:21, n1 |
- Nunca duas redes no mesmo minuto: 10:00 FB, 10:20 TikTok, 11:00 IG, 14:00 FB, 14:20 TikTok, 20:00 IG, 20:20 TikTok.
## 4. Hashtags e legenda (mantidos; fontes não reabertas hoje)
- IG 3-5 (limite 5: https://tecnoblog.net/noticias/instagram-limita-numero-de-hashtags-em-posts/), TikTok 3-5, FB 0-3 (https://metricool.com/how-many-hashtags-to-use/). Horários públicos globais: https://sproutsocial.com/insights/best-times-to-post-on-social-media-pt_br/. Sem fonte aberta nova sobre páginas pet BR.
- Pergunta na legenda: 0 comentário de terceiro em 3 conteúdos (E338). Troca: enquete de 1 palavra; 3 modelos por rede em config/estrategia_social.yaml.
## 5. Interação e isca (ESTADO verificado hoje)
- Landing sozinho.tutorialpet.com.br: 200, R$ 27 (13 menções) e R$ 97 riscado, sem 9,90. /7-erros.pdf 200. /guia.html 200 (pelo curl; o primeiro teste deu 403 do firewall, repetição 200); captura/guia.html no repo do app existe, não é caminho público.
- ManyChat GUIA: suspenso por decisão do Allan (21/10); fluxo e DM não checáveis da nuvem (sem PC). Upsell R$ 47 não conferido. Brevo transacional: sem teste daqui; não é pendência enquanto a isca estiver suspensa.
- 5 perguntas por tema do lote 28-30/12: config/estrategia_social.yaml, rodada_2026_12_28.
## 6. Painel (meta até 11/01; hipótese, sem promessa)
FB: views ≥220, tempo ≥5 s, 1 share/semana, 1 comentário de terceiro/semana, 23 seguidores. IG: views ≥100, skip ≤65%, 1 share ou salvo/semana, 1 comentário de terceiro/semana, 12 seguidores. TikTok: views ≥250, tempo ≥3 s, 1 share a cada 4 posts, 1 comentário/semana, seguidores (TikTok Studio).
Troca de gancho/CTA/horário: regra_mudanca_rapida.md (teste ≤3 dias, leitura 24h).
## 7. Decisões do Allan (reais)
Nenhuma nova. Pedido de 21/12 (7 posts FB com 9,90) não se sustenta: 0 posts achados hoje. Compra de créditos do Buffer (E339) dispensável: leitura e agendamento por URL pública funcionam.
## 8. Sem dado
Seguidores e cliques do TikTok; ManyChat e Brevo ao vivo; cliques por UTM; manifest da media; melhor dia da semana; vídeo curto (nenhum saiu: 8 dias após a ordem de 15-25 s).
