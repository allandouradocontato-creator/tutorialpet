Dados até 2026-12-09 07:50 (Fortaleza) | CORRIGI: 0 (1 em andamento) | PRECISO DO ALLAN: 1 | Número do dia: rotinas falhando = 5 (meta 0)
| rotina | estado | último run | idade | problema | correção |
|---|---|---|---|---|---|
| Medidor, Vigia FB, Dir. Operação, Dir. Produto, Agendador, 1+1, Op. Audiência, Vigia comentários | ok | 08-09/12 SUCCEEDED | <20 h | - | - |
| Dir. Conteúdo (30/11), Dir. Audiência (01/12), Auditor Anúncios (01/12), Segurança (25/11), Estrategista (30/11) | FALHA | FAILED ACCESS_DENIED | 8-14 dias | sem disparo; fire_trigger bloqueado pela regra auto (V-DISPARO) | Allan: 'dispare agora' nessas 5 |
| fabrica.yml | verde | 08/12 18:43 F | 13 h | - | - |
| publicar_blog.yml | FALHOU 09/12 23:06 F (48210375802) | push | 8 h | blog_imagens_nuvem: Gemini HTTP 429 (cota); slug o-que-fazer-quando-o-cachorro-come-muito-rapido saiu de blog_aprovados e NÃO foi ao ar (404); issue #90 | dispatch REST com slug+indice 0 (run 48280513119, em andamento às 07:50 F) |
| Blog | ALERTA | 0 artigos hoje | - | piso 1/dia; aguarda run acima | conferir E34 na ronda 11:19 (curl 200) |
| FB/IG (Zernio) | ok | publicado 08/12 | <24 h | 8 posts em falha, todos de 06-08/12 (mídia 422/URL), sem novo | Agendador refaz |
| TikTok (Buffer) | fila ok | 9 agendados até 13/12 | - | conta TikTok banida (E232, só Allan) | - |
