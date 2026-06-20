from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

WELCOME_TEXT = """
🌹 سلام {name}، خوش آمدی! 🌹

به گروه گی دهدشت و چرام خوش آمدی. 🌺

امیدواریم در کنار همه اعضا لحظات خوب و مفیدی داشته باشی. لطفاً قوانین گروه را رعایت کن و با احترام با دیگران گفتگو کن.

📢 اگر از گروه خوشت آمد، آن را به دوستان و آشنایانت معرفی کن تا جمع صمیمی‌تری داشته باشیم.

از حضورت خوشحالیم ❤️
"""

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    for user in update.message.new_chat_members:
        name = user.first_name
        text = WELCOME_TEXT.format(name=name)
        await update.message.reply_text(text)

app = ApplicationBuilder().token("8386279704:AAEyaFmlnb8covCKex0R6CFSpOIWv51FdNo").build()

app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome))

print("Bot is running...")

app.run_polling()