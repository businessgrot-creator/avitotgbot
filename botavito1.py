import os
from telegram.ext import Application, CommandHandler

TOKEN = "ВСТАВЬ_СЮДА_СВОЙ_ТОКЕН"

async def start(update, context):
    await update.message.reply_text("Привет! Я Avito Telegram Bot.")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

app.run_polling()
