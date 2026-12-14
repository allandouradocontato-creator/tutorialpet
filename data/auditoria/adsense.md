# Auditoria AdSense (2026-12-14)

| Item | Resultado | Detalhe |
|---|---|---|
| pagina sobre | PASSA |  |
| pagina contato | PASSA |  |
| pagina politica-de-privacidade | PASSA |  |
| pagina termos | PASSA |  |
| ads.txt com pub-id | PASSA |  |
| robots.txt nao bloqueia Mediapartners/Google | PASSA |  |
| sitemap.xml | PASSA |  |
| volume >= 30 artigos | PASSA | 159 artigos |
| ultimo artigo <= 2 dias | PASSA | ultimo em 2026-12-13 (1 dias) |
| sem buracos > 3 dias nos ultimos 30 dias | FALHA | buracos: [('2026-11-20', '2026-11-25'), ('2026-11-25', '2026-12-08')] |
| artigos >= 900 palavras | PASSA | 0 curtos: [] |
| estrutura com >= 3 subtitulos | PASSA | [] |
| meta description em todos | PASSA | [] |
| autoria/assinatura visivel | PASSA | [] |
| capa unica por artigo | FALHA | 6 artigos em 3 grupos repetidos |
| sem capa proibida (agressiva) | FALHA | ['adotar-vira-lata-o-que-a-fazenda-de-resgate-de-zeze-di-camargo-ensina-ao-tutor'] |
| todos com capa | PASSA | [] |
| artigos de saude citam veterinario | PASSA | [] |
| TODOS os artigos com secao Fontes e referencias (>=2 links) | PASSA | 0 sem fonte: [] |
| sem texto de modelo visivel | PASSA |  |
| autor nomeado (pessoa) nos artigos | PASSA | byline ainda 'Equipe Tutorial Pet' |
| Sobre tem secao de equipe/autor | PASSA |  |
| privacidade cita Google/AdSense e cookies | PASSA |  |

## Corrigir (3)
- **sem buracos > 3 dias nos ultimos 30 dias**: buracos: [('2026-11-20', '2026-11-25'), ('2026-11-25', '2026-12-08')] -> manter 1+ artigo/dia
- **capa unica por artigo**: 6 artigos em 3 grupos repetidos -> refazer por tema (config/capas_refazer.txt)
- **sem capa proibida (agressiva)**: ['adotar-vira-lata-o-que-a-fazenda-de-resgate-de-zeze-di-camargo-ensina-ao-tutor'] -> trocar
