# Vigia de Rotinas — Dados até 2026-12-16 11:19 (Fortaleza)
TUDO OK | CORRIGI: 0 (o dispatch das 07:25 foi confirmado) | PRECISO DO ALLAN: 0 | Rotinas falhando hoje: 0 (meta zero). 24 rotinas lidas; ativas todas SUCCEEDED; Vigia = esta rodada (PENDING).
| rotina | estado | último run | problema | idade do último resultado / correção |
|---|---|---|---|---|
| Rotinas ativas (Diretores, Auditor, Segurança, 1+1, Operador, Agendador, Vigia FB, Estrategista, Vigia comentários, Medidor) | ok | SUCCEEDED 14-16/12 | - | < 24 h (Estrategista seg., Dir. Conteúdo seg/qui, Produto ter/sex, conforme cron); nenhuma next_run vencida |
| Clipes E1 E2 E9 (lembrete) | agendado 15:02 | - | depende do PC do Allan | sem ação |
| fabrica.yml | verde | 16/12 04:29Z | - | ~7 h (limite 30 h) |
| publicar_blog.yml | verde | 16/12 10:23Z (dispatch das 07:25, E34 ok) | - | artigo no ar 16/12 10:32Z (~1 h; commit site/build); 189 páginas |
| Blog hoje | 1 artigo (piso 1/dia) | - | - | OK |
| FB / IG | ok | FB 16/12 13:03Z, IG 14:02Z | - | ~1 h |
| TikTok (Buffer) | ok | 16/12 13:23Z; agendado 17/12 13:20Z | 1/dia | ~1 h |
| Zernio falhas | antigas | 8 posts (mídia/URL, Out-Dez) | sem erro novo | sem ação |
| Issues | #92/#93 antigas (publicação já superada), #52 #85 | - | - | #93 superada: artigo no ar |
| AdSense | 1 FALHA | buraco histórico 20/11-08/12 | não corrigível | capa/fontes PASSA |
| ElevenLabs | sem leitura | - | sem dado | - |
| Home do blog (WebFetch) | sem leitura | - | permissão negada; idade medida pelo commit | - |
Número do dia: rotinas falhando/suspensas = 0. Funciona: dispatch manual do publicar_blog após promoção da fábrica. Habilidade que falta: a fábrica disparar publicar_blog sozinha após promover (teste grátis: dispatch ao fim da fabrica.yml).
