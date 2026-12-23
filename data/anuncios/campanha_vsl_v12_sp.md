# Campanha Meta Ads — Sozinho em Casa, VSL v12 (preparada em 28/10/2026, aguardando "pode" do Allan)
Fonte das regras: biblioteca/habilidades/trafego_meta_ads.md + anuncios_meta_decisao.md + marketingskills/ads/references/meta-andromeda-playbook.md.
Conta de anúncios 1213984913380523 (Allan Dourado) · Página Tutorial Pet 1251330151406637 · Pixel 2135885120651427 · Landing https://sozinho.tutorialpet.com.br (R$ 27, garantia 14 dias).

## Estrutura (1 campanha, 1 conjunto, 2 anúncios)
- Campanha: "Sozinho em Casa - VSL v12 - SP apartamento - teste 3 dias" · objetivo OUTCOME_SALES · criada PAUSADA.
- Conjunto: otimização INITIATE_CHECKOUT (pixel 2135885120651427; a Kiwify dispara InitiateCheckout e Purchase; histórico: 10 checkouts em 28 dias, 0 compras — Purchase ainda não tem dado para o Meta aprender). Posicionamentos: Reels + Feed (FB/IG); Audience Network desligado. Orçamento R$ 30/dia × 3 dias = R$ 90 (teto da faixa 10–30/dia da skill). Início/fim fixos (3 dias).
- Público (pedido do Allan 25/10 + 28/10): Brasil, estado de São Paulo (RMSP prioridade), 25–55, público Advantage+ com sinais: Cães, Adestramento de cães, Petz/Cobasi/Petlove, Comportamento animal. "Apartamento" não é interesse confiável no Meta: quem seleciona o apartamento é o CRIATIVO (vizinho reclamando, corredor, porta do apartamento) — playbook Andromeda: "creative is the targeting".
- Anúncio A (problema): texto "Travesseiro virou confete, sofá arranhado e o vizinho reclamando do latido? O Sozinho em Casa é um plano de 14 dias de atividades práticas, com app que ajusta os exercícios ao porte, à raça e ao temperamento do seu cachorro. R$ 27, pagamento único. Garantia de 14 dias: fez o plano e não gostou? Devolvemos tudo." · Título "Sozinho em Casa: manual + app, R$ 27" · Botão COMPRAR AGORA.
- Anúncio B (benefício): texto "Em 14 dias, o latido acaba, o vizinho sossega e você sai de casa em paz. Sozinho em Casa: manual + aplicativo, R$ 27 (de R$ 97), pagamento único, garantia de 14 dias sem perguntas." · Título "Plano de 14 dias com app · R$ 27" · Botão COMPRAR AGORA.
- Vídeo: VSL_A_Instagram_v12_tarja_produto_genero_neutro.mp4 (62,7 s, 9:16) — URL pública: https://raw.githubusercontent.com/allandouradocontato-creator/tutorialpet/media/anuncios/VSL_A_Instagram_v12_tarja_produto_genero_neutro.mp4 · capa: .../anuncios/VSL_A_v12_thumb_duda.jpg
- UTM: utm_source={{site_source_name}}&utm_medium=paid&utm_campaign=sozinho_vsl_v12_sp&utm_content={{ad.name}}
- Conformidade: sem "resolve ansiedade de separação", sem "seu cachorro tem…", sem saúde; Duda é IA fotorrealista → marcar "conteúdo gerado por IA" no Gerenciador antes de ativar.

## Critérios de leitura (regra anuncios_meta_decisao, 1 decisão por leitura, diário)
- Gastou R$ 54 (2× preço) sem venda e CTR abaixo da mediana da conta → pausar o anúncio.
- CPM normal e checkout sem venda → problema é landing/oferta, não o anúncio.
- Frequência > 3 e CTR caindo 1/3 → fadiga → criativo novo (não subir verba).
- Desvio combinado em 20/10: ≥ 100 visitas reais e 0 vendas em 3 dias → preço cai para R$ 17 por 3 dias.

## Bloqueio atual
Windsor: "Write actions are disabled" para allandouradocontato@gmail.com. Para o Claude criar a campanha pausada pela API, o Allan liga em https://onboard.windsor.ai/app/settings/account → "Enable write actions for Claude, ChatGPT & API". Alternativa: Claude cria no Gerenciador pelo navegador.

## Criada PAUSADA em 28/10/2026 (Sonnet, via Windsor, conta 1213984913380523)
- Campanha 120253387444780134 · Conjunto 120253387467550134 (R$ 30/dia, 28/10 20:00 → 31/10 23:59 -0300) · Vídeo 2094964854494207
- Anúncio A 120253387470430134 (VSL_A_v12_ad_A_problema) · Anúncio B 120253387471630134 (VSL_A_v12_ad_B_beneficio) · ambos status PAUSED (effective_status IN_PROCESS = Meta processando o criativo).
- Ajustes exigidos pela API: custom_event_type = INITIATED_CHECKOUT (não INITIATE_CHECKOUT); com Advantage+ o controle de idade máxima é 65, então age_min 25 / age_max 65 com age_range [25,55] como SUGESTÃO.
- Interesses (Cães, Adestramento, Petz/Cobasi/Petlove) NÃO aplicados: o Windsor não busca IDs de interesse e a API exige ID. O conjunto roda com Advantage+ aberto (São Paulo, 25-55 sugerido); o criativo faz a segmentação (playbook Andromeda). Se o Allan quiser sinais de interesse, adicionar no Gerenciador.
- BRAZIL_REGULATION / identidade verificada: a API NÃO pediu nada ao criar o conjunto (sem erro "Advertiser is missing").
- Nada ativado. Pendências só do Allan: marcar "conteúdo gerado por IA" nos anúncios; conferir pagamento/saldo; ativar.

## Landing publicada em 28/10/2026 (commit 228ccf0, repo sozinho-em-casa-app)
- Aplicados os 8 itens do plano; VSL v12 reencodada (720x1280, CRF 26, 8,5 MB) em landing/vsl-v12.mp4; 3 telas do app em landing/fotos/app-tela-1..3.png; Shopee removida; rodapé com razão social + CNPJ 65.211.970/0001-81 + e-mail.
- Fonte da frase sobre ansiedade de separação: PubMed 18672155 (só o resumo foi lido; afirma "especialmente prevalentes", sem número). A PMC8868415 bloqueou leitura (reCAPTCHA) e não foi usada.
- Tela do plano do app capturada rolada para não exibir o cartão "Sinais de ansiedade de separação" (evita afirmar algo sobre o cachorro).
- ATENÇÃO (decisão do Fable mantida, mas conferir): o texto do anúncio e da landing diz que o app ajusta ao porte, "à raça" e ao temperamento, porém o onboarding do app pergunta porte, fase, energia e temperamento (não raça).

## Estado conferido em 28/10/2026 ~16:25 (plano B, Sonnet; leitura via get_data)
- REGIÃO CORRIGIDA: a key 3864 gravada no create era Massachusetts/US (o Windsor não devolve o nome no create). Tentadas as keys 474, 473, 475, 472, 476, 471 em update_adset: todas recusadas pelo Meta com "Regiões não são suportadas no país selecionado" (code 100, subcode 1487130); nenhuma foi gravada. Fallback decidido pelo Fable aplicado: geo_locations.countries ["BR"] (Brasil inteiro). Lido de volta: {"countries":["BR"],"location_types":["frequently_in","home","recent"]}. SP-only NÃO foi obtido: para restringir a SP o Allan escolhe "São Paulo" no Gerenciador (Conjunto > Público > Locais), 1 clique.
- Conjunto 120253387467550134: PAUSED, R$ 30/dia (3000), 28/10 23:00Z → 01/11 02:59Z (20:00 → 23:59 -03), INITIATED_CHECKOUT pixel 2135885120651427, Reels+Feed FB/IG, Advantage+ idade 25-65 com sugestão 25-55.
- Conversion domain tutorialpet.com.br aplicado nos 2 anúncios (update_ad OK).
- Anúncio A 120253387470430134: criativo novo 1820010209034624 (texto "porte, à energia e ao temperamento"); lido de volta: body novo, título, CTA SHOP_NOW e destino com utm_content=ad_a mantidos; PAUSED, effective_status PENDING_REVIEW (revisão normal do Meta).
- Anúncio B 120253387471630134: sem "raça" no texto; destino com utm_content=ad_b; PAUSED.
- Landing (commit f2258ec): "à raça" → "à energia" (meta, hero, card do app; 0 ocorrências de "raça" na página publicada), eyebrow "Em 1 minuto", title "Sozinho em Casa — manual + app, R$ 27". Frase de ansiedade de separação MANTIDA com PubMed 18672155: o estudo finlandês (Salonen 2020, Sci Rep) não pôde ser lido (nature.com fora da lista; resumos em portais não trazem a % de separação; só 32% para ruídos), então não foi citado número.
- Nada ativado. Só o Allan: marcar "conteúdo gerado por IA", conferir pagamento/saldo, (opcional) restringir o local a São Paulo, ativar.

## Região SP corrigida e conferida em 28/10/2026 16:17 (Sonnet)
- Conjunto 120253387467550134 agora: geo_locations.regions [{key 460, name "São Paulo (state)", country BR}] (lido de volta; substitui o fallback Brasil inteiro). Orçamento 3000, PAUSED, início 28/10 23:00Z.
- Mapa de keys de região do Meta (BR) lido na API: Ceará 443, Piauí 453, Rio Grande do Sul 456, São Paulo (state) 460, Goiás 462. (Deduzido pela ordem alfabética; 471-476 e 3864 pertencem a outros países; 3864 = Massachusetts/US.)
- Atenção na leitura: o Windsor guarda em cache a resposta de consultas IDÊNTICAS (mesmos campos/filtros/período); para ler o estado novo depois de um update, mudar a lista de campos ou o date_preset.
- Pendência única: rótulo "conteúdo gerado por IA" nos 2 anúncios (só pelo Gerenciador, perfil Allan Dourado). Regra 26: não ativar antes. Depois: ativar campanha+conjunto+2 anúncios e religar o Auditor (trig_019JjHRfcjsdBSoWXLQiddsG, 09:34 Fortaleza).

