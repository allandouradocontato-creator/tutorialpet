# Vigia de Rotinas — Dados até 2026-12-25 11:20 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 0 (Vigia 14:19Z está PENDING = esta rodada). 26 rotinas desligadas desde 22/10 por decisão (ver 17 Retomada).
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| Rotinas ativas (14) | ok | todas SUCCEEDED | nenhuma vencida | — |
| fabrica.yml | verde | 25/12 07:22 F (dispatch 51769830178) | cron 06:07 F perdido de novo; rascunho do dia saiu 07:30 F sem aprovação | rascunho promovido (abaixo) |
| publicar_blog.yml | rodando | run 51798789734 disparado 11:20 F por push | 24/12 11:41Z falhou (issue #102 aberta) | aguardar run; conferir 15:19 F (E34) |
| Blog (idade) | 0 artigo hoje às 11:20; último no ar 24/12 15:26 UTC (~20 h) | — | abaixo do piso 1/dia | promovi `o-que-colocar-no-tapete-de-lamber-para-cachorro 0` (commit fc2a7ec) |
| Issues abertas | #101, #102 (blog não publicou 23 e 24/12), #103 SAUDE | — | #103 = 0 artigo hoje | fecham quando o artigo sair |
| FB/IG (Zernio) | ok | últimos publicados 24/12; 1 agendado dia par 26/12 | 28/12 sem pacote v2 | ímpar vazio é o certo (adendo 20/12); 8 erros antigos de mídia (nov/dez) |
| TikTok (Buffer) | atenção | agendados 26, 27 e 28/12 | hoje 25/12 sem post agendado; 4 erros antigos (conta banida, nov) | sem pacote v2 aprovado; Agendador roda 12:15 F |
| Créditos ElevenLabs | sem dado | — | — | — |
| AdSense | 1 FALHA | buraco nov/dez (histórico) | não corrigível | seguir 1 artigo/dia |
Funciona: fábrica verde, estoque TikTok até 28/12, FB/IG até 26/12. Falta: pacote padrao_post_v2 aprovado para 28/12 e TikTok 29/12+; teste grátis: mover cron da fábrica do minuto :07 para fora do pico.
