# telegram_bot.py

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from data_loader import load_sales_data
from agent import run_agent
from access_control import ALLOWED_USERS

# Load spreadsheet once
from access_control import is_authorized

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    # 🔐 ACCESS CONTROL CHECK
    if not is_authorized(user_id):
        await update.message.reply_text(
            "⛔ You are not authorized to use this bot."
        )
        return

    user_message = update.message.text
    df = load_sales_data()
    response = run_agent(user_message, df)

    await update.message.reply_text(response)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi! I am your AI Sales Agent.\n"
        "Ask me about sales comparisons or trends."
    )

def main():
    app = ApplicationBuilder().token("7718660588:AAEEhAPBnGVOmDsXPoxYBQY-cL5hLLHw8pU").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_polling()

if __name__ == "__main__":
    main()
