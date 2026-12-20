# Vigia de Rotinas — Dados até 2026-12-20 15:25 (Fortaleza)
CORRIGI: 1 (reforço AdSense) | PRECISO DO ALLAN: 2 (liberar fire_trigger no modo automático; E274 Buffer sem crédito) | Rotinas falhando: 0 (meta zero). 15 ativas, todas SUCCEEDED; nenhuma next_run vencida (esta = PENDING normal).
| rotina | estado | último run | problema | idade / correção |
|---|---|---|---|---|
| Triggers ativas (15) | ok | SUCCEEDED 14-20/12 | - | sem fire necessário |
| Suspensas device_absent | aviso | 3 (Vigia FB semanais, Vigia comentários anúncios, Medidor de Testes) | dependem do PC do Allan | desligadas |
| fabrica.yml | verde | 20/12 15:24Z | - | ~3 h |
| publicar_blog.yml | verde | 20/12 16:22Z | - | artigo do dia no ar 16:26Z; 1/1 |
| Reprovados | ALERTA saúde | 8 em blog_reprovados.txt (6 com 3 tentativas) | reescrita esgotada | V33 aberta |
| FB / IG (Zernio) | ALERTA | último publicado 20/12 | 0 agendados; 21/12 vazio; 8 falhas antigas de mídia | V35; Agendador roda 16:15 F |
| TikTok (Buffer) | ALERTA | conta BANIDA (erro Buffer: account being banned, posts de nov) | créditos API 0 | E274 |
| AdSense | 2 FALHA | auditoria 20/12 | buraco 20/11-08/12 (sai ~08/01); 1 artigo sem fonte | reforco_blog.yml disparado (run 50662412404) |
| Issues | só SAUDE #85 #52 antigas | - | - | - |
Número do dia: rotinas falhando = 0. Funciona: fábrica verde + artigo do dia no ar (replicar: aprovado + publicar_blog). Falta: vídeo agendado 21/12 FB/IG; fire_trigger do Agendador negado pelo auto mode pela 4ª vez.
Conferir 19:19 F: Zernio 21/12 agendados; run do reforço.
