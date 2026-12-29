# Vigia de Rotinas — Dados até 2026-12-29 15:19 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 0 (todas SUCCEEDED; Vigia = esta rodada; lembretes únicos futuros; desligadas = as de out/nov, de propósito).
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| Rotinas na nuvem | ok | todas SUCCEEDED, nenhuma vencida | — | sem fire_trigger |
| fabrica.yml | ok | verde 17:29Z (2 h) | — | — |
| publicar_blog.yml | ok | verde 14:21Z (artigo 29/12 no ar) | publicou o artigo com capa proibida (foto 0, visão fora) | CORRIGIDO: capa cand. 2 + build; blog_publicar_nuvem.py agora pula foto proibida/repetida quando a visão cai |
| AdSense | ok exceto histórico | auditoria 15:19 F | só resta buraco 25/11-08/12 (irreparável); capa proibida PASSA | — |
| FB/IG (Zernio) | ok | 28/12 (par) publicado; 30/12 agendado | 8 erros antigos (mídia 422) | já tratados; dia ímpar sem post é o certo |
| TikTok (Buffer) | ATENÇÃO | 29/12 10:20 F enviado; 30/12 e 31/12 agendados | 1 por dia (meta 3); créditos API Buffer = 0; 4 erros antigos (conta banida, nov) | E339/E342/E351 abertas |
| Issues abertas | 0 | — | — | — |
| ElevenLabs | sem dado | — | — | — |
Idade do último resultado: artigo hoje (29/12) | FB/IG 28/12 | fábrica verde 2 h | TikTok 29/12 10:20 F.
E34: conferir 19:19 F: capa do comedouros-interativos segue fora de fotos_proibidas (capas_coerentes não sobrescreve) + artigo de amanhã sem capa proibida.