## ATIVADA em 28/10/2026 16:40 (ordem do Allan: "ative assim mesmo", sem rótulo de IA)
- enable_adset 120253387467550134 e enable_campaign 120253387444780134 executados (Windsor). Leitura: os 2 anúncios passaram de ADSET_PAUSED para ACTIVE/ACTIVE (pais ativos). Início da veiculação 28/10 20:00 (-03), fim 31/10 23:59.
- Rótulo "conteúdo gerado por IA": caixa não encontrada pelo Allan (editor em massa e edição); pesquisa indica que só é obrigatória em anúncio político e que, em comercial no Brasil, o Meta pode não oferecê-la. Exceção à regra 26 autorizada pelo Allan. Frase "Duda é personagem criada com IA" proposta e NÃO aplicada.
- Auditor de Anúncios religado (trig_019JjHRfcjsdBSoWXLQiddsG, cron 09:34 Fortaleza, próxima 29/10 09:34).
- Pendente só do Allan: verificação de organização (CNPJ) no Meta, saldo/pagamento.

## Atualização 28/10/2026 17:20
- Meta aprovou os 2 anúncios (e-mail 16:34). Veiculação programada a partir de 28/10 20:00 (-03).
- Verificação de organização enviada pelo Allan (CNPJ + contrato social); status "em andamento" (análise leva algumas horas). Atenção: nome comercial cadastrado ficou "allan dourado", não a razão social — se recusar, reenviar com "Dourado Falcão Educação Corporativa LTDA".
- E-mail do domínio para a verificação: Cloudflare Email Routing ativado em tutorialpet.com.br (3 MX Cloudflare, DKIM; MX nulo "." e SPF "-all" antigos removidos/substituídos; catch-all → Gmail do Allan, ativo). O código do Meta chegou na conversa "Facebook" da caixa de entrada.
- Pendente só do Allan: saldo/forma de pagamento da conta de anúncios.

## Atualização 29/10/2026 (execução do plano_execucao_sonnet_2026-10-29_checkout.md, itens 1-2; item 3 NÃO: verba segue R$ 30/dia)
- ~11:40 Kiwify (produto "Sozinho em Casa" R$ 27, link NcQChat): produto renomeado para "Sozinho em Casa — Manual + Aplicativo (plano de 14 dias)". Feito.
- ~11:50 Order bump "Kit Rotina Pré-Saída R$ 19,90" removido do produto (Configurações > Order bump: "Não há nenhum order bump"). Feito. O produto Kit continua existindo; para voltar é só re-adicionar.
- ~11:55 Checkout A (builder): texto no topo "R$ 27 à vista · pagamento único · Garantia de 14 dias (o tempo do plano inteiro). Acesso imediato ao app e ao manual." Salvo e visível no checkout ao vivo. O builder da Kiwify não tem resumo de valor nem selo pronto de garantia com esse texto; usei o componente Texto.
- Pix pré-selecionado: NÃO existe configuração na Kiwify (cartão fica como padrão; Pix é a 3ª aba). Não feito. Parcelamento "6x de R$ 5,07" continua aparecendo no cartão (config "Até 12x").
- Recuperação de carrinho: a Kiwify só oferece o "Agente recuperador de vendas" (IA que contata leads, 0/6 campos de treino preenchidos). Liguei e desliguei na hora, para não deixar uma IA sem treino falando em nome da marca. Não ligado. Decisão do Allan.
- Obs.: "Disparar Purchase ao gerar Pix" está desligado (evento só dispara na compra paga). Não mexi.
- Verificação 390×844: playwright da nuvem recebe checkout em inglês/dólar (IP dos EUA), então a conferência foi na janela do Chrome do Allan (visão desktop): título novo, texto R$ 27 + garantia visíveis, bump sumido.
- ~12:00 Meta (Windsor update_adset 120253387467550134): Instagram Feed removido. Lido de volta (campos diferentes): publisher facebook+instagram, facebook_positions [feed, facebook_reels], instagram_positions [reels], SP (460), idade 25-65 (sugestão 25-55), advantage_audience 1; orçamento diário R$ 30 e fim 01/11 02:59Z intactos; status IN_PROCESS (revisão da alteração).
- Próximo: leitura 30/10 09:00 (checkouts × Pix/pedidos Kiwify × compras). Auditor 09:34. Regra do R$ 17 segue suspensa até lá.

## Atualização 29/10/2026 ~12:15 (plano_execucao_sonnet_2026-10-29_bonus.md)
- Item 1 FEITO: topo do Checkout A em linhas: "R$ 27 à vista · pagamento único · Acesso imediato ao app e ao manual." / "Bônus incluído: Kit Rotina Pré-Saída (R$ 19,90) — grátis nesta compra." / "Garantia de 14 dias (o tempo do plano inteiro)." Conferido ao vivo em pay.kiwify.com.br/NcQChat.
- Item 3 FEITO (verificado no manual "Sozinho em Casa.pdf": cap. 4 "Dessensibilização, contracondicionamento e degraus", citações [1][2][4] e lista de Referências): 4ª linha no checkout "Manual baseado em dessensibilização sistemática e contracondicionamento, com referências da literatura veterinária." (não usei "comportamentalistas": o manual cita literatura veterinária comportamental, não afirma uso por comportamentalistas).
- Item 2 PARCIAL: na Área de Membros do Sozinho em Casa criei o módulo "Bônus: Kit Rotina Pré-Saída" e o conteúdo "Kit Rotina Pré-Saída — Faro, Recheios e Planner de 14 Dias" (título + texto) como RASCUNHO ("Não publicado"). FALTA anexar o PDF (repo sozinho-em-casa-app/ebook/Kit Rotina Pre-Saida.pdf, 447 KB, cópia limpa em /mnt/user-data/outputs/Kit Rotina Pré-Saída.pdf) e publicar. O upload pelo Chrome foi recusado pela ferramenta (arquivo fora das pastas liberadas da sessão). Não contornei. Enquanto não publicar, o bônus prometido no checkout NÃO é entregue ao comprador: urgente antes de a 1ª compra acontecer.
- ~12:35 Item 2 CONCLUÍDO: o Allan autorizou a liberar pasta; o upload só foi aceito a partir da pasta de trabalho do repo (cópia temporária, já apagada). PDF "Kit Rotina Pré-Saída.pdf" (0,45 MB) anexado ao conteúdo do módulo bônus, liberação imediata, e módulo/conteúdo PUBLICADOS (selo "Publicado"). Bônus prometido no checkout agora é entregue. Cópia do PDF também ficou em Downloads do Allan.

## Análise da VSL (Fable, 29/10/2026 12:00) — acumulado 28/10 20:00 → 29/10 12:00, mesmo vídeo (62,7 s) nos 2 anúncios
- A (problema): 747 imp · 641 plays (86%) · 25%=108 (17% dos plays) · 50%=37 (6%) · 75%=14 · 100%=10 (1,6%) · média 9 s · 41 cliques (CTR 5,5%, CPC 0,37) · 28 LPV (68%) · 1 checkout (3,6% da LPV) · R$ 15,26.
- B (benefício): 343 imp · 307 plays (90%) · 25%=49 (16%) · 50%=26 (8,5%) · 75%=9 · 100%=7 (2,3%) · média 9 s · 28 cliques (CTR 8,2%, CPC 0,32) · 21 LPV (75%) · 3 checkouts (14% da LPV) · R$ 9,00.
- Leitura: 83% saem antes dos 15 s; só 2% veem o fim (preço/garantia/produto). Mas há MAIS cliques (41/28) do que pessoas que chegam a 50% do vídeo: o clique acontece nos primeiros 15-30 s. O anúncio funciona como gancho + texto, não como VSL; quem vende é a landing. O que o vídeo diz depois dos 30 s quase ninguém vê.
- B ganha em todas as 5 métricas (CTR, CPC, LPV%, checkouts, custo/checkout 3,00 vs 15,26) com 40% da verba; Meta ainda entrega mais para A (defasagem). n pequeno, regra da ficha (R$ 54 sem venda) não atingida: NÃO pausar A hoje; se amanhã 09:00 a vantagem de B se mantiver, pausar A.
- Sem telemetria do vídeo da landing (a VSL de verdade): só sabemos LPV→checkout 8% (49→4). Proposta: eventos de progresso do vídeo (25/50/75/100) na landing para o Meta/GA, sem mudar nada visível. Decisão do Allan.
- Próximo criativo (só depois da leitura de 30/10, nunca em cima do sinal limpo): versão curta 30-35 s com preço R$ 27 + "manual + app" + garantia em tarja já nos primeiros 5 s (quem clica cedo chega ao checkout sabendo o preço), cenas ≤1,5 s, mesmo gancho dos 3 primeiros segundos do v12 (o play rate de 86-90% diz que a capa/abertura funciona).
- 29/10 12:15 (Fable): Chrome passou a acessar a conta de anúncios. Causa: Business Suite do Chrome logado só como perfil do Instagram (erro ig_no_ad_account). Solução: Business Suite > avatar (canto sup. direito) > "Log in with another account" > "Continuar com Facebook" (sessão do facebook.com já era do Allan; sem senha). Gerenciador de Anúncios (act=1213984913380523) e Gerenciador de Eventos (pixel 2135885120651427) abertos no Chrome. Observado no Gerenciador: faixa "A verificação poderá ser necessária em breve" (Iniciar verificação) — a verificação de organização já foi enviada em 28/10; não clicar de novo.

