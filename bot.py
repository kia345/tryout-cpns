import json, telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "9028276071:AAExIEugDSZwGaI12ZljZeAWcwDY5ADBsjU"
bot = telebot.TeleBot(TOKEN)

with open("soal_lengkap.json", encoding="utf-8") as f:
    soal_list = json.load(f)
print(f"Soal ke-load: {len(soal_list)}")

def kirim_soal(chat_id, idx):
    q = soal_list[idx]
    teks = f"Soal {idx+1}/{len(soal_list)}\n\n{q.get('soal')}\n\n"
    for k in ["A","B","C","D","E"]:
        if k in q:
            teks += f"{k}. {q[k]}\n"
    markup = InlineKeyboardMarkup()
    markup.row(*[InlineKeyboardButton(k, callback_data=f"jawab:{idx}:{k}") for k in ["A","B","C","D","E"] if k in q])
    bot.send_message(chat_id, teks, reply_markup=markup)

@bot.message_handler(commands=["start"])
def start(m):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📝 Mulai TO", callback_data="mulai"))
    bot.send_message(m.chat.id, f"Soal ready: {len(soal_list)}\nKlik Mulai TO.", reply_markup=markup)

@bot.callback_query_handler(func=lambda c: True)
def cb(c):
    if c.data == "mulai":
        kirim_soal(c.message.chat.id, 0)
    elif c.data.startswith("jawab:"):
        _, idx, pilih = c.data.split(":")
        idx = int(idx)
        q = soal_list[idx]
        benar = str(q.get("jawaban","")).strip().upper()
        hasil = "✅ BENAR" if pilih == benar else f"❌ SALAH. Jawaban: {benar}"
        pemb = q.get("pembahasan","")
        markup = InlineKeyboardMarkup()
        if idx + 1 < len(soal_list):
            markup.add(InlineKeyboardButton("➡️ Soal Berikutnya", callback_data=f"next:{idx+1}"))
        bot.send_message(c.message.chat.id, f"{hasil}\n\n{pemb}", reply_markup=markup)
    elif c.data.startswith("next:"):
        idx = int(c.data.split(":")[1])
        kirim_soal(c.message.chat.id, idx)
    bot.answer_callback_query(c.id)

bot.infinity_polling()
