import os
from pyrogram import Client, filters

# Estas son tus llaves que sacaste de my.telegram.org
API_ID = os.environ.get("API_ID")
API_HASH = os.environ.get("API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN")

app = Client("mi_bot_stream", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.video | filters.document)
async def generar_link(client, message):
    # Esto genera un link temporal de los servidores de Telegram
    file_id = message.video.file_id if message.video else message.document.file_id
    # Nota: Este link es el que usaremos en la App
    await message.reply_text(f"ID para tu App: {file_id}")

app.run()