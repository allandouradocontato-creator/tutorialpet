# Vigia de Rotinas — Dados até 2026-12-29 11:30 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 0 (todas SUCCEEDED; Vigia = esta rodada; Cuba/A bola são lembretes únicos futuros; desligadas = as de out/nov, de propósito).
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| Rotinas na nuvem | ok | todas SUCCEEDED, nenhuma vencida | — | sem fire_trigger |
| fabrica.yml | ok | dispatch 07:20 F verde (15 min); cron 06h perdido de novo | blog 0 hoje às 11:19 | rascunho novo promovido |
| publicar_blog.yml | aguardando | última verde 28/12 11:20 F | artigo de 29/12 ainda não no ar | promovi como-escolher-comedouros-interativos-seguros-para-caes-de-pequeno-porte (push dispara); E34: conferir 15:19 F |
| AdSense | CORRIGIDO | capas_coerentes 10:26Z recolocou a capa proibida | capa agressiva voltou em regras-de-convivencia-... | capa trocada (candidata 1), build, auditoria: capa proibida PASSA; buraco 25/11-08/12 irreparável |
| FB/IG (Zernio) | ok | 28/12 (par) publicados; 30/12 agendado | 8 posts em erro antigos (mídia 422) | já tratados; dia ímpar sem post é o certo |
| TikTok (Buffer) | ATENÇÃO | 29/12 10:20 F enviado; agendados 30/12 e 31/12 | 1 por dia (meta 3); créditos API Buffer = 0 | E339/E342 abertas (pagamento do Allan) |
| Issues abertas | 0 | — | — | — |
| ElevenLabs | sem dado | — | — | — |
Idade do último resultado: artigo ~23 h (28/12; hoje 0) | FB/IG 28/12 | fábrica verde 4 h | TikTok 29/12 10:20 F.
E34: conferir 15:19 F: publicar_blog verde + artigo 29/12 200 + AdSense sem FALHA de capa (a capa pode ser sobrescrita de novo por capas_coerentes; se voltar, incluir hash em fotos_proibidas ja existe: investigar por que o job repete o mesmo slug).
