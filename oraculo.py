import flet as ft
import random

# 1. NOSSAS TABELAS
tabelas = {
    "eventos": [
        "Retorno Inesperado: Algo ou alguém do passado volta à cena com impacto imediato.",
        "Chegada Repentina: Um novo personagem, grupo ou criatura aparece no local"
        "Mudança de Lado: Um NPC ou facção muda drasticamente sua posição ou motivação.",
        "Tudo a Favor: As coisas fluem de forma surpreendentemente positiva para os protagonistas.",
        "Ameaça Emergente: Um novo perigo ou obstáculo surge de forma direta ou sutil.",
        "Revelação Chocante: Um segredo, traição ou verdade escondida vem à tona.",
        "Obsessão Acelerada: Um NPC ou entidade age de forma intensa e obsessiva.",
        "Objeto Crucial: Um item ou recurso ganha importância inesperada para a trama.",
        "Conexão Oculta: Descobre-se uma ligação significativa entre personagens, eventos ou locais.",
        "Avanço Rápido: A história salta no tempo ou evolui para a próxima grande cena.",
        "Redirecionamento: A trama principal muda de foco ou ganha nova direção.",
        "Conflito Forçado: Um confronto direto (verbal, físico ou emocional) se torna inevitável.",
        "Fragmento de Visão: Uma informação, pista ou visão guia os personagens a algo novo.",
        "Nova Missão: Um novo objetivo ou tarefa surge naturalmente da situação.",
        "Local Relevante: Um novo local se revela importante ou é introduzido na narrativa.",
        "Cena Paralela: A história se divide ou intercala com outro ponto de vista.",
        "Encerramento Parcial: Parte da trama se conclui ou chega a uma resolução temporária.",
        "Ação Determinante: Algo acontece que muda o rumo da narrativa a partir de agora."
    ],
    "assuntos": ["Um local esquecido", "Objeto incomum", "Um estranho visitante", "Uma figura desconhecida", "Um sinal distante", "Um som inexplicável", 
                 "Um símbolo desconhecido", "Objeto importante perdido", "Um animal incomum", "Estrutura escondida", "Um registro bloqueado", "Um grupo misterioso", 
                 "Uma identidade escondida", "Uma voz distante", "Mapa incompleto", "Um lugar isolado", "Um rastro recente", "Um reflexo estranho"],
    "acontecimentos": ["Apareceu do nada", "Desapareceu sem vestígios", "É evitado por todos", "Atrai sonhos estranhos", "Fala de forma incompreensível", "Está sempre em movimento", 
                       "Surge apenas à noite", "Reage à presença humana", "Nunca está no mesmo lugar", "Brilhou em um momento incomum", "Causa desconforto aos animais", 
                       "Foi escondido há muito tempo", "Revela imagens ao toque", "Ecoa vozes distantes", "Atrai pessoas incomuns", "Emite calor sem razão", "Imita sons conhecidos", "Está ligado a algo maior"],
    "palavras": ["Dúvida", "Distração", "Semente", "Água", "Poluição", "Frio", "Quente", "Morno","Pedra", "Terra", "Fogo", "Areia", "Violência", "Viagem", "Calmaria", "Tempo", "Perda", "Ganho", "Recebido", 
                 "Oferta", "Asqueroso", "Sorrateiro", "Confuso", "Mecanismo", "Sombras", "Incalculável", "Destruído", "Amaldiçoado", "Magia", "Mistério", "Ar", "Vento", "Pequeno", "Gigante", "Novo", "Velho", 
                 "Fuga", "Moeda", "Mordida", "Brilho", "Metal", "Caminho", "Corda", "Dor", "Medo", "Pão", "Pechincha", "Sapato", "Jarra", "Pano", "Casco", "Cajado", "Símbolo", "Encontro", "Subterfúgio", 
                 "Identificado", "Elástico", "Dualidade", "Radiante", "Tagarela", "Mentira", "Verdade", "Torrente", "Estrela", "Ponta", "Corte", "Peso", "Inversão", "Inteiro", "Quebrado", "Feroz", "Atração", 
                 "Vingar", "Indicação", "Exaltação", "Redução", "Maltratado", "Cuidado", "Excesso", "Escassez", "Escuro", "Claro", "Mal", "Bom", "Liso", "Áspero", "Vigilante", "Nebuloso", "Turvo", "Fácil", 
                 "Difícil", "Equilíbrio", "Barro", "Montanha", "Neve", "Lava", "Onda", "Certeza", "Vida", "Morte", "Horizonte", "Ecos", "Raiz", "Despertar", "Nômade", "Véu", "Sussurro", "Labirinto"],
    "clima": ["Céu carregado e opressivo", "Neblina rasteira cobre tudo", "Calor sufocante e seco", "Vento gelado assobiando","Garoa persistente e fria", "Ar parado e pesado", "Chuva fina e constante",
              "Noite mais escura que o comum", "Cheiro estranho no ar", "Céu estrelado e silencioso", "Tempestade distante ecoando", "Céu limpo com brilho incomum", "Vento quente e irregular",
              "Nuvens se movem de forma estranha", "Barulhos distantes e sem fonte", "Neve silenciosa e densa", "Umidade grudando na pele", "Clarão súbito no horizonte", "Pó fino no ar",
              "Animais silenciosos e ausentes", "Calor abafado vindo da terra", "Raios cortam o céu em silêncio", "O céu parece errado", "Bruma incomum surge do chão", "Vento gira em círculos breves",
              "Sons distantes levados pelo vento", "Chão úmido sem ter chovido", "Frio cortante repentino", "Céu sem nuvens, mas escuro", "O ar vibra levemente", "Odores doces e desconhecidos",
              "Gotas caem sem nuvens visíveis", "Cor incomum no céu", "Poeira cobrindo tudo ao redor", "Flashes de luz sem som", "Sombra parece se mover sozinha"],
    "npc_traco": ["Misterioso", "Arrogante", "Medroso", "Sarcástico", "Sábio", "Violento", "Manipulador", "Eufórico", "Doente", "Sombrio", "Fanático", "Culpado", "Ambicioso", "Paranoico","Carismático",
                  "Corrupto", "Vingativo", "Confuso"],
    "npc_papel": ["Comerciante", "Combatente", "Especialista", "Ladrão", "Nobre", "Curandeiro", "Caçador", "Artista", "Seguidor", "Capitão", "Comunicador", "Explorador", "Líder", "Inventor", 
                  "Trabalhador", "Ermitão", "Mensageiro", "Guardião"],
    "npc_intencao": ["Proteger", "Observar", "Descobrir", "Roubar", "Explorar", "Esconder", "Manipular", "Buscar", "Ajudar", "Controlar", "Salvar", "Negociar", "Fugir", "Guiar", "Destruir", "Criar", "Vingar", "Unir"],
    "npc_desejo": ["Segredo", "Objeto raro", "Glória", "Riqueza", "Poder", "Sabedoria", "Conhecimento", "Liberdade", "Família", "Convicção", "Lugar", "Destino", "Energia / Força", "Amor", "Justiça", "Tradição", "Força maior", "Sobrevivência"],
    "npc_reacao": ["Hostil", "Desconfiado", "Neutro", "Amigável", "Curioso", "Medroso", "Observador", "Submisso", "Ofendido", "Cordial", "Cauteloso", "Sedutor", "Frio", "Impaciente", "Protetor", "Agressivo", "Solícito", "Seco"],
    "npc_humor": ["Zangado", "Inquieto", "Tranquilo", "Calmo", "Arisco", "Desconfiado", "Animado", "Falante", "Agressivo", "Impulsivo", "Triste", "Cabisbaixo", "Irônico", "Sarcástico", "Entediado", "Indiferente", "Ansioso", "Agitado", 
                  "Misterioso", "Evasivo", "Malicioso", "zombeteiro", "Apressado", "Nervoso", "Confiante", "Dominante", "Melancólico", "Calado", "Curioso", "Atento", "Sonhador", "Distraído", "Brincalhão", "Leve", "Inquieto", "Paranoico"]
}

