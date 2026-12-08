
# ==========================================
# MEDIEVAL DOMINION - EVENTOS DE RELACIONAMENTO
# ==========================================

# Mulheres do Subsolo descobertas em conversas: preservado nos saves.
default md_relacionamentos_subsolo_conhecidas_md = {}


init python:

    # DIALOGOS CONFORME O RELACIONAMENTO

    DIALOGOS_SILAS_MD = (

        "A mansão precisa de muitos reparos, senhor.",

        "É bom conversar com o senhor novamente.",

        "Sua companhia torna meus dias mais agradáveis.",

        "Estava esperando encontrar o senhor hoje.",

        "Temos construído muitas lembranças juntos.",

        "Estou feliz por fazer parte da sua vida.",

    )


    def dialogo_relacionamento_silas_md():

        indice = max(0, min(5, silas_coracoes))

        return __(DIALOGOS_SILAS_MD[indice])


# Registro do Subsolo e perfis adicionais do menu de relacionamento.
init python:

    def md_relacionamentos_registrar_subsolo_md(personagem_id):
        """Registra o primeiro contato com a personagem em seu quarto."""
        pessoa = subsolo_buscar_personagem_md(personagem_id)
        if (pessoa is None or not subsolo_personagem_adquirido_md(pessoa)
                or pessoa.get("genero_md", "feminino") != "feminino"):
            return False
        ident = str(pessoa["id"])
        conhecidos = renpy.store.md_relacionamentos_subsolo_conhecidas_md
        if ident not in conhecidos:
            renpy.retain_after_load()
            conhecidos[ident] = {"afinidade": 0, "confianca": 0, "coracoes": 0}
        return True

    def md_relacionamentos_romance_visivel_md(npc):
        return (
            npc in MD_EVENTOS_NPCS_MD
            and npc not in MD_MONSTRAS_MD
            and md_eventos_conhecida_md(npc)
        )

    def md_relacionamentos_extras_md():
        """Lista os romances conhecidos que usam o perfil adicional."""
        resultado = []
        if negocio_ativo_md("escravos") and md_relacionamentos_romance_visivel_md("vespera"):
            resultado.append("resident:vespera")
        for npc_id in MD_HIGHBRIDGE_NPCS:
            if md_relacionamentos_romance_visivel_md(npc_id):
                resultado.append("highbridge:" + npc_id)
        return resultado

    def md_relacionamentos_perfil_extra_md(chave):
        """Obtém nome, retrato e progresso do romance para o menu."""
        s = renpy.store
        tipo, _, ident = chave.partition(":")
        if not md_relacionamentos_romance_visivel_md(ident):
            return None

        if tipo == "resident" and ident == "vespera" and negocio_ativo_md("escravos"):
            return {"nome": "Vespera", "imagem": "images/npcs/vespera.png", "afinidade": s.vespera_afinidade, "confianca": s.vespera_confianca, "coracoes": s.vespera_coracoes, "descricao": reputacao_texto_md("Carcereira e moradora da mansão.", "Warden and manor resident.")}

        if tipo == "highbridge" and ident in MD_HIGHBRIDGE_NPCS:
            return {
                "nome": MD_HIGHBRIDGE_NPCS[ident]["nome"],
                "imagem": md_highbridge_retrato(ident),
                "afinidade": s.md_highbridge_afinidade.get(ident, 0),
                "confianca": s.md_highbridge_confianca.get(ident, 0),
                "coracoes": s.md_highbridge_coracoes.get(ident, 0),
                "descricao": "Habitante de Highbridge. Perfil de relacionamento em desenvolvimento.",
            }

        return None
