# Vigia de Rotinas — Dados até 2027-01-01 15:25 (Fortaleza)
Número do dia: rotinas falhando/suspensas = 0 (21 ativas, todas last_run SUCCEEDED; Vigia = esta rodada). Nenhuma next_run vencida. Desligadas por decisão do Allan (22/10, 02/11) não contam.
| item | estado | último run / idade | problema | correção |
|---|---|---|---|---|
| Rotinas na nuvem | ok | Comentários 15:08 F, Diária 1+1 12:17 F, Agendador 12:15 F, Produto 12:31 F | Buffer ("bufer") pede reconexão (V39, login do Allan) | só o Allan reconecta |
| fabrica.yml | ok | verde 01/01 14:39 F (53174705208, <1 h) | — | — |
| publicar_blog.yml | ok | verde 01/01 07:40 F (53126987897) | issue 112: 2 aprovados fora do ar (o-que-diz-a-lei-..., como-conquistar-a-confianca-...) | dispatch REST 15:24 F; conferir 19:19 F |
| Blog | 1 hoje (200), último 01/01 07:45 F | ~8 h | piso 1/dia cumprido | — |
| FB/IG (Zernio) | atenção | 0 agendados; último par gato/potinho | 02/01 é dia par: precisa estar agendado antes das 16:15 F (E359) | Agendador roda 16:15 F sozinho; 19:19 F conferir e, se vazio, fire_trigger 1x |
| Zernio posts_list_failed | 8 antigos (out/dez) | sem erro novo | — | — |
| TikTok (Buffer) | sem dado | conector desconectado | V2.3 não verificável | Allan: reconectar Buffer |
| AdSense | 1 FALHA histórica | buraco 25/11 a 08/12 | não corrigível; sai da janela em ~07/01 | nenhuma |
| Issues abertas | 0 | — | — | — |
Idade do último resultado: artigo horas | FB/IG ~1 dia (dia ímpar) | TikTok sem dado | fábrica verde ~3 h.
