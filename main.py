
from telegram import Update, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

TOKEN = "9277727057:AAGTt878Et8cu86gVXRt8ptZ9YT_aRSdtdI"

async def start(update: Update, context):
    keyboard = [[
        InlineKeyboardButton("OPEN BOT", callback_data="open")
    ]]

    await update.message.reply_text(
        "Welcome to Brainrot Bot!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def open_bot(update: Update, context):
    query = update.callback_query
    await query.answer()
    await query.message.reply_text("Brainrot Bot is opening!")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(open_bot))

app.run_polling()
