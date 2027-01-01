# Vigia de Rotinas — Dados até 2027-01-01 07:35 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 0 (todas as ativas com last_run SUCCEEDED; Vigia = esta rodada). Nenhuma next_run vencida. Desligadas desde 22/10 e 02/11 por decisão do Allan (não são falha).
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| Rotinas na nuvem | ok | Operador 31/12 07:41, Diretor Operação 01/01 21:41 F, Comentários 01/01 07:08 F | conector Buffer ("bufer") com login expirado (fora desta sessão) | só o Allan reconecta (login) |
| fabrica.yml | ok | verde 31/12 14:27 F (run 53008383730, ~17 h) | — | — |
| publicar_blog.yml | ok | verde 31/12 15:24 F (53016538832, ~16 h); run 53125120088 (promoção de hoje) em andamento | — | conferir 11:19 F (E34) |
| Blog | 1 hoje (como-adaptar-cachorro-adotado-adulto-na-nova-casa, 200, 07:45 F) | minutos | 2 publicações falharam (banco de fotos Pexels esgotado + visão 410) | corrigi blog_imagens_nuvem.py (pula ids usados, 5 páginas); run 53126987897 verde; issues #110/#111 fechadas |
| FB/IG (Zernio) | ok | último par 30/12; 0 agendados | dia ímpar (adendo 20/12) | Agendador 08:15/12:15/16:15 agenda o par de 02/01 (E359) |
| Zernio posts_list_failed | 8 antigos (out/dez) | sem erro novo | — | — |
| TikTok (Buffer) | sem dado | conector indisponível | V2.3 não verificável | Allan: reconectar Buffer |
| AdSense | 1 FALHA histórica | buraco 25/11 a 08/12 | não corrigível (sai da janela de 30 dias em ~07/01) | nenhuma |
| Issues abertas | 0 | — | — | — |
Idade do último resultado: artigo minutos | FB/IG ~2 dias (dia par) | TikTok sem dado | fábrica verde ~17 h.