## 29/10/2026 — Telemetria da landing (A) e criativo v13 (B) — Sonnet 5.5
- A: landing sozinho.tutorialpet.com.br agora dispara VSL_Play, VSL_25, VSL_50, VSL_75, VSL_100 (fbq trackCustom, 1x cada, content_name=vsl_v12). Testado com playwright (stub de fbq) e confirmado no ar via curl. Nada visível mudou. Ler no Gerenciador de Eventos (pixel 2135885120651427).
- B: VSL_A_v13_curto_preco_cedo.mp4 (9:16, 40,8 s, ~13 MB) em Downloads\VSL_Sozinho_em_Casa\ (vozes novas em \vozes\vsl_v13_voz_01..06). Voz Marianne (ElevenLabs, Eleven v4, 6 blocos). Duda: reaproveitados os clipes HeyGen VSL_A1 (0-3 s, canto da tela) e VSL_A5 (final, 5 s) com o áudio original deles — nenhum crédito HeyGen gasto. Blocos de voz 01 e 06 gerados mas não usados (a fala do Duda original cobre gancho e CTA). Ficou 41 s e não 32 s porque a voz natural (sem acelerar) dura 32 s só nos blocos do meio.
- Pendente: confirmar que a fala do A5 ("Toque no botão e comece o dia 1…") serve; não foi publicado no Meta (sem anúncio novo). Se virar anúncio C: copy B, utm_content=ad_c.

## 29/10/2026 13:00-13:15 — v13 corrigido, público e anúncio C (Sonnet 5.5, autorizado pelo Allan 12:58)
- Diagnóstico do público (Fable, 12:53): conjunto estava em estado de SP inteiro, 25-65, Advantage+ audience ON, sem interesses; 73% da entrega foi 65+ (825/1.138 impr.), 3 de 4 checkouts também; 0 compras. "Apartamento + cachorro + SP" não estava no targeting.
- Mudança (13:08, update_adset via Windsor): age 25-54 fixo, advantage_audience=0, interesses Cachorro (6003273259643), Adestramento de cães (6003545396227), Dogs (animals) (6003332344237), região SP (460) location_types home+recent, posições FB feed + FB reels + IG reels. IDs lidos da interface do Gerenciador. NÃO feito: restringir a capital/região metropolitana (precisa das chaves de cidade; fica para a próxima rodada). Conjunto/anúncio B entraram em nova análise do Meta por causa da edição. Windsor ainda mostra o targeting antigo (cache, plano grátis): conferir amanhã 09:00 pelo campo adset_targeting.
- v13 refeito: gancho com susto na lente (clipe 12879576 de 3,0 s a 5,3 s, tela cheia, sem Duda), voz 01 energética + latido (1,4 s), música gr0za com ducking, banidos fora (vizinho_13/14/15, cachorro_01/07, cachorro_04 → entrou cachorro_24 xixi), Duda só no final (A5, fala "Toque no botão e comece o dia um"). 42 s. Arquivos: Downloads\VSL_Sozinho_em_Casa\VSL_A_v13_curto_preco_cedo.mp4 e media/anuncios/ (+ thumb VSL_A_v13_thumb_susto.jpg).
- Anúncio C criado e ATIVO: VSL_A_v13_ad_C_preco_cedo, id 120253403138820134, vídeo Meta 1640397570885825, copy do B, título "Plano de 14 dias com app · R$ 27", botão Comprar agora, utm_content=ad_c (utm_campaign=sozinho_vsl_v12_sp, igual ao B). Anúncio A (id 120253387470430134) PAUSADO. B (id 120253387471630134) segue. Verba R$ 30/dia inalterada.
- Leitura 30/10 09:00: B × C (checkout/LPV, CTR, retenção), eventos VSL_* no Gerenciador de Eventos (pixel 2135885120651427).

## 30/10/2026 11:00-11:30 — leitura ~39 h, público, conjunto do C, checkout (Fable 5.1, autorizado pelo Allan)
- Leitura 28/10 20h → 30/10 10h (Windsor cache, plano grátis): gasto R$ 42,23 · 1.736 impr. · 77 cliques no link (R$ 0,55) · 64 visitas (R$ 0,66) · 4 checkouts iniciados (R$ 10,56) · 0 vendas (Kiwify confirmado: 0 pagas, 0 Pix pendente). Topo bom (CPM ~R$ 24, CTR 4,4%, 83% clique→visita); landing→checkout 6%; checkout→compra 0/4 = gargalo é o checkout, não o anúncio.
- Efeito da mudança de público de 29/10 13:08: composição OK (0 entrega acima de 54 anos desde então), mas desempenho piorou no período curto: CPM R$ 20,90→27,50, CTR 4,8%→2,8%, custo/visita R$ 0,52→1,20, 0 checkouts em 13 visitas. Ressalvas: conjunto voltou à análise (13h-21h gastou R$ 3), aprendizado reiniciou, período pegou madrugada. Algoritmo trocou "clique barato" de mulheres 65+ por homens 25-34 (50% da verba de hoje, CTR 1,5%); mulheres 25-54 recebem ~26% e clicam 2,8%. Em toda faixa mulher clica mais que homem.
- Anúncio C NÃO estava sendo testado: R$ 0,83 e 56 impr. em ~18 h (Meta entregava tudo pro B). Verba subentregando (29/10: R$ 20,64 de 30).
- DECISÕES do Allan: preço FICA em R$ 27 (cogitou R$ 17, Claude analisou: funil quebra no checkout, não no preço; 65+ não compra; se um dia baixar, ancorar "R$ 27 riscado → novo preço" e nunca só trocar o número, porque os vídeos falam "vinte e sete reais"). Regra dos 100 visitas/R$ 17 (20/10) permanece como estava.
- Executado 11:15-11:25 (Windsor): conjunto novo 120253418313330134 "SP mulheres 25-54 caes - Reels+Feed - C v13" (R$ 10/dia, mulheres 25-54, mesmos interesses/posições, pixel 2135885120651427 INITIATED_CHECKOUT, fim 31/10 23:59) com anúncio novo 120253418315150134 (criativo 1439766580829714 = v13, copy do B) ATIVO; C antigo 120253403138820134 PAUSADO; conjunto B 120253387467550134 baixado para R$ 20/dia (total continua R$ 30/dia). Conjunto B mantido com os dois gêneros para não resetar de novo; o conjunto novo serve de teste de v13 + público feminino ao mesmo tempo (confundido de propósito: resultado rápido vale mais que teste limpo).
- Checkout Kiwify (produto NcQChat) corrigido: método "Cartão de crédito e Pix" (boleto removido), parcelamento "Apenas à vista" (sumiu o "6x de R$ 5,07 com acréscimo"), confirmação de e-mail desligada; Pix agora é 1 de 2 abas grandes. Cartão continua como aba padrão (Kiwify não mostrou opção de Pix padrão nas configurações; ver checkout builder se precisar). Kiwify tem "Agente recuperador de vendas" (WhatsApp em 30 min após carrinho abandonado/Pix não pago, 0/6 campos) ainda desligado — candidato a próxima melhoria.
- Próxima leitura: hoje 18h (B R$20 × conjunto mulheres R$10) e 31/10 09:34 (Auditor). Campanha termina 31/10 23:59.

