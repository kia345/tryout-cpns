import telebot, random
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
TOKEN = "9028276071:AAHJqslD8hziUvpvWjbE_S9MLuADoQBsVkc"
bot = telebot.TeleBot(TOKEN)
bayar = set()
soal = []
for i in range(1500):
    a, b = random.randint(1, 50), random.randint(1, 50)
    op = random.choice(["+", "-", "*"])
    j = eval(f"{a}{op}{b}")
    soal.append((f"Soal {i+1}: {a} {op} {b} = ?", str(j)))

def menu():
    m = ReplyKeyboardMarkup(resize_keyboard=True)
    m.row(KeyboardButton("Ikut TO"), KeyboardButton("Ranking"))
    m.row(KeyboardButton("Kuota / Bayar"), KeyboardButton("Bantuan"))
    return m

@bot.message_handler(commands=['start'])
def s(m):
    txt = "Premium aktif ✅ Pilih:" if m.chat.id in bayar else "🔒 TERKUNCI\nBayar Rp 39.000 dulu.\nKlik Kuota / Bayar"
    bot.send_message(m.chat.id, txt, reply_markup=menu())

@bot.message_handler(func=lambda m: True)
def h(m):
    t = m.text
    if t == "Kuota / Bayar":
        bot.send_message(m.chat.id, "Transfer MANDIRI 1080010635895 a.n Ridho\nKirim bukti ke @bejoamat")
        return
    if t in ["Ikut TO", "Ranking"] and m.chat.id not in bayar:
        bot.send_message(m.chat.id, "🔒 TERKUNCI! Bayar dulu Rp 39.000", reply_markup=menu())
        return
    if t == "Ikut TO":
        q, ans = random.choice(soal)
        bot.send_message(m.chat.id, q + "\nJawab angka aja!")
        return
    bot.send_message(m.chat.id, "Oke premium, lanjut!")

bot.polling()
