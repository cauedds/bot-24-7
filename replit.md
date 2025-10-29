# Bot de Análise de Apostas Esportivas - Telegram

## Status do Projeto
✅ **PROJETO MIGRADO COM SUCESSO E OPERACIONAL**

O bot está rodando e pronto para uso! Todas as dependências foram instaladas e as chaves de API configuradas.

## Visão Geral
Bot sofisticado e modular para análise estatística de partidas de futebol no Telegram. O bot se conecta a uma API de dados esportivos para buscar dados em tempo real e históricos.

## Arquitetura do Projeto
- `main.py` - Ponto de entrada principal
- `bot.py` - Gerenciamento de interações com Telegram
- `api_client.py` - Comunicação com API externa de dados esportivos
- `config.py` - Configurações do projeto
- `cache_manager.py` - Gerenciamento de cache
- `db_manager.py` - Gerenciamento de banco de dados
- `analysts/` - Módulos especializados de análise:
  - `shots_analyzer.py` - Análise de chutes
  - `cards_analyzer.py` - Análise de cartões
  - `goals_analyzer.py` - Análise Over/Under
  - `btts_analyzer.py` - Both Teams to Score
  - `corners_analyzer.py` - Análise de escanteios
  - `match_result_analyzer.py` - Mercado 1X2
  - E outros módulos especializados

## Dependências Instaladas
- `python-telegram-bot` >= 20.0
- `requests` >= 2.31.0
- `python-dotenv` >= 1.0.0
- `psycopg2-binary` >= 2.9.9

## Variáveis de Ambiente Configuradas
- `TELEGRAM_BOT_TOKEN` - Token do bot do Telegram
- `API_FOOTBALL_KEY` - Chave da API Football (API-Sports)

## Como Usar
O bot está rodando automaticamente. Para interagir com ele:
1. Abra o Telegram e procure seu bot
2. Inicie uma conversa e use os comandos disponíveis
3. Os logs podem ser visualizados na aba "Console" do Replit

## Correções Recentes (28/10/2025)

### 🐛 Bug Crítico Corrigido: Sistema de Fallback de Estatísticas
**Problema identificado:**
- Jogos com valores 0 (cantos, finalizações, cartões) eram **completamente ignorados** pelo fallback
- Condicionais `if cantos_feitos:` e `if finalizacoes_total:` descartavam jogos válidos
- Resultado: contadores ficavam em `0 jogos casa / 0 jogos fora`, gerando médias incorretas de 0.0

**Correção implementada (api_client.py, linhas 554-631):**
1. ✅ Contador de jogos movido para ANTES da extração de estatísticas (sempre conta o jogo)
2. ✅ Removidos condicionais que ignoravam jogos com valores 0
3. ✅ Valores 0 agora são aceitos e somados normalmente (usando `or 0` para garantir)
4. ✅ Adicionado logging detalhado para debugar busca de estatísticas

**Impacto:**
- Jogos com 0 cantos/finalizações agora contribuem para as médias corretamente
- Fallback funciona mesmo quando API-Football retorna dados parciais
- Logging detalhado permite identificar quando `buscar_estatisticas_jogo` falha

**Revisão:** ✅ Aprovado pelo Architect - Sem regressões detectadas

### 🎯 Analyzer de Handicaps Aprimorado
**Sistema de Scoring Contextual (0-10 pontos):**
- 40% peso: Força ofensiva/defensiva (diferença de gols)
- 30% peso: Posição na tabela
- 20% peso: Ataque vs Defesa (contexto cruzado)
- 10% peso: Domínio de escanteios

**Ofertas Contextuais:**
- Score ≥ 6.0: Handicaps altos (-2.5, -2.0, -1.5)
- Score ≥ 3.5: Handicaps médios (-1.5, -1.0)
- Score ≥ 2.0: Handicaps baixos (-0.5)
- Score equilibrado (-2.0 a +2.0): Handicaps neutros (0.0, +0.5)
- Score negativo: Handicaps para visitante (+1.0, +1.5, +2.0, +2.5)

**Logging Transparente:**
- Mostra cálculo completo de superioridade
- Explica por que ofereceu (ou não) cada handicap
- Facilita debugging e validação

## Histórico de Mudanças
- 2025-10-28: 🐛 Bug crítico corrigido: Sistema de fallback agora conta jogos com valores 0
- 2025-10-28: 🎯 Analyzer de handicaps aprimorado com scoring contextual inteligente
- 2025-10-28: ✅ Migração concluída com sucesso! Bot operacional
- 2025-10-27: Projeto inicializado para migração manual