## 30/10/2026 11:40-12:05 — Agente recuperador de vendas da Kiwify LIGADO (Sonnet 5.5, plano do Fable)
- Custo (Passo 0): Central de Ajuda da Kiwify (artigo "Como ativar o Agente Recuperador de Vendas", atualizado 28/10): "Não há custo. O agente está incluído e disponível para todos os produtos." Funciona só por WhatsApp, a agente se chama Ana e usa número oficial da Kiwify (nome/número/idioma não customizáveis; só português); entra em até 30 min após carrinho abandonado, Pix não pago ou cartão recusado, se o lead informou WhatsApp válido (o checkout NcQChat já pede telefone). Não dá desconto, não cria cupom, não promete resultado.
- Produto: Sozinho em Casa — Manual + Aplicativo (749af310-bc0b-11f1-b8e9-4b1a1fc1d379). "Treinar agente" preenchido 6/6 (produto+tom, dor/público, FAQ de 9 perguntas, diferencial, acesso/garantia/suporte, "resultados reais" = declarado que ainda não há depoimentos para a Ana não inventar). Fatos: R$ 27 pagamento único (de R$ 97), sem desconto, garantia 14 dias, Pix ou cartão à vista, entrega por e-mail + Área de Membros, selo Dra. Natasha (CRMV 6174), suporte contato@tutorialpet.com.br, "cachorro/pet" nunca "cão", sem cidade, sem urgência falsa. NÃO informei duração do acesso (não consta nas decisões).
- Ligado e salvo; após reload: toggle ligado e "6/6 campos preenchidos".
- Teste ("Testar", 2 rodadas): (1) "R$ 27 tá caro, tem desconto? É só um PDF?" → Ana: "O valor ... é R$ 27 e não temos descontos, esse já é o preço. E não, não é só um PDF! Ele inclui um manual em PDF e um aplicativo interativo com o plano de 14 dias... O app adapta os exercícios ao porte, à fase de vida e à energia do seu pet." (2) "E se não funcionar? Posso pagar no Pix?" → "ninguém pode garantir resultados... garantia de 14 dias... pode pedir reembolso integral sem perguntas... pode pagar no Pix, acesso imediato ao manual e ao aplicativo... posso te enviar o link". Conferido contra as regras: preço R$ 27 sem desconto, sem "cão", sem alegação médica, sem urgência falsa. OK.
- Observações: (a) a mensagem de abertura da Ana usa o link pay.kiwify.com.br/NcQChat (link do checkout, fixo da Kiwify; regra do funil "nunca link direto do checkout" vale para o conteúdo público do Allan, aqui o link é só para quem já iniciou a compra); (b) a abertura chama o lead por "allandouradocontato" no teste (nome vem do e-mail quando não há nome). (c) o balão de chat de suporte da Kiwify (iframe chat-suporte-kiwify.ribas.app) cobre o botão Salvar em janela pequena: alargar a janela (1500x950) ou salvar pelo "Salvar produto" do topo; não precisa autorizar esse domínio.
- Medir: Kiwify > Relatórios > Agente Recuperador de Vendas e "Ver conversas" amanhã 09:34 junto do Auditor (leads atendidos, vendas recuperadas, taxa, objeções). O que depende do Allan: nada.
- 30/10 12:15 (decisão do Allan): acesso é VITALÍCIO. Treinamento da Ana atualizado (campo "acesso" + FAQ "Por quanto tempo eu tenho acesso?"), salvo, 6/6, agente continua ligado. Teste: "Por quanto tempo eu tenho acesso depois de pagar?" → "acesso vitalício ao manual em PDF e ao aplicativo... é seu para sempre, sem mensalidade e sem renovação". Obs: não conferi se a Área de Membros/app da Kiwify está configurada sem prazo de expiração (a tela Geral/Área de membros do produto não mostrou campo de duração); conferir se aparecer reclamação de acesso. A landing e os anúncios devem dizer o mesmo se o Allan quiser usar "acesso vitalício" como argumento.
- 30/10 12:25 (decisão do Allan: "acesso vitalício" como atrativo a mais): (1) Landing sozinho.tutorialpet.com.br (repo sozinho-em-casa-app, commit d020e0a): "Acesso imediato e vitalício" no micro do topo e da oferta, selo "♾️ Acesso vitalício · imediato, e é seu para sempre" na caixa "Compre tranquilo" (no lugar de "Acesso imediato"), item "Acesso vitalício: pagou uma vez, é seu para sempre" na lista da oferta, e FAQ novo "Por quanto tempo tenho acesso?". (2) Anúncio do conjunto de mulheres (ad 120253418315150134): texto agora termina "...R$ 27 (de R$ 97), pagamento único, acesso vitalício e garantia de 14 dias sem perguntas." (novo criativo 1607015217086754; volta à análise do Meta). Anúncio B (conjunto 120253387467550134) NÃO editado, para não reiniciar o aprendizado dele; vídeo v12/v13 NÃO alterado (aprovado; o acesso vitalício só entra em vídeo se o Allan pedir). Regra 35: promessa conferida no produto — o Allan decidiu que é vitalício; conferir na Kiwify que o produto/Área de Membros não tem prazo de expiração.

## 30/10 — Resolução das 3 pendências
1. Anúncio do conjunto mulheres (120253418315150134): ainda "Preparando" (em revisão da Meta), sem veiculação até agora.
2. Acesso vitalício no Kiwify: área de membros "Sozinho em Casa" > Configurações e aba Geral do produto não têm campo de validade/expiração de acesso. Nada limita o acesso na interface; vitalício vale como configurado.
3. Agente recuperador (Ana): Relatórios > Agente recuperador de vendas = 0 leads atendidos, 0 vendas, R$ 0,00. Esperado: ainda sem carrinho abandonado com WhatsApp. Ativo nos 2 produtos.
Pendente: leitura 18h; Auditor 09:34 (31/10); campanha termina 31/10 23:59; verificação de organização (CNPJ) na Meta.

## 30/10 12:15 — Verificação de organização (Meta)
Enviada: Dourado Falcão Educação Corporativa LTDA (CNPJ achado no registro oficial, melhor correspondência), confirmada por código via WhatsApp. Status: "Verificação em andamento" (análise leva algumas horas). Depois de aprovada, a empresa vira anunciante padrão. Conferir resultado na leitura das 18h.

## 31/10/2026 10:00-10:30 — Ajustes da manhã + públicos quentes (Fable analisa, Sonnet 5.5 executa)
- Leitura 28/10 20h → 31/10 manhã (Windsor, atraso do plano grátis): gasto R$ 72,17; 110 visitas na landing; 9 checkouts; 0 compras (pixel e Kiwify conferidos; Kiwify só tem as 3 compras-teste de setembro). C (mulheres) melhor criativo: 29% viram até o fim; B cansando (CTR 8,9% → 3,4%, CPM R$ 34).
- Meta (confirmado por get_data): anúncio B 120253387471630134 PAUSADO e conjunto B 120253387467550134 PAUSADO; conjunto mulheres 120253418313330134 ATIVO a R$ 30/dia, fim 03/11 23:59 (Fortaleza). Preço fica R$ 27 (decisão do Allan; regra dos R$ 17 NÃO aplicada).
- Checkout Kiwify (NcQChat): causa do texto novo não aparecer = o construtor tem layout separado para celular e o bloco de topo do celular estava vazio; preenchido com "Copiar do desktop" (e tirado negrito/tamanho), salvo e CONFERIDO ao vivo no viewport de celular. Topo agora: "R$ 27 · pagamento único · acesso vitalício e imediato ao app e ao manual. Garantia de 14 dias sem perguntas...". Bônus "Kit Rotina Pré-Saída" removido do texto do topo (já não existe). Pix como aba padrão e remover telefone: o construtor não oferece (telefone fica, a Ana precisa dele). "Purchase ao gerar Pix" no pixel fica DESLIGADO (contaria Pix não pago como compra). Recuperador (Ana): ligado, 6/6; "Ver conversas" = nenhuma conversa ainda (ninguém deixou nome/telefone: os abandonos foram antes do formulário).
- Públicos personalizados criados (Gerenciador > Públicos, conta 1213984913380523), todos "Em preenchimento" e "Abaixo de 1.000" às 10:06:
  1) Visitantes landing Sozinho em Casa 30d — id 120253431783140134 (pixel sozinhoemcasa, Todos os visitantes, 30 d; criado 09:56)
  2) Iniciou checkout Sozinho 30d — id 120253431863840134 (InitiateCheckout, 30 d)
  3) Assistiu VSL anuncio engajado 30d — id 120253431897370134 (vídeo, "visualizadores com engajamento", 30 d, vídeos VSL_A_v12_Instagram + VSL_A_v13_curto_preco_cedo). OBS: o Meta simplificou as opções de vídeo e o "25%" não existe mais; "com engajamento" é o equivalente mais próximo.
  O pixel não tem nenhum evento Purchase (0 vendas), então não há exclusão de compradores ainda.
- GATILHO do remarketing (Parte C da ordem): quando (Visitantes + Assistiu vídeo) ≥ 500 pessoas — ver o tamanho em Públicos junto do Auditor 09:34. Antes disso o conjunto subentrega (o Meta rotula "tráfego baixo no site"). Copy já pronta em data/anuncios/copy_remarketing.md. Se o Allan mandar ligar antes, ligar com R$ 6/dia saindo do conjunto mulheres (30 → 24).
- Regra de escala (Fable): só aumentar verba com ≥ 3 vendas e custo/venda ≤ R$ 27; no máximo +50% por dia. Conta: R$ 8/checkout; para custo/venda ≤ R$ 27 precisaria de ~30% dos checkouts pagando. 0 vendas em ≥ 10 checkouts pós-correção (desde 31/10 10:00) = checkout tratado como quebrado.
- Compra-teste real pelo celular via Pix (B1): pedida ao Allan; resultado abaixo quando vier.

## 31/10/2026 10:36 — Compra-teste do Allan (B1) concluída
- Allan comprou pelo celular: recebeu o WhatsApp de acesso, entrou na área de membros e abriu o app. Kiwify mostra 1 venda, líquido R$ 22,08.
- O passo que trava ainda não foi relatado por ele (a compra passou). O checkout mobile corrigido funcionou para ele; a taxa real de conversão só sai com as próximas visitas.
- Ajuste pedido por ele: vídeo "como usar o app" (2 min 52 s) passou a ser o PRIMEIRO item da tela Hoje do app (aberto até a 1ª sessão). Commit 0c17699, SW v16, conferido ao vivo em viewport mobile.
- A aula da área de membros (Kiwify > Seu Protocolo de 14 Dias) tem só o link "Abrir o app" e o PDF; o campo de vídeo da aula está vazio.

## Leitura das 18h de 31/10/2026 (Sonnet, rotina trig_01H8941aADwW9bQAHD47uo8B; Windsor em cache, plano FREE, granularidade diária)
- Campanha 120253387444780134, 28–31/10: gasto R$ 85,27; cliques no link 151; checkouts 11; compras 0.
- Conjunto mulheres 120253418313330134 (C v13): 30/10 R$ 7,55 / 2 checkouts; 31/10 R$ 15,04 / 710 impressões / 25 cliques no link / 2 checkouts / 0 compras. Conjunto antigo (120253387467550134): 31/10 R$ 5,70 / 0 checkouts.
- Desde 31/10 10:00 (checkout corrigido): no máximo 2 checkouts do conjunto mulheres (o Windsor só dá o dia inteiro) → abaixo de 10, regra "checkout quebrado" NÃO se aplica ainda.
- Kiwify > Vendas (Todas): 4 vendas na história; a única de 31/10 é a compra-teste do próprio Allan (10:28, Pix, líquido R$ 22,08) → o checkout corrigido funciona. Vendas reais de anúncio: 0. Custo por venda: indefinido (0 vendas).
- Recuperador (Ana), produto novo ativo desde 29/10: R$ 0,00, 0 vendas, 0 leads atendidos; aba Conversas vazia.
- Públicos (gatilho 500 para remarketing): "Assistiu VSL anúncio engajado 30d", "Iniciou checkout Sozinho 30d", "Visitantes landing Sozinho em Casa 30d" — todos "Abaixo de 1.000" e "em preenchimento"; o Meta não mostra o número exato, então não dá para confirmar ≥ 500. Remarketing continua desligado.
- Escala: não (0 vendas; regra pede ≥3 vendas e custo/venda ≤ R$ 27).
- Decisão recomendada (única): conjunto termina hoje 23:59; estender 1 dia (R$ 30) para medir a landing nova (vídeo no topo, fotos, botões) com checkout já corrigido; reler amanhã 09:34 — com ≥10 checkouts pós-correção e 0 vendas, o problema é oferta/landing (o checkout já foi provado pela compra-teste).