def main(page: ft.Page):
    page.title = "VrzzN - Oráculo RPG Solo"
    page.theme_mode = "dark" 
    page.scroll = "auto" 
    page.padding = 20

    # 3. A CAIXA DE TEXTO (Visor do Oráculo)
    visor = ft.Text(
        value="Role os dados para começar sua jornada...",
        size=20, # Diminuímos um pouco o tamanho da fonte
        weight="bold",
        color="amber400",
        text_align="center",
        width=float("inf") # Faz o texto ocupar a largura toda para o center funcionar bem
    )
    
    # ==========================================
    # NOVO: SISTEMA DE TEMA (DARK / LIGHT MODE)
    # ==========================================
    # Criamos o texto do botão separado para podermos alterá-lo facilmente
    texto_do_botao = ft.Text("Modo Claro", color="white")

    def alternar_tema(e):
        if page.theme_mode == "dark":
            # Muda para o Modo Claro 
            page.theme_mode = "light"
            page.bgcolor = "white" 
            visor.color = "black"  
            visor_container.bgcolor = "grey200" 
            texto_do_botao.value = "Modo Escuro" # Altera o valor do texto
            btn_tema.bgcolor = "black"
            # Deixa os grupos em tons de cinza claros
            grupo_ganchos.bgcolor = "grey300"
            grupo_npc.bgcolor = "grey400"
        else:
            # Volta para o Modo Escuro Original
            page.theme_mode = "dark"
            page.bgcolor = None 
            visor.color = "amber400" 
            visor_container.bgcolor = "black" 
            texto_do_botao.value = "Modo Claro" # Altera o valor do texto
            btn_tema.bgcolor = "blueGrey900"
            # Retorna os grupos para as cores originais
            grupo_ganchos.bgcolor = "blueGrey900"
            grupo_npc.bgcolor = "brown900"
        
        # Atualiza a página inteira para aplicar todas as mudanças de uma vez
        page.update()

    # Cria o botão usando 'content' em vez de 'text' (À prova de atualizações!)
    btn_tema = ft.ElevatedButton(
        content=texto_do_botao, 
        on_click=alternar_tema,
        bgcolor="blueGrey900",
    )

    # Adiciona uma barra superior no aplicativo para guardar o botão
    page.appbar = ft.AppBar(
        title=ft.Text(""),
        actions=[
            ft.Container(content=btn_tema, padding=10)
        ],
        bgcolor="transparent"
    )
    # ==========================================
         
    # O CONTAINER DO VISOR (Mais enxuto e sem atributos que causam conflito)
    visor_container = ft.Container(
        content=visor,
        bgcolor="black", 
        border_radius=10,
        padding=25
    )

    # 4. FUNÇÕES DE ROLAGEM
    def rolar_sim_nao(e):
        dado_principal = random.randint(1, 6)
        dado_extra = random.randint(1, 6)
        
        resultado = "NÃO" if dado_principal <= 3 else "SIM"
        texto_final = f"{resultado}\n(Dados: {dado_principal} e {dado_extra})"
        
        if dado_principal == dado_extra:
            evento_sorteado = random.choice(tabelas["eventos"])
            texto_final += f"\n\nDUPLO {dado_principal}! EVENTO OCORRE:\n{evento_sorteado}"
            
        visor.value = texto_final
        visor.update() # MUDANÇA: Atualiza APENAS o visor!

    def rolar_tabela(nome_tabela, titulo):
        resultado = random.choice(tabelas[nome_tabela])
        visor.value = f"{titulo}:\n{resultado}"
        visor.update() # MUDANÇA: Atualiza APENAS o visor!

    def rolar_humor(e):
        palavras = random.sample(tabelas["npc_humor"], 2) 
        visor.value = f"Humor do NPC:\n{palavras[0]} e {palavras[1]}"
        visor.update() # MUDANÇA: Atualiza APENAS o visor!

    # 5. CONSTRUINDO OS BOTÕES E GRUPOS
    botoes_principais = ft.Row(
        controls=[
            ft.ElevatedButton("SIM e NÃO", on_click=rolar_sim_nao, color="white", bgcolor="red900"),
            ft.ElevatedButton("Evento", on_click=lambda e: rolar_tabela("eventos", "Evento")),
            ft.ElevatedButton("Clima", on_click=lambda e: rolar_tabela("clima", "Gerador de Clima")),
            ft.ElevatedButton("Palavras Aleatórias", on_click=lambda e: rolar_tabela("palavras", "Palavras Aleatórias")),
        ],
        wrap=True,
        alignment="center"
    )

    def criar_grupo(titulo, botoes, cor_fundo):
        return ft.Container(
            content=ft.Column([
                ft.Text(titulo, size=20, weight="bold"),
                ft.Row(botoes, wrap=True)
            ]),
            bgcolor=cor_fundo,
            padding=15,
            border_radius=10,
            margin=10 
        )

    # Grupo: Ganchos de História
    grupo_ganchos = criar_grupo(
        titulo="Ganchos de História",
        cor_fundo="blueGrey900",
        botoes=[
            ft.ElevatedButton("Assuntos", on_click=lambda e: rolar_tabela("assuntos", "Assunto")),
            ft.ElevatedButton("Acontecimentos", on_click=lambda e: rolar_tabela("acontecimentos", "Acontecimento")),
        ]
    )

    # Grupo: Gerador de NPC
    grupo_npc = criar_grupo(
        titulo="Gerador de NPC",
        cor_fundo="brown900",
        botoes=[
            ft.ElevatedButton("Traço", on_click=lambda e: rolar_tabela("npc_traco", "Traço do NPC")),
            ft.ElevatedButton("Papel", on_click=lambda e: rolar_tabela("npc_papel", "Papel do NPC")),
            ft.ElevatedButton("Intenção (Verbo)", on_click=lambda e: rolar_tabela("npc_intencao", "Intenção do NPC")),
            ft.ElevatedButton("Desejo/Objetivo", on_click=lambda e: rolar_tabela("npc_desejo", "Desejo do NPC")),
            ft.ElevatedButton("Reação Inicial", on_click=lambda e: rolar_tabela("npc_reacao", "Reação Inicial do NPC")),
            ft.ElevatedButton("Humor", on_click=rolar_humor),
        ]
    )

    rodape = ft.Row(
        controls=[
            ft.Text(
                "Para maiores informações\nacesse: www.youtube.com/@Wyrdlands\nCriado por André Torres", 
                size=14, 
                color="grey500"
            )
        ],
        alignment="center"
    )
    # 6. ADICIONANDO TUDO NA TELA
    page.add(
        visor_container,
        ft.Divider(height=20, color="transparent"),
        botoes_principais,
        grupo_ganchos,
        grupo_npc,
        ft.Divider(height=10, color="transparent"),
        rodape
    )

ft.app(target=main)