"""
Arquivo de exemplo para referência
Você pode usar este código como base ou criar seu próprio do zero em main.py
"""

import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Função para o comando /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        'Olá! Eu sou seu bot. Use /help para ver os comandos disponíveis.'
    )

# Função para o comando /help
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        'Comandos disponíveis:\n'
        '/start - Iniciar o bot\n'
        '/help - Mostrar esta mensagem'
    )

# Função para processar mensagens de texto
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    response = f'Você disse: {text}'
    await update.message.reply_text(response)

# Função principal
def main():
    # Obter o token do bot das variáveis de ambiente
    token = os.getenv('TELEGRAM_BOT_TOKEN')

    if not token:
        print('ERRO: Token do bot não encontrado!')
        print('Adicione o TELEGRAM_BOT_TOKEN nas variáveis de ambiente (Secrets)')
        return

    # Criar a aplicação
    application = Application.builder().token(token).build()

    # Adicionar handlers (manipuladores de comandos)
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Iniciar o bot
    print('Bot iniciado! Pressione Ctrl+C para parar.')
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
