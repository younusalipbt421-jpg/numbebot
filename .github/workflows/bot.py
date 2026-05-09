from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = "8617390261:AAGKQRZj6Ga-dn5lZ4zhz6Y2OG7L83JD62M"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ গিটহাব অ্যাকশনস থেকে বট চালু হয়েছে!")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("🤖 বট চালু আছে...")
    app.run_polling()

if __name__ == "__main__":
    main()
