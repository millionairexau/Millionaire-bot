import os, random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")
QUOTES = [
    "Discipline beats motivation. Wake up and grind.",
    "Millionaires are made in private. No excuses.",
    "Your future self is watching. Don't embarrass him.",
    "Broke is a mindset. Fix the mindset, fix the money.",
    "One year from now you will wish you started today.",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to Millionaire-bot. Type /quote")

async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(QUOTES))

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("quote", quote))
print("Bot is online")
app.run_polling()
