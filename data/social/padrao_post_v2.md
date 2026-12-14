# PADRÃO DE POST V2 — Facebook + Instagram (decisão do Allan, 14/12/2026)
Vale para FB e IG (Reels, mesmo vídeo). TikTok NÃO muda agora. Prompts que apontam para este arquivo: agendador.md, operador_audiencia.md, rotina_diaria_1mais1.md.

## Cadência
1 post a cada 2 dias (14, 16, 18, 20/12...), FB 10:00 e IG 11:00. Dia ímpar sem post novo em FB/IG. Estoque alvo: 2 posts à frente.

## Base que justifica (Zernio, 08 a 13/12/2026)
IG: pulos de 48% a 78%. Tempo médio de 4 a 9 s em vídeos de 36 a 57 s (a pessoa sai antes do meio). 3 compartilhamentos e 2 comentários em 30 posts. 3 seguidores novos, todos de posts de comportamento de gato. Conclusão: vídeo longo, gancho fraco e sem motivo para compartilhar.

## O vídeo
1. Duração 15 a 25 s.
2. Gancho FALADO e em LEGENDA GRANDE nos 2 primeiros segundos, em forma de PERGUNTA, até 6 palavras, sem "Você sabia" (portão: scripts/portao_gancho.py).
3. Tema: "por que seu pet faz isso?" (comportamento estranho explicado). Começa por GATO (único que trouxe seguidor); cachorro só depois de gato provar.
4. Estrutura: pergunta (0-2 s) → cena do comportamento (2-6 s) → motivo em 1 frase simples (6-14 s) → o que o tutor pode fazer, 1 dica (14-20 s) → fecho (20-25 s).
5. Fecho fixo, nesta ordem: "Manda para quem tem um gato assim." + "Segue para ver a parte 2." (na parte 2: "Segue para ver o próximo.").
6. SÉRIES DE 2 PARTES. Parte 1 abre o mistério e termina em gancho; parte 2 (2 dias depois) resolve. Cada parte se entende sozinha.
7. Regras de sempre: voz da Duda (Marianne), carimbo (patinha + marca), clipes fofos e com cara de Brasil (sem neve), corte de no máx. 2 s por cena, música animada baixa que não atrapalha a voz, legenda grande = a fala, nunca a palavra "cão", sem alegação médica (saúde = "se notar algo diferente, fale com um veterinário", sem dose nem diagnóstico), rótulo de IA ligado, -14 LUFS no mix final, gato nunca misturado com cachorro, raça citada = raça mostrada.

## A legenda (FB e IG)
- Curta: 1 frase de valor + 1 PERGUNTA só (de 1 palavra de resposta, ex.: "Seu gato faz isso?").
- NÃO escrever "busque no blog", "link na bio" nem "comenta GUIA".
- Hashtags: IG 3 a 5, FB 0 a 3 (config/estrategia_social.yaml); nunca #fyp #viral.
- LINK DO ARTIGO NO PRIMEIRO COMENTÁRIO (Zernio firstComment), só com o artigo no ar (HTTP 200). Sem artigo no ar, o post espera.

## O que sai da grade de FB/IG
- Repost de terceiros como linha principal no Facebook (fora; pode virar extra raro só com ordem do Allan).
- Vídeo longo (36 a 57 s), cartão estático, meme de banco, react de produto.

## Medição (a cada post)
Leitura em 48 h (Zernio analytics). Meta: IG pulos < 45%, >= 1 compartilhamento, >= 1 seguidor novo. 1 linha em data/audiencia/aprendizado.md: `data | rede | formato v2 | gancho | pulos IG / tempo médio / compart. / seguidores / views | decisão`. Se NÃO bater: trocar o gancho no post seguinte (outra pergunta, outro comportamento) e dizer isso na linha. Amostra pequena: direção, não causa.

## Antes de gastar
Roteiro aprovado pelo Allan ANTES de voz ou vídeo. Avisar o gasto de ElevenLabs/HeyGen em % do saldo restante antes de gastar, inclusive prévias. Teste em versão leve.
