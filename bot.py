import os, random, threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import Update
from telegram.ext import Application, ApplicationBuilder, CommandHandler, ContextTypes

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot alive")
    def log_message(self, *args):
        pass

port = int(os.environ.get("PORT", 10000))
threading.Thread(target=lambda: HTTPServer(("0.0.0.0", port), H).serve_forever(), daemon=True).start()

TOKEN = os.environ.get("BOT_TOKEN")

QUOTES = [
    "Discipline beats motivation. Wake up early, work hard.",
    "Millionaires are made in private.",
    "Your future self is watching. Don't let him down.",
    "Broke is a mindset. Fix the mindset, fix the money.",
    "One year from now you will wish you had started today."
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome! Type /quote for a daily quote.")

async def quote(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(QUOTES))

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("quote", quote))
print("Bot is online")
app.run_polling()
