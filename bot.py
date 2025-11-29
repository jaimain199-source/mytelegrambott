from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# /start 指令
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("机器人已启动，有什么可以帮你？")

# /help 指令
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("可用功能：\n/start - 启动机器人\n/help - 获取帮助")

# 主程序
async def main():
    application = ApplicationBuilder().token("8594494854:AAEIihyXeYP1HkrqKhuPXej-AYclXEI2f78").build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))

    print("Bot 正在运行…")
    await application.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
