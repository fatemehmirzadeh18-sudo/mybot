from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ContextTypes

TOKEN = "8979407442:AAFk-H88WS34BJb-lSpB2C0mrnWI3II2ivU"
ADMIN_ID =6955180765

services = {
    "ربات تلگرام ساده": "500,000 تومان",
    "ربات تلگرام پیشرفته": "1,500,000 تومان",
    "طراحی سایت ساده": "2,000,000 تومان",
    "اتومیشن اکسل": "800,000 تومان",
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton(s, callback_data="service_" + s)] for s in services]
    await update.message.reply_text(
        "سلام! خوش اومدی 👋\nچه خدمتی می‌خوای؟",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def service(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    selected = query.data.replace("service_", "")
    price = services[selected]
    await query.answer()
    keyboard = [[InlineKeyboardButton("ثبت سفارش ✅", callback_data="order_" + selected)]]
    await query.message.reply_text(
        f"خدمت: {selected}\nقیمت: {price}\n\nمی‌خوای ثبت سفارش کنی؟",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def order(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    selected = query.data.replace("order_", "")
    user = query.from_user
    await query.answer()
    await query.message.reply_text("سفارشت ثبت شد! ✅\nبه زودی باهات تماس می‌گیریم.")
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"📦 سفارش جدید!\nخدمت: {selected}\nاز: {user.first_name}\nآیدی: {user.id}"
    )

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(service, pattern="^service_"))
app.add_handler(CallbackQueryHandler(order, pattern="^order_"))
app.run_polling()