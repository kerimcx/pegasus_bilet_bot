import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")

WELCOME_MESSAGE = (
    "Merhaba 👋 Pegasus İndirimli Uçak Bileti Botuna hoş geldiniz.\n"
    "📅 Lütfen gidiş-dönüş tarihlerinizi ve rotanızı yazın.\n"
    "💰 %15–20 indirimli fiyatınızı hemen öğrenebilirsiniz.\n"
    "📩 Sipariş için: @kerimbaba"
)

DISCOUNT_MESSAGE = (
    "✈️ %15–20 İndirimli Pegasus Bilet Kesimi yapılır.\n"
    "2.000 TL ve üzeri biletlerde geçerlidir.\n"
    "Uygun fiyatlı ve güvenli işlem garantisi."
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME_MESSAGE)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").lower()
    if any(k in text for k in ["bilet", "indirim", "pegasus", "fiyat"]):
        await update.message.reply_text(DISCOUNT_MESSAGE)
    else:
        await update.message.reply_text(WELCOME_MESSAGE)

def main():
    if not BOT_TOKEN:
        raise SystemExit("BOT_TOKEN environment variable is missing.")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling(close_loop=False)

if __name__ == "__main__":
    main()
