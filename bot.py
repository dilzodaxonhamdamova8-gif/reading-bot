import asyncio
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes, ConversationHandler

BOT_TOKEN = "7302030428:AAGuvNh380ffxRfXwops11dhGXt0Ld-JoMk"
CHANNEL_USERNAME = "@Ibrat_reading"

ISM, KITOB = range(2)

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("✅ Kanalga qo'shildim", callback_data="joined")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Assalomu alaykum! 👋\n\n"
        "Davom etish uchun avval kanalimizga qo'shiling 👇\n"
        "👉 https://t.me/Ibrat_reading\n\n"
        "Qo'shilgandan so'ng pastdagi tugmani bosing ✅",
        reply_markup=reply_markup
    )

async def check_joined(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    try:
        member = await context.bot.get_chat_member(CHANNEL_USERNAME, user_id)
        if member.status in ["member", "administrator", "creator"]:
            await query.message.reply_text("✅ Ajoyib! Endi ism-familiyangizni yozing 👇\n\nMisol: Abdullayev Jasur")
            return ISM
        else:
            keyboard = [[InlineKeyboardButton("✅ Kanalga qo'shildim", callback_data="joined")]]
            await query.message.reply_text(
                "❌ Siz hali kanalga qo'shilmadingiz!\n\n"
                "👉 https://t.me/Ibrat_reading\n\n"
                "Qo'shilgandan so'ng tugmani bosing:",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )
            return ConversationHandler.END
    except Exception:
        keyboard = [[InlineKeyboardButton("✅ Kanalga qo'shildim", callback_data="joined")]]
        await query.message.reply_text(
            "❌ Tekshirib bo'lmadi. Iltimos kanalga qo'shiling:\n"
            "👉 https://t.me/Ibrat_reading",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        return ConversationHandler.END

async def ism_olish(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["ism"] = update.message.text
    await update.message.reply_text(
        f"✅ Rahmat, {update.message.text}!\n\n"
        f"Endi o'qimoqchi bo'lgan kitob nomini yozing 📚"
    )
    return KITOB

async def kitob_olish(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kitob = update.message.text
    ism = context.user_data.get("ism", "")
    await update.message.reply_text(
        f"🎉 Muvaffaqiyatli bajarildi!\n\n"
        f"👤 Ism: {ism}\n"
        f"📖 Kitob: {kitob}\n\n"
        f"Tez orada siz bilan bog'lanamiz! 😊"
    )
    return ConversationHandler.END

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(check_joined, pattern="joined")],
        states={
            ISM: [MessageHandler(filters.TEXT & ~filters.COMMAND, ism_olish)],
            KITOB: [MessageHandler(filters.TEXT & ~filters.COMMAND, kitob_olish)],
        },
        fallbacks=[CommandHandler("start", start)],
    )

    app.add_handler(CommandHandler("start", start))
    app.add_handler(conv_handler)

    print("Bot ishga tushdi! ✅")
    app.run_polling()

if __name__ == "__main__":
    main()
