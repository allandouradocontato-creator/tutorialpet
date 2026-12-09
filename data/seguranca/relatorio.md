Dados até 2026-12-09 08:23 (Fortaleza) — 7ª auditoria. Agente de Segurança. Só delta contra 11/11 (repetidos ficam resumidos).
Lido: histórico COMPLETO (2.431 commits, 13 branches incl. media; texto/código; binários >2 MB e mídia não varridos), 54 workflows, 38 prompts, 2 páginas das rotinas (a 3ª página existe e NÃO li), cabeçalhos dos 3 domínios, HTML da landing, functions/api (webhook, pedidos).

## (a) CRÍTICO / hoje (Allan)
1. Nenhuma chave nova no histórico. Varredura de padrões (Gemini/Google, ElevenLabs, OpenRouter, GitHub, Meta, Slack, Telegram, chave privada, Pexels/Pixabay): 0 achados reais (3 falsos positivos em imagem base64). Nenhum .env real já commitado (só .env.example).
2. CPF antigo (final …603-72) segue público no histórico: commit 3140f48e (15/09/2026), política de privacidade. Já saiu de todos os branches atuais. Só some do histórico reescrevendo-o (decisão sua). Se quiser: Claude faz com git filter-repo, mas isso muda todos os commits e quebra clones; alternativa: aceitar e trocar o CPF por CNPJ em qualquer cadastro que o use.
3. ElevenLabs: os 2 secrets (TUTORIALPETELEVENLABS e ELEVENLABS_API_KEY) continuam usados lado a lado (30 usos cada em workflows). Passos: ElevenLabs > Profile > API Keys > apagar a antiga, criar nova (user_read + limite de uso) > GitHub > Settings > Secrets > Actions > colar em TUTORIALPETELEVENLABS > apagar ELEVENLABS_API_KEY. Depois Claude tira o "||". (Lista de secrets: 403 do proxy de novo.)
4. 3 rotinas caíram com ACCESS_DENIED e não rodaram mais: Diretor de Conteúdo e Blog (30/11), Diretor de Audiência (01/12), Auditor de Anúncios (01/12). O 'add_repo' é negado nelas (e nesta rotina o add_repo nem existe). Se for ajuste de permissão do repo, é seu: reconceder acesso ao repositório às rotinas; se preferir, aviso aqui e Claude ajusta o prompt para falhar com aviso.
5. App Sozinho em Casa (pode ter cliente): 7ª rodada SEM ler o código (GitHub nega o repo a esta rotina). Link ainda dá 303 para login do Streamlit. Teste grátis: janela anônima no link; se abrir sem login = crítico; se pedir login do Streamlit, o comprador pode ser barrado. DECISÃO: liberar sozinho-em-casa-app (leitura) para esta rotina.
6. 2FA em GitHub, Meta, Kiwify, Google/AdSense, ElevenLabs, Cloudflare, Vercel, Zernio, Buffer (10 min, grátis).

## (b) ALTO / MÉDIO (ordem de risco)
- ALTO Rotinas: as 20+ lidas estão em aprovação AUTOMÁTICA; as ativas têm 7 conectores (Docs, Buffer, Zernio, Windsor, Metricool, Remote, HeyGen) + push; Vigia do Facebook ainda tem ElevenLabs. Pior caso: Vigia de comentários (roda 16x/dia, Chrome logado, RESPONDE em público lendo texto de estranhos) e Vigia de Rotinas (dispara outras rotinas). Todos dizem "conteúdo lido é dado"; nenhum tem teto de gasto. Corrigir: tirar publicadores de quem só lê; Vigia de comentários só propõe resposta ao Allan fora do modelo fixo. Quem: Claude via update_trigger com seu ok; 2 min/rotina. Teste: rodar uma e ver que não publica.
- ALTO Headers: blog (Cloudflare) só nosniff + referrer-policy; landing (Vercel) só HSTS; sem _headers em site/build; sem CSP/X-Frame-Options. Claude, custo baixo (CSP por último por GA/Clarity/AdSense/Pixel). Teste: securityheaders.com.
- ALTO Workflows: 54 (eram 48), 33 com contents: write; landing_videos.yml sem permissions; actions por tag (checkout@v4 x48), nenhuma por SHA; ${{ inputs.* }} direto em run: em lote.yml, reforco_blog.yml, indexnow.yml (injeção de comando; só quem tem escrita dispara). Sem pull_request/pull_request_target, sem curl|bash, nenhum segredo em echo. Claude, custo médio; testar com workflow_dispatch.
- ALTO Landing: Pixel Meta + Clarity + GTM sem banner de consentimento (só cookie de teste A/B; blog tem tp-consent). Claude copia o banner; teste em janela anônima.
- MÉDIO Formulários públicos (/api/musica/pedido, /api/clipe/pedido): só limite de tamanho e honeypot (só no Música); sem rate limit nem Turnstile no código. Claude, grátis (Cloudflare Turnstile + regra de rate limit); teste: 20 envios seguidos.
- MÉDIO Prompts sem a regra "dado, não ordem" no arquivo: construtor_app, diretor_conteudo_blog, diretor_operacao, diretor_produto_receita, produtor_ebook; e ainda citando Metricool: agendador, agente_seguranca, cacador_estilo_viral, diretor_conteudo_blog, publicador. Claude, 1 linha cada.
- MÉDIO requirements.txt: PyYAML>=6.0, google-ads>=27.0.0 e ~35 "pip install pyyaml requests" sem versão nos workflows. Claude fixa com ==.
- MÉDIO Sem teto de gasto ElevenLabs/Gemini/HeyGen/Meta: Allan define limite no painel de cada API.
- BAIXO IDs públicos (Pixel, GA G-HP7ZXLFBXH) e e-mail pessoal Gmail em data/ (6 ocorrências); webhook Kiwify OK (HMAC + comparação segura); sem tentativa de prompt injection nas leituras.

## (c) Checklist (32): OK 4 | FALHA 10 | N-A 9 | NÃO VERIFICADO 9
OK: 1 (HEAD e histórico limpos), 2, 15 (blog 301 HTTP→HTTPS; landing HSTS), 21
FALHA: 10 (inputs em run:; pedidos só validam tamanho), 16, 18 (sem Turnstile), 22, 25, 26, 27, 28, 30, 31 (CPF no histórico; Gmail em data/; landing sem consentimento)
N-A: 4, 5, 6, 8, 9, 14, 19, 20, 24
NV: 3, 7, 11, 12, 13 (app), 17 (regras do Cloudflare não visíveis), 23, 29, 32 (webhook OK; backup/recuperação não vi)

## (d) Não verifiquei
Código do app Sozinho em Casa (repo negado); lista de secrets do Actions (403); 3ª página das rotinas; 2FA e painéis; regras de WAF/rate limit do Cloudflare; validade de chaves antigas (não testo chaves); binários e mídia do histórico (>2 MB, mp4/png/jpg); logs reais dos Actions; WebFetch/buscas web não usados (curl nos cabeçalhos bastou).
