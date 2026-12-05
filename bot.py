import telebot, json
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "9028276071:AAExIEugDSZwGaI12ZljZeAWcwDY5ADBsjU"
bot = telebot.TeleBot(TOKEN)

with open("soal_lengkap.json") as f:
    SOAL = json.load(f)

# kalau json-nya dict, ambil list di dalamnya
if isinstance(SOAL, dict):
    SOAL = list(SOAL.values())[0]

print(f"Soal ke-load: {len(SOAL)}")
user_state = {}

def ambil(soal, *keys):
    for k in keys:
        if k in soal:
            return soal[k]
    return ""

@bot.message_handler(commands=['start'])
def start(m):
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("📝 Mulai TO", callback_data="to"))
    bot.send_message(m.chat.id, f"Soal ready: {len(SOAL)}\nKlik TO buat mulai", reply_markup=kb)

@bot.callback_query_handler(func=lambda c: True)
def jawab(q):
    uid = q.from_user.id
    cid = q.message.chat.id
    if q.data == "to":
        user_state[uid] = [0, 0]
        kirim(cid, uid)
        return
    i, skor = user_state[uid]
    soal = SOAL[i]
    kunci = str(ambil(soal, "jawaban", "kunci", "answer")).strip().upper()
    if q.data[1] == kunci[0]:
        skor += 1
    user_state[uid] = [i+1, skor]
    bot.delete_message(cid, q.message.message_id)
    kirim(cid, uid)

def kirim(cid, uid):
    i, skor = user_state[uid]
    if i >= len(SOAL):
        bot.send_message(cid, f"Selesai! Benar {skor}/{len(SOAL)}")
        return
    soal = SOAL[i]
    teks = ambil(soal, "soal", "pertanyaan", "question")
    opsi = ambil(soal, "pilihan", "opsi", "options")
    kb = InlineKeyboardMarkup()
    if isinstance(opsi, dict):
        for k in ["A","B","C","D","E"]:
            if k in opsi:
                kb.add(InlineKeyboardButton(f"{k}. {opsi[k]}", callback_data="j"+k))
    else:
        for o in opsi:
            kb.add(InlineKeyboardButton(str(o), callback_data="j"+str(o)[0]))
    bot.send_message(cid, f"Soal {i+1}/{len(SOAL)}\n\n{teks}", reply_markup=kb)

bot.infinity_polling()
