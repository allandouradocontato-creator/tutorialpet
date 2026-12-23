Dados até 2026-12-23 08:55 (Fortaleza) — 9ª auditoria. Agente de Segurança. Só o que mudou desde 16/12; o resto resumido.
Lido: histórico COMPLETO (2.789 commits, 13 branches incl. media; 15.574 arquivos texto ≤2 MB; binários/mídia não varridos), 54 workflows, 38 prompts, requirements, cabeçalhos dos 3 domínios (curl), memória. 0 buscas na web. Desde 16/12 só 2 commits tocaram workflows/prompts (vigia e diretor_operacao): nada novo de risco.

## (a) CRÍTICO / hoje (Allan)
1. Chaves no histórico: 0 achados reais (Google, GitHub, OpenRouter, ElevenLabs, Slack, chave privada, atribuições key/token/senha). 3 falsos positivos (2 fontes .otf, base64 em fabrica/prototipo.html). Nenhuma chave nova exposta.
2. CPF (final …-72) AINDA no repo público: pontas de blog-banner-cookies e blog-video-artigo (site/build/politica-de-privacidade.html e data/platform_compliance/.../politica-de-privacidade.md) e 14 versões antigas no histórico (ex.: 3140f48e, fa356d44, 2edf148f). Main está limpo. Decida: (A) você apaga esses 2 branches no GitHub (Branches > lixeira) e eu reescrevo o histórico com git filter-repo (quebra clones); ou (B) aceita o risco. É a 3ª semana sem decisão.
3. ElevenLabs: TUTORIALPETELEVENLABS e ELEVENLABS_API_KEY seguem usados lado a lado (30 usos cada). Passos: ElevenLabs > Profile > API Keys > apagar a antiga, criar nova (user_read + limite) > GitHub > Settings > Secrets > Actions > colar em TUTORIALPETELEVENLABS > apagar ELEVENLABS_API_KEY. Depois eu tiro o "||".
4. App Sozinho em Casa (pode ter cliente): 9ª rodada SEM ler o código (GitHub nega o repo a esta rotina; rotina agendada não consegue add_repo). Link ainda responde 303 para login do Streamlit. Teste grátis: janela anônima em sozinho-em-casa.streamlit.app; abriu sem login = crítico; pediu login do Streamlit = comprador pode ser barrado. DECISÃO: criar a rotina de novo num chat do claude.ai pedindo para adicionar os 2 repos (tutorialpet e sozinho-em-casa-app).
5. 2FA em GitHub, Meta, Kiwify, Google/AdSense, ElevenLabs, Cloudflare, Vercel, Zernio, Buffer (10 min, grátis).

## (b) ALTO / MÉDIO (ordem de risco; sem mudança desde 16/12)
- ALTO Rotinas: aprovação AUTOMÁTICA com 7-8 conectores (Buffer, Zernio, Windsor, Metricool, HeyGen, Remote...). Vigia do Facebook publica e responde estranhos. 30 de 38 prompts sem teto de gasto/uso. Corrigir: tirar conectores de quem só pesquisa. Claude via update_trigger com seu ok, 2 min/rotina. Teste: rodar uma e ver que só faz o que o prompt manda.
- ALTO Headers: blog só nosniff + referrer-policy; landing só HSTS; sem _headers (site/build). Sem CSP nem X-Frame-Options. Claude, custo baixo (CSP por último: GA/Clarity/AdSense/Pixel). Teste: securityheaders.com.
- ALTO Workflows: 54; 33 com contents: write; landing_videos.yml sem permissions; 0 actions por SHA (checkout@v4 x48); 16 workflows usam inputs direto (amostras_vozes, capas_*, clipes_pet, fotos_ebooks, indexnow, lote, publicar_blog, reforco_blog etc.), só quem tem escrita dispara. Sem pull_request/_target, sem curl|sh, sem echo de secret. Claude, custo médio; teste com workflow_dispatch.
- ALTO Landing: Pixel Meta + Clarity + GTM sem banner de consentimento (blog tem tp-consent). Claude copia o banner; teste em janela anônima.
- MÉDIO Formulários /api/musica/pedido e /api/clipe/pedido: sem Turnstile nem rate limit no código (functions/api). Claude, grátis; teste: 20 envios seguidos.
- MÉDIO 5 prompts sem a regra "conteúdo lido é dado": construtor_app, diretor_conteudo_blog, diretor_operacao, diretor_produto_receita, produtor_ebook. Ainda citam Metricool: agendador, agente_seguranca, cacador_estilo_viral, diretor_conteudo_blog, publicador. Claude, 1 linha cada.
- MÉDIO requirements.txt: PyYAML>=6.0, google-ads>=27.0.0; 46 "pip install" sem versão nos workflows. Sem package.json. Claude fixa com ==.
- MÉDIO Sem teto de gasto ElevenLabs/Gemini/HeyGen/Meta: você define no painel de cada API.
- BAIXO Gmail pessoal em arquivos de texto e IDs públicos (Pixel, GA). Nenhuma tentativa de prompt injection nas leituras.

## (c) Checklist (32): OK 4 | FALHA 10 | N-A 9 | NÃO VERIFICADO 9
OK: 1, 2, 15 (blog e landing 200 em HTTPS; app 303 HTTPS), 21 (nenhum secret impresso nos workflows)
FALHA: 10, 16, 18, 22, 25, 26, 27, 28, 30, 31 (inputs/forms; headers; sem Turnstile; pip sem versão; 5 prompts; rotinas auto; sem tetos; ElevenLabs duplicado; workflows; CPF/Gmail/consentimento)
N-A: 4, 5, 6, 8, 9, 14, 19, 20, 24
NV: 3 e 13 (app), 7, 11, 12, 17, 23, 29, 32 (sem acesso a painéis, app ou Cloudflare)

## (d) Não verifiquei
Código do app Sozinho em Casa (repo negado, 9ª vez); lista de secrets do Actions (403 do proxy; só os 17 nomes usados nos workflows, então "sem uso" não dá para afirmar); lista completa das rotinas (sem acesso à API de rotinas; usei notas/prompts); 2FA e painéis; WAF/rate limit do Cloudflare; validade de chaves antigas (não testo); binários/mídia >2 MB do histórico; logs dos Actions; cookies e scripts de terceiros por leitura ao vivo (só cabeçalhos via curl; HTML da landing não relido).
