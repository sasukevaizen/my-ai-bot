import os
import telebot
from groq import Groq

# دریافت اطلاعات حساس از Environment Variables (تنظیمات Render)
BOT_TOKEN = os.getenv("BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# بررسی متصل بودن کلیدها
if not BOT_TOKEN or not GROQ_API_KEY:
    print("Error: BOT_TOKEN or GROQ_API_KEY is not set in Environment Variables!")

bot = telebot.TeleBot(BOT_TOKEN)
client = Groq(api_key=GROQ_API_KEY)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام حسین جان! ربات هوشمند تو با موفقیت اصلاح شد و آماده‌ست. 🚀\nحالا با خیال راحت سوالت رو بپرس.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "تو یک دستیار هوشمند هستی. همیشه به زبان فارسی پاسخ بده."
                },
                {
                    "role": "user",
                    "content": message.text,
                }
            ],
            model="llama-3.1-70b-versatile",
        )
        
        response_text = chat_completion.choices[0].message.content
        bot.reply_to(message, response_text)
        
    except Exception as e:
        print(f"Error: {e}")
        bot.reply_to(message, "یه خطای فنی سمت سرور رخ داد. دوباره تلاش کن.")

if __name__ == "__main__":
    print("Bot is running securely...")
    bot.infinity_polling()