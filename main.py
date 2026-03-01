import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler, ConversationHandler

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)

TOKEN = "8718907809:AAG6iwN0z0hlaGy7cP_2M8JGYaQELt2MWP0"
ADMIN_ID = 7869085121

# Хранилище коинов (в реальном проекте лучше использовать базу данных)
user_coins = {}

# Состояния рулетки
BET_AMOUNT = 25

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if user.id not in user_coins:
        user_coins[user.id] = 100  # стартовые коины
    await update.message.reply_text(
        f"Привет, {user.first_name}! У тебя {user_coins[user.id]} коинов.\n"
        f"Используй /roulette чтобы сыграть в рулетку (ставка {BET_AMOUNT} коинов)."
    )

async def roulette(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if user_coins.get(user.id, 0) < BET_AMOUNT:
        await update.message.reply_text("Недостаточно коинов для ставки!")
        return
    import random
    user_coins[user.id] -= BET_AMOUNT
    result = random.choice(["Выигрыш!", "Проигрыш!"])
    if result == "Выигрыш!":
        user_coins[user.id] += BET_AMOUNT * 2
    await update.message.reply_text(f"{result} У тебя теперь {user_coins[user.id]} коинов.")

async def add_coins(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if user.id != ADMIN_ID:
        await update.message.reply_text("Ты не админ!")
        return
    args = context.args
    if len(args) != 2:
        await update.message.reply_text("Используй: /addcoins <user_id> <amount>")
        return
    uid = int(args[0])
    amount = int(args[1])
    if uid not in user_coins:
        user_coins[uid] = 0
    user_coins[uid] += amount
    await update.message.reply_text(f"Выдано {amount} коинов пользователю {uid}. Сейчас у него {user_coins[uid]} коинов.")

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("roulette", roulette))
    app.add_handler(CommandHandler("addcoins", add_coins))
    app.run_polling()
