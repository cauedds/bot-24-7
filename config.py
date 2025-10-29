# config.py

"""
Arquivo central para todas as configurações e constantes do projeto.
"""

# --- CONFIGURAÇÕES GLOBAIS DO BOT ---
JOGOS_POR_PAGINA = 5

# --- CONFIGURAÇÕES DOS ANALISTAS ---
ODD_MINIMA_DE_VALOR = 1.20  # Reduzido para capturar valor em favoritos

# --- DETECÇÃO DE VALOR CONTEXTUAL ---
# O bot pode aceitar odds menores quando identifica VALOR baseado em contexto:
# - Favorito forte com odd 1.50-1.80 = VALOR
# - Clássico/Derby com +4.5 cartões @1.80 = VALOR  
# - Jogo decisivo com +10.5 cantos @2.00 = VALOR

# --- QUALITY SCORES DOS TIMES ---
# Scores de qualidade técnica dos times (1-100)
# Usado para análise de diferença técnica e contexto de partidas
QUALITY_SCORES = {
    # Premier League - Inglaterra
    33: 95,   # Manchester City
    40: 92,   # Liverpool
    42: 90,   # Arsenal
    34: 88,   # Newcastle
    50: 87,   # Manchester United
    49: 86,   # Tottenham
    35: 85,   # Chelsea
    66: 83,   # Aston Villa
    48: 82,   # West Ham
    
    # La Liga - Espanha
    529: 94,  # Barcelona
    541: 93,  # Real Madrid
    530: 87,  # Atletico Madrid
    532: 82,  # Valencia
    536: 81,  # Sevilla
    548: 80,  # Real Sociedad
    724: 78,  # Villarreal
    531: 77,  # Athletic Bilbao
    
    # Serie A - Itália
    489: 91,  # Inter
    487: 90,  # AC Milan
    505: 89,  # Napoli
    496: 88,  # Juventus
    487: 86,  # AS Roma
    497: 84,  # Lazio
    
    # Bundesliga - Alemanha
    157: 93,  # Bayern Munich
    165: 89,  # Borussia Dortmund
    173: 86,  # RB Leipzig
    168: 83,  # Bayer Leverkusen
    
    # Ligue 1 - França
    85: 91,   # PSG
    81: 82,   # Marseille
    80: 80,   # Monaco
    83: 78,   # Lyon
    
    # Brasileirão
    127: 85,  # Flamengo
    131: 82,  # Palmeiras
    126: 80,  # São Paulo
    128: 78,  # Corinthians
    118: 77,  # Atlético-MG
    124: 76,  # Internacional
    130: 75,  # Grêmio
    120: 74,  # Fluminense
    
    # Times médios recebem score padrão: 70
}