## Perfil que clica - 01/11 (Auditor, leitura 01/11 09:35 Fortaleza; Windsor facebook, conta 1213984913380523, 28/10 a 01/11; plano grátis, granularidade diária)
Totais: gasto R$ 93,79 (ad) / 94,26 (posicionamento e região; 01/11 parcial difere 0,47 por cache) · 169 cliques no link · 13 inícios de compra · 0 compras no pixel (Kiwify não lida na nuvem). n MUITO pequeno: 13 inícios. Isto é DIREÇÃO, não veredito.
**1) Idade x sexo (gasto / cliques / inícios / R$ por início)**
- Mulher 25-34: 19,68 / 45 / 5 / 3,94 · Mulher 35-44: 7,16 / 11 / 1 / 7,16 · Mulher 45-54: 11,38 / 20 / 1 / 11,38 → mulher 25-54: 38,22 / 76 / 7 / 5,46.
- Homem 25-34: 25,25 / 30 / 3 / 8,42 · Homem 35-44: 4,67 / 4 / 0 · Homem 45-54: 3,74 / 2 / 0 → homem 25-54: 33,66 / 36 / 3 / 11,22.
- 65+ (só 28-29/10, antes do corte de idade das 13:08 de 29/10): 20,08 / 51 / 3 / 6,69 (mulher 14,07, 2 inícios; homem 6,01, 1 início). 55-64: 1,69 / 6 / 0. Desde 30/10 não há entrega acima de 54 (corte funcionou).
- Leitura: mulher 25-34 é a melhor célula (3,94). Homem 25-54 custa o dobro por início. 65+ NÃO foi pior em custo por início (6,69) e deu 3 de 13 inícios; o motivo para cortar é compra (0 compras de 65+ e decisão de 30/10), não o custo bruto. Já está fora.
**2) Região**: só São Paulo (state) em todos os dias (alvo do conjunto); Windsor não dá cidade. Nada a cortar; inícios por região não vêm neste corte (0 em todas as linhas = campo não atribui por região).
**3) Posicionamento (gasto / cliques / inícios / R$ por início / R$ por clique)**
- FB Reels: 26,17 / 50 / 5 / 5,23 / 0,52 · IG Reels: 32,93 / 35 / 6 / 5,49 / 0,94 → Reels juntos: 59,10 / 85 / 11 / 5,37 (13% dos cliques viram início).
- FB Feed (quase tudo mobile_app): 32,40 / 83 / 2 / 16,20 / 0,39 (2,4% dos cliques viram início). Clique barato, não compra.
- IG Feed (removido em 29/10): 2,76 / 1 / 0. Dispositivo: ~99% mobile_app; desktop/mobile_web irrelevantes (R$ 0,27).
**4) Por conjunto / anúncio**
- Conjunto SP 25-55 (misto, PAUSADO desde 31/10): 62,68 / 100 cliques / 7 inícios / 8,95. Anúncio A: 16,41 / 35 / 1 · B: 45,40 / 62 / 6 (7,57) · C antigo: 0,87 / 3 / 0.
- Conjunto mulheres 25-54 C v13 (ATIVO, R$ 30/dia, fim 03/11 23:59): 31,11 / 69 / 6 / 5,19; cliques 0,45; visitas 55 (80% dos cliques).
**Depois da landing nova (31/10 ~16h; só diário: 01/11 vs 31/10, conjunto mulheres)**
- 31/10 (dia misto: ~16h antigas + 8h novas): 18,83 / 37 cliques / 33 visitas / 2 inícios (R$ 9,42 por início; visita→início 6%).
- 01/11 (madrugada até 09h, só Reels FB): 4,73 / 6 cliques / 6 visitas / 2 inícios (R$ 2,37; visita→início 33%). Direção positiva, mas n=6 visitas: NÃO cravar; reler 02/11 com o dia cheio.
**Vídeo do pixel**: Explicativo_Play/Som/25/50/75/100 e VSL_Play/50/100 existem como campos no Windsor mas voltam 0 em todas as linhas (28/10-01/11). Não é prova de que não disparam: Windsor só atribui eventos personalizados ligados ao anúncio. Unknown; conferir no Gerenciador de Eventos (pixel 2135885120651427).
**Recomendação (sem executar; decisão do Allan/Executor)**: (1) cortar Feed do Facebook (R$ 16,20 por início contra 5,37 em Reels; 83 cliques → 2 inícios); (2) concentrar em Reels (FB e IG) e em mulheres 25-34, com 35-54 mantida como cauda até ter n maior; (3) manter 65+ fora (já está). Se os números mantiverem em 02-03/11 (≥ 10 inícios novos), vira regra; com menos, é só direção. Opção B se o Allan preferir não mexer no conjunto que está aprendendo: duplicar o conjunto só com Reels e baixar o antigo, para não resetar o aprendizado.

## 01/11/2026 19:30-20:00 — VSL B v3 (A/B/C) no ar como teste (Sonnet 5.5, autorizado pelo Allan: opção 1)
- Vídeos públicos na branch `media-vsl-v3` (anuncios/vsl_B_v3_{A_voce_e_preguicosa,B_devolve,C_piorando}.mp4 + _thumb.jpg), enviados ao Meta por create_ad_video: A 1827028165095508 · B 1150089687578647 · C 1778238700663856.
- 3 anúncios novos no conjunto 120253418313330134 (mulheres 25-54, R$ 30/dia, fim 03/11 23:59, orçamento inalterado), criados ATIVOS: A 120253445600410134 (utm_content=vslb_v3_a) · B 120253445600710134 (vslb_v3_b) · C 120253445601180134 (vslb_v3_c). Copy do anúncio C atual (acesso vitalício), título "Plano de 14 dias com app · R$ 27", botão Comprar agora. Anúncio 120253418315150134 (v13) continua ATIVO como controle.
- Gerenciador às 19:50: os 3 novos "Em processamento" (entram em revisão do Meta); Windsor ainda não mostra (cache). NÃO feito: rótulo "conteúdo gerado por IA" (create_ad não tem esse campo) — marcar no Gerenciador se o Meta pedir.
- Leitura: retenção (ThruPlay/75%), CTR e checkout por anúncio — hoje à noite e 02/11 09:34.

## 01/11/2026 21:10 — VSL B v4 (menos de 1 min) substitui os testes v3 (Sonnet 5.5, autorizado pelo Allan: "vamos subir para a campanha")
- Motivo: Meta/Facebook favorece vídeo com menos de 1 min (+32% de visualização, notificação recebida pelo Allan) e o anúncio estava com 64 s. Corte aprovado: sai "e ouve / isso é desespero / não é cuidado" (emenda direto em "Dica solta não funciona"), "Vem aprender hoje" e "Recebe no email agora" ficaram no corte de 59,8 s com cortes de silêncio; voz sem acelerar.
- Durações finais: A 59,8 s · B 59,3 s · C 59,6 s; −14 LUFS, pico ≤ −2 dB; 25 MB cada. Salvos em C:\Users\allan\Downloads\VSL_Sozinho_em_Casa\ (vsl_B_v3_{A_voce_e_preguicosa,B_devolve,C_piorando}.mp4).
- Hospedagem: branch `media-vsl-v4` (anuncios/...). Vídeos Meta: A 1116859234316239 · B 1171334032531621 · C 1508752391086206.
- Anúncios novos ATIVOS no conjunto 120253418313330134 (mesma copy/link, utm_content=vslb_v4_a/b/c): A 120253446194900134 · B 120253446195190134 · C 120253446195720134.
- Pausados (versão de 64 s): 120253445600410134, 120253445600710134, 120253445601180134. Controle 120253418315150134 segue ATIVO. Orçamento inalterado (R$ 30/dia, fim 03/11).
- Pendente: confirmar saída de "Em processamento"; rótulo de IA se o Meta pedir; leitura 02/11 09:34; Kiwify (vendas) ainda não conferida.

