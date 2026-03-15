import os
import time

# አስፈላጊ የሆኑ ላይብረሪዎችን በራስ-ሰር ለመጫን
try:
    from deep_translator import GoogleTranslator
    import telebot
except ImportError:
    os.system('pip install deep-translator pyTelegramBotAPI')
    from deep_translator import GoogleTranslator
    import telebot

# የቦት ቶከን
BOT_TOKEN = '8513407967:AAGV2AW7-oUOhIsKwDfw5IePnwL0x9RV-CM'
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "ሰላም ዳንኤል! 👋 የትርጉም ቦቱ ተስተካክሏል።\n\n- አማርኛ ብትጽፍ ወደ English እተረጉማለሁ።\n- English ብትጽፍ ወደ አማርኛ እተረጉማለሁ።")

@bot.message_handler(func=lambda message: True)
def translate_message(message):
    try:
        bot.send_chat_action(message.chat.id, 'typing')
        user_text = message.text
        
        # መጀመሪያ ቋንቋውን ለመለየት (በመጀመሪያው 50 ፊደል ይገምታል)
        # የአማርኛ ፊደላት ካሉበት ወደ English እንዲቀይር እናደርጋለን
        is_amharic = any('\u1200' <= char <= '\u137F' for char in user_text)
        
        if is_amharic:
            target_lang = 'en'  # አማርኛ ከሆነ ወደ እንግሊዝኛ
        else:
            target_lang = 'am'  # ሌላ (English) ከሆነ ወደ አማርኛ
            
        translated = GoogleTranslator(source='auto', target=target_lang).translate(user_text)
        bot.reply_to(message, translated)
        
    except Exception as e:
        print(f"Error: {e}")
        bot.reply_to(message, "ኔትወርክ ተቋርጧል፣ እባክህ VPN አብራና ድጋሚ ሞክር።")

# መቆራረጥን ለመከላከል
if __name__ == '__main__':
    print("--- ቦቱ ስራ ጀምሯል! ---")
    bot.infinity_polling()
