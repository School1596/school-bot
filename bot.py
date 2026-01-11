from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters

TOKEN = "8569557222:AAGKw0PlHdbWjzL2blaJwH7WHrFzCfMI8T4"

async def schedule(update: Update, context):
    await update.message.reply_text(
        "📚 Расписание на понедельник:\n"
        "1. Математика\n"
        "2. Русский\n"
        "3. Английский\n"
        "4. История"
    )
async def homework(update: Update, context):
    await update.message.reply_text(
        "📝 Домашнее задание:\n"
        "Математика — №123, 124\n"
        "Русский — упражнение 45\n"
        "Английский — выучить слова"
    )

async def start(update: Update, context):
    keyboard = [
        ["📚 Расписание"],
        ["📝 Домашка"]
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "Привет! 👋 Я школьный бот 🤖\n"
        "Выбери, что тебе нужно:",
        reply_markup=reply_markup
    )

async def hello(update: Update, context):
    text = update.message.text

    if text == "📚 Расписание":
        await schedule(update, context)

    elif text == "📝 Домашка":
        await homework(update, context)

    elif "привет" in text.lower():
        await update.message.reply_text("Привет! 😄")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("schedule", schedule))
app.add_handler(CommandHandler("homework", homework))
app.add_handler(MessageHandler(filters.TEXT, hello))

print("Бот запущен...")
app.run_polling()