## 01/11/2026 21:55 — Checkout Kiwify (NcQChat) encurtado e com autoridade (autorizado pelo Allan: "sim"; Natasha liberou nome, CRMV e @)
- Diagnóstico no celular (375x812): formulário só começava a 968 px (1,2 telas), Pix/Cartão a 1.228 px e "Pagar agora" a 1.609 px; primeira tela era só lista de 7 itens + título grande.
- Alterado no Checkout Builder (layouts DESKTOP e MOBILE são separados — editar os dois): lista de 7 para 5 itens (manual+app+diário, acesso vitalício, garantia 14 dias, 2 bônus, "Revisado pela médica veterinária Natasha Braga (CRMV 6174) · @vetnatasha"); título do mobile encurtado ("Falta 1 passo para seu cachorrinho ficar tranquilo. Só R$ 27, pagamento único.").
- Resultado mobile: campo Nome 968→662 px (dentro da 1ª tela), Pix 1.228→922, "Pagar agora" 1.609→1.303, página 1.913→1.606.
- Pendente/ideias: Pix como método padrão (Kiwify mostra Cartão primeiro; não achei opção — conferir com suporte/Configurações); selo de garantia gráfico; cronômetro só com prazo real; order bump só depois de haver vendas. Agente recuperador de vendas da Kiwify já existe (contato em até 30 min).
- Lição: no Kiwify Checkout Builder, salvar no layout desktop não muda o celular (tráfego do anúncio); sempre conferir o checkout público em 375 px.
- 01/11/2026 22:10 — Suporte Kiwify (chat IA, perguntado a pedido do Allan): NÃO existe configuração para mudar a ordem; o checkout abre sempre com Cartão selecionado e não dá para pré-selecionar o Pix. Pedido à equipe só por e-mail: infoprodutores@kiwify.com.br (resposta em até 24 h; citar produto e link pay.kiwify.com.br/NcQChat). Ainda NÃO enviado.
- 01/11/2026 22:10 — Garantia: ícone 🛡️ colocado na linha de garantia nos layouts desktop e mobile (o bloco "Selo" do editor exige arrastar com o mouse e o arrastar automático não funciona).

## Perfil que clica - 02/11 (Auditor, leitura 02/11 09:47 Fortaleza; Windsor facebook, conta 1213984913380523, 28/10 a 02/11 parcial; plano grátis, diário)
Totais 28/10-02/11: gasto R$ 140,97 · 240 cliques no link · 16 inícios de compra (R$ 8,81 por início) · 0 compras no pixel. n MUITO pequeno: DIREÇÃO, não veredito. (A leitura de 01/11 tinha 13 inícios; +3 desde então.)
**Idade x sexo**: desde 01/11 o Meta só entrega para mulher 25-34 (R$ 43,37 em 01/11 e 7,52 em 02/11; 0 nas demais faixas, apesar do alvo 25-54). Mulher 25-34 acumulada: R$ 65,86 / 116 cliques / 8 inícios = R$ 8,23. Em 01/11 custou R$ 10,84 por início (4 inícios), pior que os R$ 3,94 da leitura anterior: a célula "melhor" regrediu com n maior. Homem e 65+: sem entrega nova (65+ acumulado 20,08 / 3 inícios, só 28-29/10).
**Região**: só SP (alvo). Nada a cortar.
**Posicionamento (acumulado)**: FB Reels 62,05 / 117 cliques / 8 inícios = 7,76 · IG Reels 42,76 / 39 / 6 = 7,13 · Reels juntos 104,81 / 156 / 14 = 7,49 · FB Feed 32,40 / 83 / 2 = 16,20 (zerado desde 01/11) · IG Feed 2,76 / 1 / 0. Reels subiu de R$ 5,37 para R$ 7,49 por início; Feed segue 2x pior. Dispositivo ~99% mobile. O corte de Feed já aconteceu sozinho (Meta não entrega mais).
**Por anúncio (01-02/11, conjunto mulheres)**: v13 C (controle) 40,61 / 66 cliques / 5 inícios = 8,12 · VSL B v4 A+B+C (59 s, ativos desde 01/11 21h) 7,36 / 10 cliques / 0 inícios · v3 (pausados) 2,92 / 2 / 0. v4 tem 10 cliques: cedo demais para qualquer leitura. v12 A/B (conjunto antigo) pausados.
**Depois da landing nova (31/10 ~16h; diário, conjunto mulheres)**: 31/10 18,85 / 33 visitas / 2 inícios (6%) · 01/11 43,37 / 49 visitas / 4 inícios (8%; R$ 10,84) · 02/11 parcial 8,52 / 12 visitas / 1 início (8%). Visita→início 7-8% contra 6% antes e 12,5% em 30/10 (2/16). A subida de 33% da madrugada de 01/11 (n=6) NÃO se sustentou. Conclusão: landing nova não mostrou ganho claro; n ainda pequeno.
**Vídeo do pixel**: Explicativo_* e VSL_* seguem sem leitura confiável no Windsor (Unknown); conferir no Gerenciador de Eventos (pixel 2135885120651427).
**Verba**: 01/11 gastou R$ 43,37 com orçamento de R$ 30/dia (Meta pode passar até ~2x no dia e compensa na semana; fim 03/11 23:59 Fortaleza). Dentro do teto semanal, sem alerta.
**Recomendação (sem executar)**: (1) Feed do FB: manter fora (já zerado). (2) Não concentrar só em mulher 25-34 por decisão nossa: o Meta já faz isso e o custo piorou (R$ 10,84); manter 25-54. (3) 65+ continua fora. (4) 0 vendas reais de anúncio em 16 inícios: oferta/landing/checkout é o gargalo, não o perfil. Perfil muda custo por início, não gera venda sozinho.

## Perfil que clica - 03/11 (Auditor, leitura 03/11 09:36 Fortaleza; Windsor facebook, conta 1213984913380523, 28/10 a 03/11 parcial; plano grátis, diário)
Nota: o EXTRA do Allan (perfil) valia para 01/11 e já está acima (01/11 e 02/11). Hoje só atualizei os cortes com os dias novos. Região e eventos de vídeo do pixel NÃO foram puxados hoje (região: alvo só SP, sem mudança nas 2 leituras anteriores; Explicativo_*/VSL_*: Unknown, conferir no Gerenciador de Eventos).
Totais 28/10-03/11 (03/11 parcial): gasto R$ 177,65 · 319 cliques no link · 31 inícios de compra (R$ 5,73 por início) · 0 compras no pixel. Kiwify não lida na nuvem (sem Chrome): vendas reais UNKNOWN. n pequeno: DIREÇÃO, não veredito.
**NOVIDADE não registrada no repo**: conjunto "SP apto - DIRETO CHECKOUT B" (ATIVO, R$ 30/dia, fim 03/11 23:59 Fortaleza, anúncio C v13) apareceu em 02/11 e manda o clique DIRETO para o checkout, sem landing. 02/11: R$ 10,52 / 15 cliques / 7 inícios; 03/11 (até agora): R$ 3,84 / 9 / 5. Acumulado: R$ 14,36 / 24 cliques / 12 inícios = R$ 1,20 por início (50% dos cliques viram início, contra ~6-8% pela landing). Início aqui NÃO é comparável: pula a landing, então o custo baixo só vale se virar venda. Com ele o teto da campanha passou de R$ 30 para R$ 60/dia; 02/11 gastou R$ 37,07 (dentro). Não achei o pedido/autorização nem em 05 Decisões nem aqui: se foi o Allan, ok; se não foi, pausar.
**Conjunto mulheres (landing) 30/10-03/11**: R$ 100,61 / 195 cliques / 12 inícios = R$ 8,38. Dias: 02/11 R$ 26,55 / 24 cliques / 4 inícios (R$ 6,64); 03/11 R$ 3,96 / 0 inícios. Conjunto antigo SP 25-55 (pausado): R$ 62,68 / 7 inícios (R$ 8,95).
**Idade x sexo**: desde 01/11 o Meta só entrega mulher 25-34: acumulada R$ 103,54 / 195 cliques / 23 inícios = R$ 4,50 (puxada para baixo pelos 16 inícios do conjunto direto em 02-03/11; sem eles, ~R$ 8). Homem e demais faixas: sem entrega nova. 65+ fora desde 29/10.
**Posicionamento acumulado**: FB Reels R$ 92,61 / 192 / 23 = 4,03 · IG Reels 49,88 / 43 / 6 = 8,31 · Reels juntos 142,49 / 235 / 29 = 4,91 · FB Feed 32,40 / 83 / 2 = 16,20 (zerado desde 01/11) · IG Feed 2,76 / 1 / 0. IG Reels gasta R$ 7-9/dia e converte menos (3 cliques em 02/11); FB Reels carrega tudo.
**Por anúncio (02-03/11, conjunto mulheres)**: C v13 controle R$ 15,04 / 42 cliques / 4 inícios · v3 A/B/C (marcados pausados em 01/11 21h, mas o Windsor ainda mostra gasto 02-03/11: R$ 10,5 e 0 inícios; conferir se estão mesmo pausados) · v4 A/B/C 59 s R$ 10,2 / 14 cliques / 0 inícios. Nenhum v3/v4 tem início: sem sinal; n minúsculo.
**Recomendação (sem executar)**: (1) Feed FB segue fora (já zerado). (2) Reels FB é onde está o sinal; IG Reels fraco, mas n=6 inícios: observar. (3) 65+ fora. (4) Julgar o conjunto DIRETO só por VENDA na Kiwify (R$ 14 / 12 inícios / 0 venda no pixel): início barato não paga conta. (5) Campanha acaba hoje 23:59: não prorrogar sem venda comprovada; prorrogar só o conjunto que tiver venda. Decisão é do Allan (dinheiro).

