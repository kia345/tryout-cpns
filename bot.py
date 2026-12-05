import json, telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "9028276071:AAExIEugDSZwGaI12ZljZeAWcwDY5ADBsjU"
bot = telebot.TeleBot(TOKEN)

with open("soal_lengkap.json", encoding="utf-8") as f:
    soal_list = json.load(f)
print(f"Soal ke-load: {len(soal_list)}")

user_state = {}

def get_soal(q):
    return q.get("soal") or q.get("pertanyaan") or q.get("question") or q.get("teks") or str(q)

def get_pilihan(q):
    p = q.get("pilihan") or q.get("opsi") or q.get("options") or q.get("pilihan_jawaban") or q.get("choices")
    if isinstance(p, dict):
        return [(k, p[k]) for k in ["A","B","C","D","E"] if k in p]
    if isinstance(p, list):
        return [(chr(65+i), v) for i, v in enumerate(p)]
    return []

def get_jawaban(q):
    j = q.get("jawaban") or q.get("kunci") or q.get("jawaban_benar") or q.get("answer") or q.get("correct") or ""
    j = str(j).strip().upper()
    if j and j[0] in "ABCDE":
        return j[0]
    # kalo jawaban isi teks lengkap, cocokin sama pilihan
    for k, v in get_pilihan(q):
        if str(v).strip().lower() == str(j).lower():
            return k
    return j

def kirim_soal(chat_id, idx):
    q = soal_list[idx]
    teks = f"Soal {idx+1}/{len(soal_list)}\n\n{get_soal(q)}\n\n"
    for k, v in get_pilihan(q):
        teks += f"{k}. {v}\n"
    markup = InlineKeyboardMarkup()
    row = []
    for k, v in get_pilihan(q):
        row.append(InlineKeyboardButton(k, callback_data=f"jawab:{idx}:{k}"))
        if len(row) == 5:
            markup.row(*row); row = []
    if row: markup.row(*row)
    bot.send_message(chat_id, teks, reply_markup=markup)

@bot.message_handler(commands=["start"])
def start(m):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📝 Mulai TO", callback_data="mulai"))
    bot.send_message(m.chat.id, f"Soal ready: {len(soal_list)}\nKlik Mulai TO buat mulai.", reply_markup=markup)

@bot.callback_query_handler(func=lambda c: True)
def cb(c):
    if c.data == "mulai":
        user_state[c.from_user.id] = 0
        kirim_soal(c.message.chat.id, 0)
    elif c.data.startswith("jawab:"):
        _, idx, pilih = c.data.split(":")
        idx = int(idx)
        q = soal_list[idx]
        benar = get_jawaban(q)
        hasil = "✅ BENAR" if pilih == benar else f"❌ SALAH. Jawaban: {benar}"
        pemb = q.get("pembahasan") or q.get("penjelasan") or ""
        markup = InlineKeyboardMarkup()
        if idx + 1 < len(soal_list):
            markup.add(InlineKeyboardButton("➡️ Soal Berikutnya", callback_data=f"next:{idx+1}"))
        bot.send_message(c.message.chat.id, f"{hasil}\n\n{pemb}", reply_markup=markup)
    elif c.data.startswith("next:"):
        idx = int(c.data.split(":")[1])
        kirim_soal(c.message.chat.id, idx)
    bot.answer_callback_query(c.id)

bot.infinity_polling()
