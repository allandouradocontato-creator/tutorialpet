"""Aplica o padrão do Tutorial Pet ao roteiro do dia: GANCHO universal -> CONTEÚDO -> CTA, na voz da Duda.

Reescreve data/social/roteiros/<slug>.json IN-PLACE (guarda a cópia original em <slug>.original.json):
- gancho_3s: molde de config/ganchos_universais.yaml (alterna, nunca repete o do dia anterior), até ~12 palavras;
- cenas[].narracao: mesmo conteúdo factual, com tags de emoção da Duda (config/duda.yaml, registros_de_voz);
- chamada_final: CTA curto (config/ganchos_universais.yaml) + assinatura da Duda.
Se qualquer passo falhar ou a validação reprovar, NÃO mexe no roteiro (a fábrica segue com o original).
Uso: python agents/20_roteirista_duda/aplicar_padrao.py <slug>
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import yaml  # noqa: E402
from agent import BLOQUEIO_TOM, norm  # noqa: E402

# ordem = mais fortes primeiro; usada também pelo gerador de lote (agente 27)
# abertura_idade PAUSADO em 08/10/2026 (resultado fraco no nosso perfil; ver config/ganchos_universais.yaml); reativar só com revelação concreta e curta
# Rotação de teste (08/10/2026): só ganchos que abrem com um PROBLEMA concreto, espelhando os vídeos que mais performaram.
# 22/10/2026 (Juiz de Qualidade, ensaio: ganchos atuais 4,0/10): abertura_erro, abertura_situacao e abertura_pare sao os
# ganchos BANIDOS (1,5-1,7 s de tempo medio). So entram moldes de pergunta concreta de rotina, de preferencia com numero.
# 23/10/2026 (ordem do Allan; causa raiz do estoque curto): o Guardiao compara com os ULTIMOS 5 videos, mas o rodizio tinha so 3 moldes,
# entao TODO video novo caia em "gancho repetido" e ficava preso. O rodizio precisa ter MAIS moldes que a janela do Guardiao (5): agora 6.
# Entraram 3 moldes que nao prometem resultado/prazo nem alegacao de saude; os BANIDOS (erro, situacao, pare) continuam fora.
MOLDES_SEGUROS = ["abertura_problema_pet", "abertura_pergunta_numero", "abertura_dor",
                  "abertura_lista_ninguem_conta", "abertura_chamada_direta", "abertura_pensar"]
assert len(MOLDES_SEGUROS) > 5, "rodizio de moldes tem que ser maior que a janela do Guardiao (ULTIMOS_CTA=5)"
# fora da rotação por ora: abertura_pov, abertura_laco_aberto, abertura_confissao

SAUDE = re.compile(r"veterin|vacina|doen|sintoma|remédio|remedio|engasg|vômit|vomit|diarre|intoxic", re.I)


def _pasta_estado() -> Path:
    """Na nuvem a pasta do repositório nasce limpa a cada rodada; o estado do rodízio vive na branch media (DUDA_ESTADO)."""
    import os
    return Path(os.environ.get("DUDA_ESTADO") or ROOT / "data" / "social" / "duda")


def escolher_molde(g: dict, slug: str) -> dict:
    estado = _pasta_estado() / "_ultimo_gancho.txt"
    seguros = MOLDES_SEGUROS  # só moldes que NÃO prometem resultado/prazo (evita alegação de saúde inventada)
    existentes = {m["id"] for m in g["moldes"]}
    ids = [i for i in seguros if i in existentes]
    ultimo = estado.read_text(encoding="utf-8").strip() if estado.exists() else ""
    prox = ids[(ids.index(ultimo) + 1) % len(ids)] if ultimo in ids else ids[0]
    return next(m for m in g["moldes"] if m["id"] == prox)   # o estado só é gravado quando o padrão é aplicado


def escolher_cta(g: dict) -> tuple[str, int]:
    estado = _pasta_estado() / "_ultimo_cta.txt"
    ctas = g["cta_moldes"]
    try:
        i = (int(estado.read_text(encoding="utf-8").strip()) + 1) % len(ctas)
    except (OSError, ValueError):
        i = 0
    return ctas[i], i


def gravar_estado(molde_id: str, cta_idx: int) -> None:
    pasta = _pasta_estado()
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "_ultimo_gancho.txt").write_text(molde_id, encoding="utf-8")
    (pasta / "_ultimo_cta.txt").write_text(str(cta_idx), encoding="utf-8")


def validar(r: dict, d: dict, g: dict) -> list[str]:
    erros = []
    permitidas = set(d["tags_elevenlabs_permitidas"])
    textos = [r.get("gancho_3s", ""), r.get("chamada_final", ""), *[c.get("narracao", "") for c in r.get("cenas", [])]]
    if not r.get("cenas"):
        erros.append("sem cenas")
    for t in textos:
        for tag in re.findall(r"\[([^\]]*)\]", t):
            if tag.strip().lower() not in permitidas:
                erros.append(f"tag não permitida: [{tag}]")
        for pad in BLOQUEIO_TOM:
            if re.search(pad, norm(t)):
                erros.append(f"alegação/tom proibido ({pad})")
    if len(re.sub(r"\[[^\]]*\]", "", r.get("gancho_3s", "")).split()) > 14:
        erros.append("gancho com mais de 14 palavras")
    if sum(t.count("[excited]") for t in textos) > 1:
        erros.append("mais de um [excited]")
    if re.search(r"\[[^\]]*\]", r.get("gancho_3s", "")) and "[excited]" in r.get("gancho_3s", ""):
        erros.append("gancho sem [excited]")
    if re.search(r"em \d+ dias|em poucos dias|resultado garantido|cura|garant", norm(r.get("gancho_3s", ""))):
        erros.append("gancho promete resultado/prazo")
    if "[laughs]" in " ".join(textos):
        erros.append("risada proibida")
    return erros


def main() -> int:
    slug = sys.argv[1]
    rot = ROOT / "data" / "social" / "roteiros" / f"{slug}.json"
    r = json.loads(rot.read_text(encoding="utf-8"))
    d = yaml.safe_load((ROOT / "config" / "duda.yaml").read_text(encoding="utf-8"))
    g = yaml.safe_load((ROOT / "config" / "ganchos_universais.yaml").read_text(encoding="utf-8"))
    molde = escolher_molde(g, slug)
    cta, cta_idx = escolher_cta(g)
    saude = bool(SAUDE.search(json.dumps(r, ensure_ascii=False)))
    registro = d["registros_de_voz"]["serio" if saude else "alegre"]
    from core.llm import gerar_texto

    base = {"titulo": r.get("titulo_video"), "gancho_original": r.get("gancho_3s"),
            "cenas": [{"narracao": c.get("narracao")} for c in r["cenas"]], "chamada_original": r.get("chamada_final")}
    falha = ""
    for _ in range(3):
        prompt = (
            "Você adapta o roteiro de um vídeo curto do Tutorial Pet para a voz da Duda (jovem brasileira, simpática, natural).\n"
            f"ESTRUTURA FIXA: GANCHO -> CONTEÚDO -> CTA. O gancho serve só para reter; o assunto (pet) entra no conteúdo.\n"
            f"GANCHO: use este molde, preenchendo com o assunto do vídeo, até 9 palavras faladas, com um número ou limite real do artigo quando existir: \"{molde['molde']}\". Nunca escreva 'cão', 'cãozinho' ou 'pet': use 'cachorro' ou 'gato'. Nunca comece com 'Esse erro', 'Aquele momento' ou 'Para de'.\n"
            f"CONTEÚDO: mantenha EXATAMENTE os mesmos fatos e a mesma ordem das cenas ({len(r['cenas'])} cenas); só deixe a fala natural e curta. "
            "Não invente fatos, números, estudos nem alegue ser veterinária.\n"
            f"CTA (chamada para ação, obrigatória, sempre no fim): use ESTA, com as suas palavras mas o mesmo pedido: \"{cta}\"; depois a assinatura \"{d['assinatura']}\". Dita com sorriso, [smiling] ou [warmly].\n"
            f"TAGS de emoção (ElevenLabs): só entre {d['tags_elevenlabs_permitidas']}. Registro: {registro}. "
            "NÃO use [excited] em nenhum trecho (08/12/2026: o fim saía animado e alto demais); o fecho é calmo, caloroso e em tom baixo, só com [warmly] ou [smiling]; o gancho NÃO promete resultado, prazo nem cura de saúde; sem risadas; sem tom triste ou dramático. Use as tags com economia (1 por trecho).\n"
            + (f"A versão anterior foi recusada: {falha}. Corrija.\n" if falha else "")
            + f"\nROTEIRO:\n{json.dumps(base, ensure_ascii=False)}\n\n"
            'TEXTO DE DOR NA TELA (frame 0): "texto_dor", a dor do tutor em NO MÁXIMO 6 palavras, como pergunta direta sobre o pet do tema (ex.: "Seu gato destrói o sofá?"). Nunca comece com "Você sabia", "Sabia que", "Esse erro", "Aquele momento" nem "Para de".\n'
            'Responda SÓ com JSON: {"gancho_3s": "...", "texto_dor": "...", "cenas": ["narração da cena 1", ...], "chamada_final": "..."}')
        try:
            bruto = gerar_texto(prompt, sistema="Você escreve falas curtas, calorosas e honestas em pt-BR. Responde só JSON.",
                                temperatura=0.7, max_tokens=1500)
            novo = json.loads(re.search(r"\{.*\}", bruto, re.S).group(0))
            if len(novo["cenas"]) != len(r["cenas"]):
                raise ValueError("número de cenas diferente")
            cand = json.loads(json.dumps(r))
            cand["gancho_3s"] = novo["gancho_3s"].strip()
            cand["_texto_dor"] = re.sub(r"\s+", " ", str(novo.get("texto_dor") or "")).strip()
            cand["chamada_final"] = novo["chamada_final"].strip()
            for c, n in zip(cand["cenas"], novo["cenas"]):
                c["narracao"] = str(n).strip()
        except Exception as e:  # noqa: BLE001
            falha = f"{type(e).__name__}: {e}"
            continue
        erros = validar(cand, d, g)
        try:
            from scripts.portao_gancho import avaliar_tela0
            _ok0, _m0 = avaliar_tela0(cand.get("_texto_dor"))
            if not _ok0:
                erros = list(erros) + [_m0]
        except ImportError:
            pass
        if not erros:
            # o gancho precisa ser FALADO (cena 0) e aparecer na tela sem as tags de emoção
            gancho_tela = re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]", "", cand["gancho_3s"])).strip()
            primeira = str(cand["cenas"][0].get("visual_busca_banco_livre", "")).lower()
            animal = "kitten" if re.search(r"\b(cat|kitten|gato)", primeira) else "puppy"
            cand["cenas"].insert(0, {"narracao": cand["gancho_3s"],
                                     "visual_busca_banco_livre": f"cute {animal} looking at camera",  # distinta da cena 1
                                     "texto_na_tela": cand.pop("_texto_dor", None) or gancho_tela})
            cand["molde_gancho"] = molde["id"]
            cand["cta_indice"] = cta_idx
            cand["gancho_3s"] = gancho_tela
            shutil.copy(rot, rot.with_suffix(".original.json"))
            rot.write_text(json.dumps(cand, ensure_ascii=False, indent=2), encoding="utf-8")
            gravar_estado(molde["id"], cta_idx)
            print(f"PADRÃO APLICADO ({molde['id']}, registro {'sério' if saude else 'alegre'}): {cand['gancho_3s']}")
            return 0
        falha = "; ".join(erros)
    print(f"padrão NÃO aplicado (roteiro original mantido): {falha}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
