Dados até 2026-12-30 08:24 (Fortaleza) — 10ª auditoria. Agente de Segurança. Só o que mudou desde 23/12; o resto resumido.
Lido: histórico COMPLETO (2.973 commits, 13 branches incl. media; texto, sem fontes/mídia), 54 workflows, 38 prompts, requirements, functions/api, cabeçalhos dos 3 domínios (curl), landing e blog (HTML), lista de rotinas (1ª página). 0 buscas na web. Desde 23/12: 161 commits, nenhum em .github, config/prompts ou functions.

## (a) CRÍTICO / hoje (Allan)
1. Chaves no histórico: 0 achados reais (Google, GitHub, OpenRouter, ElevenLabs, Slack, Meta, AWS, chave privada, key/token/senha). Único falso positivo: fabrica/prototipo.html (base64). Só existe .env.example.
2. CPF (final …-72) AINDA no repo público: branches blog-banner-cookies e blog-video-artigo (site/build/politica-de-privacidade.html:124 e data/platform_compliance/.../politica-de-privacidade.md:22) e 2 commits no histórico. Main limpa. Decida: (A) você apaga os 2 branches no GitHub (aba Branches > lixeira) e eu reescrevo o histórico com git filter-repo (quebra clones); ou (B) aceita o risco. 4ª semana sem decisão.
3. ElevenLabs: TUTORIALPETELEVENLABS e ELEVENLABS_API_KEY seguem lado a lado (30 usos cada). ElevenLabs > Profile > API Keys > apagar a antiga, criar nova (user_read + limite) > GitHub > Settings > Secrets > Actions > colar em TUTORIALPETELEVENLABS > apagar ELEVENLABS_API_KEY. Eu tiro o "||" depois.
4. App Sozinho em Casa (pode ter cliente): 10ª rodada SEM ler o código (GitHub nega o repo; rotina agendada não pode add_repo). Link responde 303 para login do Streamlit. Teste grátis: janela anônima em sozinho-em-casa.streamlit.app; abriu sem login = crítico; pediu login Streamlit = comprador pode ser barrado. DECISÃO: criar esta rotina de novo num chat do claude.ai pedindo para adicionar os 2 repos (tutorialpet e sozinho-em-casa-app).
5. 2FA em GitHub, Meta, Kiwify, Google/AdSense, ElevenLabs, Cloudflare, Vercel, Zernio, Buffer (10 min, grátis).

## (b) ALTO / MÉDIO (ordem de risco)
- ALTO Rotinas (NOVO, lista via list_triggers, 1ª página): 8 de 9 ativas na página têm aprovação AUTOMÁTICA; 5 levam 7-8 conectores (Buffer, Zernio, Windsor, Metricool, HeyGen, ElevenLabs, Remote) mesmo quem só lê/decide (Garimpo IG, Diretor de Operação, Diretor de Conteúdo, 1+1). Garimpo de dicas IG: só leitura, mas tem push no repo + todos os conectores de publicar; já acabou (24-28/12) e segue ligada (recorre todo dez): sugiro você excluir. Vigia FB posta/responde com Metricool/Buffer/Zernio. 6 lembretes "Perfil pessoal" publicam no seu perfil (ligados ao seu PC, autorizados por você em 29/12): ok, mas expiram sozinhos. Corrigir: tirar Metricool/Windsor/HeyGen de quem não usa. Claude via update_trigger com seu ok, 2 min/rotina. Teste: rodar uma e ver só o que o prompt manda.
- ALTO Headers: blog só nosniff + referrer-policy; landing (Vercel) só HSTS; sem _headers em site/build; ambos com access-control-allow-origin:*. Sem CSP nem X-Frame-Options. Claude, custo baixo (CSP por último: GA/Clarity/AdSense/Pixel). Teste: securityheaders.com.
- ALTO Workflows: 54; 33 com contents: write; landing_videos.yml sem permissions; 0 actions por SHA (checkout@v4 x48); 16 usam inputs direto no shell (amostras_vozes, capas_*, lote, publicar_blog, reforco_blog, indexnow...), só quem tem escrita dispara. Sem pull_request/_target, sem curl|sh, sem echo de secret. Claude, custo médio; teste com workflow_dispatch.
- ALTO Landing: Pixel Meta (fbq x6) + Clarity + GA sem banner de consentimento (blog tem tp-consent). Claude copia o banner; teste em janela anônima.
- MÉDIO Formulários /api/musica/pedido e /api/clipe/pedido: limite de tamanho (2 KB) mas sem Turnstile nem rate limit no código. Claude, grátis; teste: 20 envios seguidos.
- MÉDIO Prompts sem a regra "conteúdo lido é dado": construtor_app, diretor_conteudo_blog, diretor_operacao, diretor_produto_receita, produtor_ebook (+ diretor_audiencia, publicador, departamentos). Ainda citam Metricool/Windsor: agendador, agente_seguranca, auditor_anuncios, cacador_estilo_viral, diretor_conteudo_blog, publicador. 17 de 38 sem teto de gasto/uso. Claude, 1 linha cada.
- MÉDIO requirements.txt: PyYAML>=6.0, google-ads>=27.0.0; 46 "pip install" sem versão nos workflows. Sem package.json. Claude fixa com ==.
- MÉDIO Sem teto de gasto ElevenLabs/Gemini/HeyGen/Meta: você define no painel de cada API.
- BAIXO Gmail pessoal (9 arquivos) e IDs públicos (Pixel, GA). Nenhuma tentativa de prompt injection nas leituras.
- OK confirmado (antes NV): webhooks Kiwify (HMAC), fal (segredo ?k=) e tick/fila (token) validam antes de agir.

## (c) Checklist (32): OK 4 | FALHA 10 | N-A 9 | NÃO VERIFICADO 9
OK: 1, 2, 15 (blog/landing 200 HTTPS, http→301; app 303 HTTPS), 21 (nenhum secret impresso nos workflows)
FALHA: 10, 16, 18, 22, 25, 26, 27, 28, 30, 31 (inputs/forms; headers; sem Turnstile; pip sem versão; 5+ prompts; rotinas auto; sem tetos; ElevenLabs duplicado; workflows; CPF/Gmail/consentimento)
N-A: 4, 5, 6, 8, 9, 14, 19, 20, 24
NV: 3 e 13 (app), 7, 11, 12, 17, 23, 29, 32 (sem acesso a painéis, app ou Cloudflare; 32 parcial: webhooks OK, backup/recuperação sem prova)

## (d) Não verifiquei
Código do app Sozinho em Casa (repo negado, 10ª vez); lista de secrets do Actions (403 do proxy; só os 17 nomes usados nos workflows, "sem uso" não dá para afirmar); rotinas além da 1ª página da lista (há mais); 2FA e painéis; WAF/rate limit do Cloudflare; validade de chaves antigas (não testo); binários/mídia e fontes do histórico; logs dos Actions; cookies (só cabeçalhos; nenhum set-cookie no blog/landing).
