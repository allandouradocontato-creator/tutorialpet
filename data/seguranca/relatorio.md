Dados até 2026-12-16 08:37 (Fortaleza) — 8ª auditoria. Agente de Segurança. Só o que mudou desde 09/12 (repetidos resumidos).
Lido: histórico COMPLETO clonado (2.604 commits, 13 branches incl. media; 18.107 arquivos texto/código ≤2 MB; binários e mídia >2 MB não varridos), 54 workflows, 38 prompts, lista das rotinas (1ª página de 2), cabeçalhos dos 3 domínios, HTML da landing, functions/api. 0 buscas na web.

## (a) CRÍTICO / hoje (Allan)
1. Chaves no histórico: 0 achados reais (Google/Gemini, ElevenLabs, OpenRouter, GitHub, Meta, Slack, Telegram, chave privada, atribuições key/token/senha; 1 falso positivo base64 em fabrica/prototipo.html). Só .env.example. Nenhuma chave nova exposta.
2. CORREÇÃO do meu relatório de 09/12: o CPF (final …603-72) NÃO saiu de todos os branches. Segue na ponta de blog-banner-cookies e blog-video-artigo (ambos de 08/10: site/build/politica-de-privacidade.html e data/platform_compliance/...politica-de-privacidade.md) e no histórico: commits 3140f48e (15/09), fa356d44 e 2edf148f (14/10). Repo público = qualquer um lê. Decida: (A) você apaga esses 2 branches no GitHub (Branches > lixeira; o main não perde nada) e eu reescrevo o histórico com git filter-repo depois (quebra clones); ou (B) aceita e usa CNPJ onde o CPF valer.
3. ElevenLabs: TUTORIALPETELEVENLABS e ELEVENLABS_API_KEY seguem usados lado a lado (30 usos cada). Passos: ElevenLabs > Profile > API Keys > apagar a antiga, criar nova (user_read + limite) > GitHub > Settings > Secrets > Actions > colar em TUTORIALPETELEVENLABS > apagar ELEVENLABS_API_KEY. Depois eu tiro o "||".
4. App Sozinho em Casa (pode ter cliente): 8ª rodada SEM ler o código (GitHub nega o repo; esta rotina não consegue add_repo). Link responde 303 para login do Streamlit. Teste grátis: janela anônima em sozinho-em-casa.streamlit.app; abriu sem login = crítico; pediu login do Streamlit = comprador pode ser barrado. DECISÃO: liberar sozinho-em-casa-app (leitura) para esta rotina.
5. 2FA em GitHub, Meta, Kiwify, Google/AdSense, ElevenLabs, Cloudflare, Vercel, Zernio, Buffer (10 min, grátis).
(Resolvido: Diretor de Conteúdo e Audiência rodaram com sucesso em 14-15/12; o ACCESS_DENIED de 30/11 não se repete.)

## (b) ALTO / MÉDIO (ordem de risco)
- ALTO Rotinas: todas as vistas em aprovação AUTOMÁTICA, com 7-8 conectores (Docs, Buffer, Zernio, Windsor, Metricool, Remote, HeyGen; Vigia FB também ElevenLabs). Vigia do Facebook (2x/dia, Chrome logado) publica e responde estranhos; Rotina 1+1 tem Buffer/Zernio e push. Sem teto de gasto em nenhuma (29 de 38 prompts nem citam limite). Vigia de comentários dos anúncios e Medidor estão suspensos (PC ausente): hoje ninguém vigia comentário de anúncio. Corrigir: tirar Metricool/Windsor/HeyGen de quem não usa e ElevenLabs da Vigia FB. Quem: Claude via update_trigger com seu ok, 2 min/rotina. Teste: rodar uma e ver que só faz o que o prompt manda.
- ALTO Headers: blog só nosniff + referrer-policy; landing só HSTS; sem site/build/_headers; sem CSP/X-Frame-Options. Claude, custo baixo (CSP por último: GA/Clarity/AdSense/Pixel). Teste: securityheaders.com.
- ALTO Workflows: 54; 33 com contents: write; landing_videos.yml sem permissions; checkout@v4 x48, nenhuma action por SHA; ${{ inputs }} direto em run: em lote, clipes_pet, fotos_ebooks, indexnow (+reforco_blog, pelo relatório anterior; só quem tem escrita dispara). Sem pull_request/pull_request_target, sem curl|bash. Claude, custo médio; testar com workflow_dispatch.
- ALTO Landing: Pixel Meta (6 chamadas fbq) + Clarity + GTM sem banner de consentimento (o blog tem tp-consent). Claude copia o banner; teste em janela anônima.
- MÉDIO Formulários /api/musica/pedido e /api/clipe/pedido: só limite de tamanho; sem Turnstile nem rate limit no código. Endpoints de escrita (tick, video-upload, mp3-upload) exigem autorização e o webhook Kiwify valida assinatura: OK. Claude, grátis (Turnstile + regra no Cloudflare); teste: 20 envios seguidos.
- MÉDIO Prompts sem a regra "dado, não ordem" no arquivo: construtor_app, diretor_conteudo_blog, diretor_operacao, diretor_produto_receita, produtor_ebook (o texto da rotina que os chama traz a regra: mitiga). Ainda citam Metricool: agendador, agente_seguranca, cacador_estilo_viral, diretor_conteudo_blog, publicador. Claude, 1 linha cada.
- MÉDIO requirements.txt: PyYAML>=6.0, google-ads>=27.0.0; 46 linhas "pip install" sem versão nos workflows. Sem package.json. Claude fixa com ==.
- MÉDIO Sem teto de gasto ElevenLabs/Gemini/HeyGen/Meta: você define o limite no painel de cada API.
- BAIXO E-mail pessoal Gmail em 9 arquivos de texto (campanha_vsl_v12_sp.md, privacidade da landing) e IDs públicos (Pixel, GA). Nenhuma tentativa de prompt injection nas leituras.

## (c) Checklist (32): OK 4 | FALHA 10 | N-A 9 | NÃO VERIFICADO 9
OK: 1, 2 (varredura completa), 15 (blog 301 HTTP→HTTPS; landing HSTS; app 303 HTTPS), 21 (nenhum segredo impresso nos workflows)
FALHA: 10, 16, 18, 22, 25 (5 prompts sem a regra no arquivo; Vigia FB responde estranhos), 26, 27, 28, 30, 31 (CPF em 2 branches; Gmail; landing sem consentimento)
N-A: 4, 5, 6, 8, 9, 14, 19, 20, 24
NV: 3 (app), 7, 11, 12, 13 (app), 17 (WAF Cloudflare), 23, 29, 32 (webhook OK; backup/recuperação não vi)

## (d) Não verifiquei
Código do app Sozinho em Casa (repo negado, 8ª vez); lista de secrets do Actions (403 do proxy; só vi os 17 nomes usados nos workflows, então "sem uso" não dá para afirmar); 2ª página das rotinas (vi 10); 2FA e painéis; WAF/rate limit do Cloudflare; validade de chaves antigas (não testo chaves); binários/mídia >2 MB do histórico; logs reais dos Actions.
