import telebot from telebot.types import Message

Bot tokeningizni shu yerga yozing

TOKEN = "BOT_TOKENINGIZNI_YOZING"

bot = telebot.TeleBot(TOKEN)

Kino kodlari bazasi

movies = { "101": { "name": "Fast & Furious", "file_id": "VIDEO_FILE_ID_1" }, "102": { "name": "Avengers", "file_id": "VIDEO_FILE_ID_2" }, "103": { "name": "Spider-Man", "file_id": "VIDEO_FILE_ID_3" } }

@bot.message_handler(commands=['start']) def start(message: Message): text = ( "Salom! Kino botga xush kelibsiz.\n\n" "Kino olish uchun kod yuboring.\n" "Masalan: 101" ) bot.send_message(message.chat.id, text)

@bot.message_handler(func=lambda message: True) def send_movie(message: Message): code = message.text.strip()

if code in movies:
    movie = movies[code]
    bot.send_message(message.chat.id, f"Topildi: {movie['name']}")

    # Telegram video file_id orqali yuborish
    bot.send_video(message.chat.id, movie['file_id'])
else:
    bot.send_message(message.chat.id, "Bunday kino kodi topilmadi.")

print("Bot ishga tushdi...") bot.infinity_polling()