## Perfil que clica - 04/11 (Auditor, leitura 04/11 09:36 Fortaleza; Windsor facebook, 28/10 a 04/11; plano grátis)
Nota: o EXTRA do Allan (31/10) valia para 01/11 e já está registrado em 01/11, 02/11 e 03/11. Hoje só fechei a campanha. Região e eventos de vídeo do pixel não puxados (região só SP; Explicativo_*/VSL_* Unknown).
Fim: adset_end_time 04/11 02:59 UTC (= 03/11 23:59 Fortaleza); 04/11 gasto R$ 0,00. Totais finais 28/10-03/11: gasto R$ 210,01 · 358 cliques no link · 45 inícios (R$ 4,67) · 0 compras no pixel. n pequeno: DIREÇÃO, não veredito.
**Idade x sexo (01-03/11)**: só mulher 25-34: 01/11 R$ 43,70 / 4 inícios · 02/11 37,31 / 11 · 03/11 39,92 / 18 (o salto de 02-03/11 vem do conjunto DIRETO). Nenhuma entrega para homem ou outras faixas desde 01/11.
**Posicionamento**: conjunto landing mulheres: FB Reels 81,71 / 162 cliques / 11 inícios = 7,43 · IG Reels 17,93 / 11 / 2 = 8,97 · Feed FB 12,72 / 36 / 0. Conjunto antigo SP 25-55: Feed FB 19,68 / 2 inícios = 9,84 · IG Reels 29,77 / 4 = 7,44. DIRETO: FB Reels 30,44 / 48 / 25 = 1,22 · IG Reels 4,53 / 1 / 0. Feed FB total 32,40 / 83 / 2 = 16,20. Mobile ~99%.
**Por anúncio (03/11)**: C v13 landing R$ 9,70 / 13 cliques / 0 inícios · DIRETO C v13 24,41 / 34 / 18 · v4 A+B 2,61 / 7 / 1 · v3 A/B/C 3,20 / 4 / 0 (ainda ACTIVE).
**Depois da landing nova**: sem dado novo útil; inícios pela landing em 03/11 = 1 (v4 B) em R$ 15,5 do conjunto mulheres; landing não mostrou ganho.
**Recomendação (sem executar)**: (1) Feed do FB fora (já zerado). (2) Reels FB concentra o sinal; IG Reels fraco (n=6). (3) 65+ fora. (4) Não concentrar só em mulher 25-34 por decisão nossa: o Meta já faz isso. (5) Julgar o DIRETO só por VENDA na Kiwify. (6) Não prorrogar sem venda confirmada.

## 05/11/2026 09:36 — Auditor (Windsor facebook, até 05/11)
Sem mudança: gasto total segue R$ 210,01 (45 inícios, 0 compras no pixel); 04/11 R$ 0,00, 05/11 sem entrega. O EXTRA de perfil (31/10) já está registrado em 01-04/11; não repeti. Vendas Kiwify: Unknown. Decisão do Allan segue aberta (ver auditoria.md).

## 06/11/2026 09:36 — Auditor (Windsor facebook, 28/10 a 06/11)
Sozinho em Casa: sem mudança. Total final R$ 210,01 · 45 inícios (R$ 4,67) · 0 compras no pixel; 04/11 e 05/11 sem entrega. O EXTRA de perfil (31/10) já está registrado em 01-04/11; não repeti (nenhum dado novo de perfil para cortar). Eventos de vídeo do pixel e venda Kiwify: Unknown.
Novo na conta, NÃO é Tutorial Pet: campanha "[2015 Yamaha Fazer] Classificado do Marketplace turbinado em 05/11/2026", ACTIVE, R$ 1,43 em 06/11 (519 impressões, 13 cliques), fim programado 10/11 02:42 UTC. Parece impulsionamento manual do Allan; tem data de término, sem ALERTA. Verba (orçamento) não veio no Windsor: Unknown.

## 07/11/2026 12:35 — Auditor (Windsor facebook, 28/10 a 07/11)
Sozinho em Casa: sem mudança. R$ 210,01 · 45 inícios (R$ 4,67) · 0 compras no pixel; 04/11-07/11 sem entrega. EXTRA de perfil (pedido de 31/10, 'Perfil que clica') já registrado em 01-04/11; sem dado novo de perfil, não repeti. Recomendação segue a de 04/11 (sem executar): Reels, mulher 25-34, só SP, sem Feed FB e sem 65+. Vendas Kiwify e eventos de vídeo do pixel: Unknown.
Marketplace Yamaha (não é Tutorial Pet): ACTIVE, R$ 5,44 (06/11) + R$ 1,01 (07/11), termina 10/11; verba diária Unknown.

## 08/11/2026 09:34 — Auditor (Windsor facebook, 28/10 a 08/11)
Sozinho em Casa: sem mudança. R$ 210,01 · 45 inícios (R$ 4,67) · 0 compras no pixel; 04/11-08/11 sem entrega. O EXTRA de perfil (pedido de 31/10, valia para 01/11) já está registrado em 01-04/11; hoje não há dia novo com entrega, então não repeti os cortes de perfil (nem puxei região/eventos de vídeo). Recomendação segue a de 04/11 (sem executar): Reels FB, mulher 25-34, só SP, sem Feed FB e sem 65+; amostra pequena, é direção. Vendas Kiwify e eventos de vídeo do pixel: Unknown (sem Chrome na nuvem).
Marketplace Yamaha (não é Tutorial Pet): ACTIVE, R$ 5,47 (06/11) + 6,49 (07/11) + 1,41 (08/11, parcial) = R$ 13,37 / 195 cliques; termina 10/11; verba diária Unknown. Sem ALERTA.

## 09/11/2026 12:36 UTC (09:36 Fortaleza) — Auditor (Windsor facebook, 28/10 a 09/11)
Sozinho em Casa v12/v13: sem mudança (R$ 210,01 · 45 inícios · 0 compras no pixel; sem entrega desde 04/11). EXTRA de perfil (31/10) já registrado em 01-04/11; não repeti.
**NOVA campanha (porta17_campanha.md, criada pelo Allan 08/11 17h30)**: "SeC · Filme v10 · SP apto", ACTIVE, 1 conjunto "SP apto 25-55" (R$ 30/dia, sem fim), anúncio "Filme v10 · Thor na porta" (vídeo 198 s), otimização início de compra, destino landing. Primeiro dia 08/11 (desde 17h07 Fortaleza): R$ 12,70 · 1.157 impressões · 41 cliques no link (R$ 0,31/clique) · 0 inícios de compra · 0 compras. 09/11 parcial: R$ 0,10. Leitura de 24 h já agendada pelo Allan para 09/11 17h.
**Perfil (08/11, n=1 dia, só direção)**: mulher 45-54 lidera (R$ 4,19 / 18 cliques); mulher 25-34 só 8 cliques; 65+ sem entrega; homens ~R$ 4,55 / 10 cliques. Posicionamento: FB Feed R$ 7,71 (61% do gasto) / 30 cliques; FB Reels 2,37 / 7; IG Feed 1,07 / 2; IG Stories 0,59 / 1; FB in-stream 0,57 / 1; IG Reels 0,39 / 0. Ao contrário da campanha anterior (Reels-only no fim), o Feed FB volta a concentrar gasto; ele deu os piores custos por início em 28/10-01/11 (R$ 16,20). Início ainda 0: cedo demais para dizer se o Feed é o problema.
Marketplace Yamaha (não é Tutorial Pet): R$ 6,80 (08/11) + 1,15 (09/11 parcial); termina 10/11.
**Recomendação (sem executar, direção, n minúsculo)**: esperar a leitura de 17h/48 h; se 0 inícios com ~R$ 30-40 gastos, olhar o Feed FB primeiro (candidato a corte) e concentrar em Reels; 65+ segue fora. Vendas Kiwify e eventos de vídeo do pixel: Unknown (sem Chrome na nuvem).

## Perfil que clica - 10/11 (Auditor, rodada agendada 10/11 09:35 Fortaleza)
SEM DADO: conta 1213984913380523 indisponível no Windsor (liberada só 1956794111415592). O EXTRA de perfil (31/10) já está em 01-04/11; hoje não há corte novo legível. Na conta liberada: Corte Resumo v5 · SP apto 25-55 · Facebook, 09/11 R$ 9,15 / 13 cliques / 0 inícios; 10/11 R$ 0,13. Filme v10 e Kiwify: Unknown. Recomendação inalterada (sem executar, direção, n minúsculo): Reels FB, mulher 25-34, só SP, sem Feed FB e sem 65+.

## Perfil que clica - 11/11 (Auditor, rodada agendada 11/11 09:40 Fortaleza; Windsor facebook, só conta 1956794111415592; 09-11/11)
O EXTRA do Allan (31/10) valia para 01/11 e já está em 01-04/11; hoje só atualizei com o que o Windsor lê. Conta original 1213984913380523 indisponível: Filme v10 UNKNOWN. n=2 inícios: DIREÇÃO, não veredito.
Corte Resumo v5 (conjunto SP apto 25-55 · Facebook): R$ 25,52 · 36 cliques no link · 2 inícios (R$ 12,76) · 0 compras.
Posicionamento: FB Reels R$ 18,41 / 26 cliques / 2 inícios · FB Feed 4,41 / 7 / 0 · FB Stories 2,52 / 3 / 0 · in-stream 0,10. 28% do gasto fora de Reels, contra a decisão de 31/10 (Reels-only).
Idade x sexo: mulher 25-34 R$ 5,01 / 6 cliques / 1 início · 35-44 2,84 / 6 / 1 · 45-54 6,83 / 12 / 0 · homens 10,09 / 10 / 0 · 55+ residual. Região só SP. Por anúncio: original 9/11 R$ 9,37 / 14 / 0; "— Cópia" 10-11/11 R$ 16,15 / 22 / 2.
Recomendação (sem executar): tirar Feed/Stories/in-stream (Allan decide); manter Reels; foco em mulheres 25-54 já é o que o Meta entrega; homens e 55+ sem início, observar mais antes de cortar.

