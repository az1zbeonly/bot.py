import telebot
from telebot import types

# BOT TOKENI
TOKEN = "8530937557:AAGlJbFeJKlhQz6ySikS7UrMjZt7N-8glx8"
bot = telebot.TeleBot(TOKEN)

# OBUNA BO‘LINISHI SHART BO‘LGAN KANALLAR
CHANNELS = [
    "@ingoalnews"
]

# OBUNANI TEKSHIRISH FUNKSIYASI
def check_user(user_id):
    for ch in CHANNELS:
        try:
            status = bot.get_chat_member(ch, user_id).status
            if status in ["left", "kicked"]:
                return False
        except:
            return False
    return True

# OBUNA BO‘LMAGANLARGA XABAR
def ask_to_subscribe(chat_id):
    markup = types.InlineKeyboardMarkup()

    for ch in CHANNELS:
        markup.add(
            types.InlineKeyboardButton(
                text=f"{ch} kanaliga obuna bo‘lish",
                url=f"https://t.me/{ch[1:]}"
            )
        )

    markup.add(types.InlineKeyboardButton("Tekshirish", callback_data="check"))

    bot.send_message(
        chat_id,
        "Botdan foydalanish uchun kanallarga obuna bo‘ling 👇",
        reply_markup=markup
    )

# /START KOMANDASI
@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id

    if check_user(user_id):
        bot.send_message(message.chat.id, "Assalomu alaykum!\nKino raqamini kiriting (masalan: 1)")
    else:
        ask_to_subscribe(message.chat.id)

# TEKSHIRISH TUGMASI
@bot.callback_query_handler(func=lambda call: call.data == "check")
def check_callback(call):
    user_id = call.from_user.id

    if check_user(user_id):
        bot.send_message(call.message.chat.id, "Obuna tasdiqlandi!\nEndi kino raqamini kiriting.")
    else:
        bot.send_message(call.message.chat.id, "Hali barcha kanallarga obuna bo‘lmagansiz!")

# FILE_ID CHIQARISH — BOTGA VIDEO FORWARD QILGANDA
@bot.message_handler(content_types=['video'])
def get_file_id(message):
    file_id = message.video.file_id
    bot.send_message(message.chat.id, f"FILE_ID: {file_id}")

# HAR QANDAY XABARNI USHLASH
@bot.message_handler(func=lambda message: True)
def all_messages(message):
    user_id = message.from_user.id

    if not check_user(user_id):
        ask_to_subscribe(message.chat.id)
        return

    text = message.text.strip()

    if not text.isdigit():
        bot.send_message(message.chat.id, "Raqam kiriting (masalan: 1, 2, 3)")
        return

    # Kino raqami bo‘yicha video jo‘natish
    if text == "1":
        bot.send_video(
            message.chat.id,
            "BAACAgIAAyEFAAST5UVaAAIDyGkcNoMfEu_9bmiNHazRtSgmHBsyAAL2fQACaFpYSC-jbRJTrVQMNgQ",
            caption="🎬 1-raqamli kino"
        )

    elif text == "2":
        bot.send_video(
            message.chat.id,
            "BAACAgIAAxkBAAOoaRyZKDOTWmtzYek_FJmoXKfTNIwAAqqCAALh_9hJctKIRlqCV6M2BA",
            caption="🎬 2-raqamli kino"
        )

    elif text == "3":
        bot.send_video(
            message.chat.id,
            "BAACAgIAAxkBAAOsaRyZqI-RMEt4ZaIQn8PrBhRhBfAAAhdYAAIQW2hLzF6E9eDdSIY2BA",
            caption="🎬Million jamoasi 2024-yilgi konsert"
        )


    elif text == "4":
        bot.send_video(
            message.chat.id,
            "BAACAgIAAxkBAAPEaRyd0XswRRaiHLzYzYYe5Qz-o9UAAjoKAAJcJ-FK030AAR_pP_5kNgQ",
            caption="🎬 4-raqamli kino"
        )

    else:
        bot.send_message(message.chat.id, "Bu raqamli kino mavjud emas.")


 

        

# BOTNI ISHGA TUSHURISH
bot.polling()
