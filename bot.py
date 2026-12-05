import json, os, telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "9028276071:AAExIEugDSZwGaI12ZljZeAWcwDY5ADBsjU"
bot = telebot.TeleBot(TOKEN)

with open("soal_lengkap.json", encoding="utf-8") as f:
    soal_list = json.load(f)

SKOR_FILE = "skor.json"
def load_skor():
    if os.path.exists(SKOR_FILE):
        with open(SKOR_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}
def save_skor(data):
    with open(SKOR_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f)

user_state = {}  # user_id -> {"idx":0, "benar":0, "jawab":0}
user_nama = {}

MATERI = {
    "TWK": "📚 TWK - Tes Wawasan Kebangsaan\n\n• Pancasila: 5 sila + butir-butir pengamalan\n• UUD 1945: Pembukaan 4 alinea, pasal-pasal penting\n• Bhineka Tunggal Ika, NKRI, Sejarah perjuangan\n• Perang Padri, Diponegoro, dll di Sumatera/Jawa\n• Tips: hafalin tahun + tokoh + tempat perang.",
    "TIU": "📚 TIU - Tes Intelegensia Umum\n\n• Verbal: sinonim, antonim, analogi kata\n• Numerik: deret angka, aritmatika, perbandingan\n• Figural: pola gambar, rotasi, pencerminan\n• Tips: kerjain yang gampang dulu, jangan stuck 1 soal.",
    "TKP": "📚 TKP - Tes Karakteristik Pribadi\n\n• Pelayanan publik, jejaring kerja, sosial budaya\n• Teknologi informasi, profesionalisme\n• Anti radikalisme, integritas\n• Tips: pilih jawaban paling positif, pro-rakyat, dan sesuai aturan. Jangan pilih jawaban ekstrim / pasif."
}

def kirim_soal(chat_id, user_id, idx):
    q = soal_list[idx]
    teks = f"Soal {idx+1}/{len(soal_list)}\n\n{q.get('soal')}\n\n"
    for k in ["A","B","C","D","E"]:
        if k in q:
            teks += f"{k}. {q[k]}\n"
    st = user_state.get(user_id, {"benar":0,"jawab":0})
    teks += f"\n📊 Skor sementara: {st['benar']} benar dari {st['jawab']} dijawab"
    markup = InlineKeyboardMarkup()
    markup.row(*[InlineKeyboardButton(k, callback_data=f"jawab:{idx}:{k}") for k in ["A","B","C","D","E"] if k in q])
    bot.send_message(chat_id, teks, reply_markup=markup)

@bot.message_handler(commands=["start"])
def start(m):
    user_nama[str(m.from_user.id)] = m.from_user.first_name or "Peserta"
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("📝 Mulai TO", callback_data="mulai"))
    markup.add(InlineKeyboardButton("📚 Materi", callback_data="materi_menu"))
    markup.add(InlineKeyboardButton("🏆 Ranking", callback_data="ranking"))
    markup.add(InlineKeyboardButton("📊 Skor Saya", callback_data="skor_saya"))
    bot.send_message(m.chat.id, f"Soal ready: {len(soal_list)}\nPilih menu:", reply_markup=markup)

@bot.message_handler(commands=["skor", "ranking", "materi"])
def cmd(m):
    if m.text == "/skor":
        data = load_skor()
        s = data.get(str(m.from_user.id), {"benar":0,"jawab":0})
        persen = round(s["benar"]/s["jawab"]*100,1) if s["jawab"] else 0
        bot.send_message(m.chat.id, f"📊 Skor Kamu:\nBenar: {s['benar']}\nDijawab: {s['jawab']}\nAkurasi: {persen}%")
    elif m.text == "/ranking":
        kirim_ranking(m.chat.id)
    elif m.text == "/materi":
        kirim_materi_menu(m.chat.id)

def kirim_ranking(chat_id):
    data = load_skor()
    if not data:
        bot.send_message(chat_id, "🏆 Ranking masih kosong. Kerjain TO dulu!")
        return
    urut = sorted(data.items(), key=lambda x: x[1].get("benar",0), reverse=True)[:10]
    teks = "🏆 TOP 10 RANKING\n\n"
    for i,(uid,s) in enumerate(urut,1):
        nama = user_nama.get(uid, f"User {uid}")
        persen = round(s["benar"]/s["jawab"]*100,1) if s["jawab"] else 0
        teks += f"{i}. {nama} - {s['benar']} benar / {s['jawab']} soal ({persen}%)\n"
    bot.send_message(chat_id, teks)

def kirim_materi_menu(chat_id):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("TWK", callback_data="materi:TWK"))
    markup.add(InlineKeyboardButton("TIU", callback_data="materi:TIU"))
    markup.add(InlineKeyboardButton("TKP", callback_data="materi:TKP"))
    bot.send_message(chat_id, "📚 Pilih Materi:", reply_markup=markup)

@bot.callback_query_handler(func=lambda c: True)
def cb(c):
    uid = c.from_user.id
    user_nama[str(uid)] = c.from_user.first_name or "Peserta"
    if c.data == "mulai":
        user_state[uid] = {"idx":0, "benar":0, "jawab":0}
        kirim_soal(c.message.chat.id, uid, 0)
    elif c.data == "materi_menu":
        kirim_materi_menu(c.message.chat.id)
    elif c.data.startswith("materi:"):
        kat = c.data.split(":")[1]
        bot.send_message(c.message.chat.id, MATERI.get(kat, "Belum ada"))
    elif c.data == "ranking":
        kirim_ranking(c.message.chat.id)
    elif c.data == "skor_saya":
        data = load_skor()
        s = data.get(str(uid), {"benar":0,"jawab":0})
        persen = round(s["benar"]/s["jawab"]*100,1) if s["jawab"] else 0
        bot.send_message(c.message.chat.id, f"📊 Skor Kamu:\nBenar: {s['benar']}\nDijawab: {s['jawab']}\nAkurasi: {persen}%")
    elif c.data.startswith("jawab:"):
        _, idx, pilih = c.data.split(":")
        idx = int(idx)
        q = soal_list[idx]
        benar = str(q.get("jawaban","")).strip().upper()
        st = user_state.get(uid, {"benar":0,"jawab":0})
        st["jawab"] += 1
        is_benar = (pilih == benar)
        if is_benar: st["benar"] += 1
        user_state[uid] = st
        # simpan permanen
        data = load_skor()
        data[str(uid)] = {"nama": user_nama.get(str(uid),"Peserta"), "benar": st["benar"], "jawab": st["jawab"]}
        save_skor(data)
        hasil = "✅ BENAR" if is_benar else f"❌ SALAH. Jawaban: {benar}"
        pemb = q.get("pembahasan","")
        markup = InlineKeyboardMarkup()
        if idx + 1 < len(soal_list):
            markup.add(InlineKeyboardButton("➡️ Soal Berikutnya", callback_data=f"next:{idx+1}"))
        else:
            persen = round(st["benar"]/st["jawab"]*100,1) if st["jawab"] else 0
            markup.add(InlineKeyboardButton("🏆 Lihat Ranking", callback_data="ranking"))
            hasil += f"\n\n🎉 TO SELESAI!\nSkor akhir: {st['benar']}/{st['jawab']} ({persen}%)"
        bot.send_message(c.message.chat.id, f"{hasil}\n\n{pemb}", reply_markup=markup)
    elif c.data.startswith("next:"):
        idx = int(c.data.split(":")[1])
        kirim_soal(c.message.chat.id, uid, idx)
    bot.answer_callback_query(c.id)

print(f"Soal ke-load: {len(soal_list)}")
bot.infinity_polling()