## Perfil que clica - 12/11 (Auditor, rodada agendada 12/11 09:36 Fortaleza; Windsor facebook, conta 1956794111415592; 09-12/11)
O EXTRA de 31/10 (valia para 01/11) segue em 01-04/11; aqui só a atualização do que o Windsor lê. Filme v10 (conta original): UNKNOWN. n=8 inícios: DIREÇÃO, não veredito.
Corte Resumo v5 (SP apto 25-55 · Facebook): R$ 82,67 · 118 cliques · 8 inícios (R$ 10,33) · 0 compras.
Posicionamento: Feed/Stories/in-stream só em 09/11 (R$ 9,37, 0 início); 10-12/11 100% FB Reels: R$ 73,30 · 104 cliques · 8 inícios (R$ 9,16). Feed cortado: regra 70 cumprida.
Idade x sexo: mulher 25-34 R$ 13,72/18/2 · 35-44 10,44/14/1 · 45-54 20,62/36/1 · 55-64 3,31/5/0 · homem 25-34 13,04/10/1 · 35-44 8,90/9/1 · 45-54 11,40/25/2 · 55-64 1,09/1/0. Mulheres 4 inícios (R$ 12,02), homens 4 (R$ 8,61): a leitura de 11/11 (homens sem início) caiu.
Por anúncio: "Thor na porta" original só 09/11 (R$ 9,37/14/0); "— Cópia" 10-12/11 R$ 73,30/104/8.
Recomendação (sem executar): manter Reels-only e teto; não cortar homens ainda; 55+ sem início (R$ 4,40), candidato a corte se continuar zerado.


## Perfil que clica - 13/11 (Auditor, rodada 13/11 09:36 Fortaleza; Windsor facebook, conta 1956794111415592)
O EXTRA do Allan (31/10) valia para a leitura de 01/11; não repeti os cortes de idade/sexo/região. Só atualizei o que o Windsor lê.
Corte Resumo v5 (09-13/11): R$ 120,14 · 13 inícios (R$ 9,24) · 0 compras. 10-13/11 100% FB Reels: R$ 110,77 / 13 inícios (R$ 8,52). 12/11: R$ 40,85 / 69 cliques no link / 6 inícios (R$ 6,81). Por anúncio: só "— Cópia" tem início.
Recomendação (sem executar, n=13, direção): manter Reels e teto; não subir verba; 13 inícios com 0 vendas aponta oferta/checkout, conferir vendas na Kiwify.

## Perfil que clica - 14/11 (Auditor, rodada 14/11 09:35 Fortaleza; Windsor facebook, conta 1956794111415592)
O EXTRA do Allan (31/10) valia para 01/11; não refiz idade/sexo/região. 09-13/11: R$ 137,93 · 13 inícios (R$ 10,61) · 0 compras. 13/11: R$ 27,25 · 53 cliques no link · 1 início, 100% FB Reels. Só "— Cópia" tem início. 14/11 sem linha ainda. Recomendação (sem executar, n=13, direção): manter Reels e teto; não subir verba; conferir vendas na Kiwify.

## Perfil que clica - 15/11 (Auditor, rodada 15/11 09:35 Fortaleza; Windsor facebook, só conta 1956794111415592; 09-15/11)
O EXTRA do Allan (31/10) valia para 01/11 e já está em 01-04/11; aqui o corte atualizado do que o Windsor lê. Conta original 1213984913380523 segue fora do Windsor (28/10-08/11 e Filme v10 = UNKNOWN); comparação dia 01/11 x 31/10 não refeita (já registrada acima). n=14 inícios: DIREÇÃO, não veredito.
**STATUS: campanha "SeC · Corte Resumo v5 · pixel certo" está PAUSED (conjunto ACTIVE). Último gasto 13/11 (R$ 27,31); 14/11 R$ 0,00, 15/11 sem linha. Nada registrado em 05 Decisões/06 Pendências sobre a pausa: origem UNKNOWN (Allan ou Meta?). Sem risco de gasto.**
Total 09-13/11: R$ 137,99 · 223 cliques no link · 199 visualizações da landing (89%) · 14 inícios (R$ 9,86; 1 deles lançado em 14/11 sem gasto) · 0 compras no pixel.
Posicionamento: FB Reels R$ 130,96 · 213 cliques · 14 inícios (R$ 9,36), todos mobile app. Feed/Stories/in-stream só em 09/11: R$ 7,03 · 10 cliques · 0 inícios. Região: só São Paulo (estado).
Idade x sexo: mulher 25-34 R$ 23,35/36 cliques/5 inícios (R$ 4,67) · 35-44 17,85/35/1 · 45-54 36,24/56/2 (R$ 18,12) · 55-64 4,91/7/0 · homem 25-34 20,85/20/3 (R$ 6,95) · 35-44 12,83/19/1 · 45-54 19,40/47/2 · 55-64 2,22/3/0. 25-34 (ambos os sexos) = 8 dos 14 inícios com 32% do gasto (R$ 5,53/início); 45-54 = 4 inícios com 40% do gasto (R$ 13,91). Mulheres 8 inícios (R$ 10,29), homens 6 (R$ 9,22): sexo não separa; idade sim, ainda com n pequeno. 65+ sem entrega.
Por anúncio: só "— Cópia" tem início (14/14); original 09/11 R$ 9,37/14 cliques/0.
Eventos do vídeo explicativo (Explicativo_Play/Som/25/50/75/100): UNKNOWN; o Windsor só devolve o total de eventos personalizados do pixel (0) e visualizações de vídeo (2.688 no período), sem quebra por nome.
**Recomendação (sem executar, direção, n=14)**: cortar feed do Facebook, Stories e in-stream já está cumprido (Reels 100% desde 10/11); 65+ já sem entrega; mulher 25-34 é o melhor custo, mas homem 25-34 também (R$ 6,95), então concentrar em 25-34 e testar tirar 45-54 (R$ 13,91) em vez de só "mulheres". Se religar: mesmo teto R$ 30/dia, sem subir verba. Antes disso, o Allan confirma se a pausa foi dele.

## Perfil que clica - 09/12 (Auditor, rodada 09/12 09:35 Fortaleza; Windsor facebook, só conta 1956794111415592)
EXTRA do Allan (31/10) valia para 01/11, já está em 01-04/11 e foi atualizado até 15/11; não repeti os cortes. Campanha PAUSED, R$ 0,00 de 14/11 a 09/12; total 09-13/11 R$ 137,99 · 223 cliques · 14 inícios · 0 compras (n=14: direção, não veredito). Recomendação (sem executar) inalterada: Reels, SP, 25-34, sem Feed e sem 65+, só se o Allan religar; antes, conferir vendas na Kiwify.

## Perfil que clica - 10/12 (Auditor, rodada 10/12 09:37 Fortaleza; Windsor facebook, só conta 1956794111415592; 14/11-10/12)
EXTRA do Allan (31/10) valia para 01/11 e está em 01-15/11; não refiz idade/sexo/região/posicionamento: não há gasto novo (campanha PAUSED, R$ 0,00 de 14/11 a 10/12). Dia 01/11 x 31/10 já registrado acima. Eventos Explicativo_*: UNKNOWN. Última direção (n=14, não veredito, sem executar): Reels FB, SP, 25-34, sem Feed e sem 65+, só se o Allan religar; antes, conferir vendas na Kiwify.

## Perfil que clica - 11/12 (Auditor, rodada 11/12 09:35 Fortaleza; Windsor facebook, só conta 1956794111415592; 14/11-11/12)
EXTRA do Allan (31/10) valia para 01/11 e está em 01-15/11; não refiz idade/sexo/região/posicionamento: sem gasto novo (campanha PAUSED, R$ 0,00 de 14/11 a 11/12). Dia 01/11 x 31/10 já registrado acima. Eventos Explicativo_*: UNKNOWN. Última direção (n=14, não veredito, sem executar): Reels FB, SP, 25-34, sem Feed e sem 65+, só se o Allan religar; antes, conferir vendas na Kiwify.

## Perfil que clica - 12/12 (Auditor, rodada 12/12 09:35 Fortaleza; Windsor facebook, só conta 1956794111415592; 14/11-12/12)
EXTRA do Allan (31/10) valia para 01/11 e está em 01-15/11; não refiz os cortes: sem gasto novo (campanha PAUSED, R$ 0,00 de 14/11 a 12/12). Eventos Explicativo_*: UNKNOWN. Última direção (n=14, não veredito, sem executar): Reels FB, SP, 25-34, sem Feed e sem 65+, só se o Allan religar; antes, conferir vendas na Kiwify.

## Perfil que clica - 13/12 (Auditor, rodada 13/12 09:35 Fortaleza; Windsor facebook, só conta 1956794111415592; 14/11-13/12)
EXTRA do Allan (31/10) valia para 01/11 e está em 01-15/11; não refiz os cortes: sem gasto novo (campanha PAUSED, R$ 0,00 de 14/11 a 13/12). Eventos Explicativo_*: UNKNOWN. Última direção (n=14, não veredito, sem executar): Reels FB, SP, 25-34, sem Feed e sem 65+, só se o Allan religar; antes, conferir vendas na Kiwify.

## Perfil que clica - 22/12 (Auditor, rodada 22/12 09:40 Fortaleza; Windsor facebook, só conta 1956794111415592; 14/11-22/12)
EXTRA do Allan (31/10) valia para 01/11 e está em 01-15/11; não refiz os cortes: sem gasto novo (campanha PAUSED, R$ 0,00 de 14/11 a 22/12). Eventos Explicativo_*: UNKNOWN. Última direção (n=14, não veredito, sem executar): Reels FB, SP, 25-34, sem Feed e sem 65+, só se o Allan religar; antes, conferir vendas na Kiwify.

## Perfil que clica - 23/12 (Auditor, rodada 23/12 09:40 Fortaleza; Windsor facebook, só conta 1956794111415592; 09-23/12)
EXTRA do Allan (31/10) valia para 01/11 e está em 01-15/11; não refiz os cortes: 0 linhas no Windsor (campanha PAUSED, sem gasto desde 13/11). Eventos Explicativo_*: UNKNOWN. Última direção (n=14, não veredito, sem executar): Reels FB, SP, 25-34, sem Feed e sem 65+, só se o Allan religar; antes, conferir vendas na Kiwify.
