# -*- coding: utf-8 -*-
# Medieval Dominion - equipamentos e artes de fabricacao em 5 etapas.
# Estas etapas mostram FABRICACAO, nao niveis de qualidade.
# Mantem os IDs antigos para preservar saves e equipamentos existentes.

init 1 python:

    MD_FORJA_NOMES_ETAPAS_MD = (
        "Metal_Bruto", "Forjamento", "Modelagem",
        "Acabamento", "Finalizacao",
    )

    def md_forja_arquivos_etapas_md(pasta, prefixo, sem_sufixo=False):
        base = "images/minigame_forja/{}/{}_Etapa_".format(pasta, prefixo)
        if sem_sufixo:
            return tuple(base + "{:02d}.png".format(i) for i in range(1, 6))
        return tuple(
            base + "{:02d}_{}.png".format(i, nome)
            for i, nome in enumerate(MD_FORJA_NOMES_ETAPAS_MD, 1)
        )

    # Artes verificadas no repositorio; cada conjunto possui 5 PNGs.
    FORJA_ARTES_ETAPAS_MD = {
        "espada_cobre": md_forja_arquivos_etapas_md(
            "Espada_Cobre_Ferro", "Espada_Cobre_Ferro"),
        "espada_ferro": md_forja_arquivos_etapas_md(
            "Espada_Curta_Ferro_Aco", "Espada_Curta_Ferro_Aco", True),
        "espada_longa_cobre_ferro": md_forja_arquivos_etapas_md(
            "Espada_Longa_Duas_Maos_Cobre_Ferro", "Espada_Longa_Cobre_Ferro"),
        "espada_longa_ferro_aco": md_forja_arquivos_etapas_md(
            "Espada_Longa_Ferro_Aco", "Espada_Longa_Ferro_Aco", True),
        "machado_cobre_ferro": md_forja_arquivos_etapas_md(
            "Machado_Cobre_Detalhes_Ferro", "Machado_Cobre_Detalhes_Ferro"),
        "peitoral_cobre_ferro": md_forja_arquivos_etapas_md(
            "Armadura_Peito_Cobre_Ferro", "Armadura_Peito_Cobre_Ferro"),
        "peitoral_ferro": md_forja_arquivos_etapas_md(
            "Armadura_Ferro_Aco_Escuro", "Armadura_Ferro_Aco_Escuro"),
        "botas_cobre_ferro": md_forja_arquivos_etapas_md(
            "Bota_Cobre_Ferro", "Bota_Cobre_Ferro"),
        "capacete_cobre_ferro": md_forja_arquivos_etapas_md(
            "Capacete_Cobre_Ferro", "Capacete_Cobre_Ferro"),
    }

    def md_forja_imagens_etapas_md(projeto_id):
        """Retorna sequencia pronta, ou vazio se algum arquivo estiver ausente."""
        imagens = FORJA_ARTES_ETAPAS_MD.get(projeto_id, ())
        if len(imagens) == 5 and all(renpy.loadable(p) for p in imagens):
            return imagens
        return ()

    # Reaproveita equipamentos base ja presentes em saves antigos.
    CATALOGO_EQUIPAMENTOS["espada_cobre"]["imagem"] = FORJA_ARTES_ETAPAS_MD["espada_cobre"][4]
    CATALOGO_EQUIPAMENTOS["espada_ferro"]["imagem"] = FORJA_ARTES_ETAPAS_MD["espada_ferro"][4]
    CATALOGO_EQUIPAMENTOS["peitoral_ferro"]["imagem"] = FORJA_ARTES_ETAPAS_MD["peitoral_ferro"][4]
    CATALOGO_EQUIPAMENTOS["peitoral_ferro"]["nome"] = "Armadura de Ferro com Aço Escuro"

    # Nova receita usa 1 cobre e 1 ferro: agora o acabamento em ferro
    # tambem precisa ser fornecido pelo armazem.
    RECEITAS_FORJA_MD["espada_cobre"] = ("cobre", "ferro")

    # Novos equipamentos equipaveis, com imagens de resultado e receitas.
    novos = {
        "espada_longa_cobre_ferro": {
            "nome": "Espada Longa de Cobre com Ferro",
            "tipo": "arma", "maos": 2, "dano": 8, "materiais": ("cobre", "ferro"),
        },
        "espada_longa_ferro_aco": {
            "nome": "Espada Longa de Ferro com Aço",
            "tipo": "arma", "maos": 2, "dano": 14, "materiais": ("ferro", "ferro"),
        },
        "machado_cobre_ferro": {
            "nome": "Machado de Cobre com Ferro",
            "tipo": "arma", "dano": 7, "materiais": ("cobre", "ferro"),
        },
        "peitoral_cobre_ferro": {
            "nome": "Armadura de Peito de Cobre com Ferro",
            "tipo": "peitoral", "defesa": 7, "materiais": ("cobre", "ferro"),
        },
        "botas_cobre_ferro": {
            "nome": "Botas de Cobre com Ferro",
            "tipo": "botas", "defesa": 3, "materiais": ("cobre", "ferro"),
        },
        "capacete_cobre_ferro": {
            "nome": "Capacete de Cobre com Ferro",
            "tipo": "elmo", "defesa": 3, "materiais": ("cobre", "ferro"),
        },
    }
    for item_id, dados in novos.items():
        catalogo = dict(dados)
        materiais = catalogo.pop("materiais")
        catalogo["imagem"] = FORJA_ARTES_ETAPAS_MD[item_id][4]
        CATALOGO_EQUIPAMENTOS[item_id] = catalogo
        RECEITAS_FORJA_MD[item_id] = materiais

    # Variantes de qualidade da espada curta de ferro recebem o novo PNG.
    for qualidade in ("comum", "incomum", "raro", "epico", "lendario"):
        variante = CATALOGO_EQUIPAMENTOS.get("espada_ferro_" + qualidade)
        if variante is not None:
            variante["imagem"] = FORJA_ARTES_ETAPAS_MD["espada_ferro"][4]
