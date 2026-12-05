import json, os, telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "9028276071:AAExIEugDSZwGaI12ZljZeAWcwDY5ADBsjU"
bot = telebot.TeleBot(TOKEN)

with open("soal_lengkap.json", encoding="utf-8") as f:
    soal_list = json.load(f)

SKOR_FILE = "skor.json"
def load_skor():
    if os.path.exists(SKOR_FILE):
        with open(SKOR_FILE, encoding="utf-8") as f: return json.load(f)
    return {}
def save_skor(d):
    with open(SKOR_FILE, "w", encoding="utf-8") as f: json.dump(d, f)

user_state = {}
user_nama = {}

# === MATERI DALEM ===
MATERI = {
 "TWK": {
  "1. Pancasila": "🇮🇩 PANCASILA\n\nSila 1 Ketuhanan YME: Toleransi, tidak memaksakan agama, ibadah sesuai agama.\nSila 2 Kemanusiaan: Tenggang rasa, tidak semena-mena, menjunjung HAM.\nSila 3 Persatuan: Cinta tanah air, rela berkorban, Bhineka Tunggal Ika.\nSila 4 Kerakyatan: Musyawarah mufakat, tidak memaksakan kehendak.\nSila 5 Keadilan: Gotong royong, tidak boros, kerja keras, adil.\n\nTRIK SOAL: Cari kata kunci. 'Musyawarah' = Sila 4, 'Gotong royong' = Sila 5, 'Toleransi' = Sila 1, 'Tidak semena-mena' = Sila 2, 'Cinta tanah air' = Sila 3.",
  "2. UUD 1945": "📜 UUD 1945\n\nPembukaan 4 Alinea:\n1. Kemerdekaan hak segala bangsa, penjajahan harus dihapuskan.\n2. Perjuangan pergerakan kemerdekaan sampai saat berbahagia.\n3. Atas berkat rahmat Allah, rakyat Indonesia menyatakan kemerdekaan.\n4. Tujuan negara: melindungi segenap bangsa, memajukan kesejahteraan, mencerdaskan kehidupan, ikut perdamaian dunia.\n\nPasal Penting:\nPasal 1 ayat 1: Indonesia negara kesatuan republik.\nPasal 27: Semua warga negara bersamaan kedudukannya di dalam hukum.\nPasal 28: Kemerdekaan berserikat & berkumpul.\nPasal 29: Negara berdasar Ketuhanan YME.\nPasal 33: Perekonomian disusun sebagai usaha bersama berdasar kekeluargaan.\nPasal 34: Fakir miskin dipelihara negara.",
  "3. Sejarah & NKRI": "🏛️ SEJARAH + NKRI\n\nPerang Padri (1803-1837) di Sumatera Barat. Tokoh: Tuanku Imam Bonjol. Lawan: Kaum Adat vs Kaum Padri, lalu Belanda ikut campur.\nPerang Diponegoro (1825-1830) di Jawa. Tokoh: Pangeran Diponegoro.\nPerang Aceh (1873-1904). Tokoh: Cut Nyak Dhien, Teuku Umar.\nSumpah Pemuda 28 Okt 1928: Satu nusa, satu bangsa, satu bahasa Indonesia.\nProklamasi 17 Agustus 1945: Soekarno-Hatta.\n\nNKRI: Bentuk negara kesatuan, bukan federal. Wawasan Nusantara = cara pandang Indonesia sebagai satu kesatuan politik, ekonomi, sosial budaya, pertahanan.",
  "4. Bhineka & Bela Negara": "🤝 BHINEKA TUNGGAL IKA\n\nArtinya: Berbeda-beda tetapi tetap satu jua. Dari Kitab Sutasoma karya Mpu Tantular.\n\nBela Negara:\n• Cinta tanah air, kesadaran berbangsa, setia Pancasila & UUD 1945.\n• Rela berkorban, kemampuan awal bela negara.\n• Contoh: Bayar pajak, ikut pemilu, jaga lingkungan, tolak hoaks.\n\nTRIK: Jawaban yang paling cinta Indonesia + taat aturan + tolak radikalisme = BENAR."
 },
 "TIU": {
  "1. Verbal": "🔤 TIU VERBAL\n\nSinonim = persamaan kata. Antonim = lawan kata.\nAnalogi = hubungan kata. Contoh: Buku : Membaca = Pensil : Menulis.\nSilogisme: Semua A adalah B, Semua B adalah C, maka Semua A adalah C.\n\nTRIK: Cari hubungan paling dekat. Jangan terkecoh kata yang mirip tapi beda makna.\nContoh soal:\nDokter : Pasien = Guru : ?\nJawab: Murid (yang dilayani).",
  "2. Numerik": "🔢 TIU NUMERIK\n\nDeret Angka: Cari selisih / kelipatan.\nContoh: 2, 4, 8, 16, ... -> x2, jawab 32.\nContoh: 3, 6, 11, 18, ... -> +3, +5, +7, jawab +9 = 27.\n\nAritmatika:\nKecepatan = Jarak / Waktu\nPerbandingan senilai: a/b = c/d\nPersentase: Untung = Harga Jual - Harga Beli.\n\nTRIK: Kerjain yang gampang dulu. Kalo deret buntu, coba cek loncat 2 angka (ganjil-genap beda pola).",
  "3. Figural": "🖼️ TIU FIGURAL\n\nPola Gambar: Rotasi (putar), Refleksi (cermin), Penambahan/Pengurangan unsur.\nAnalogi Gambar: Gambar 1 ke Gambar 2 polanya sama dengan Gambar 3 ke ?\n\nTRIK:\n• Hitung jumlah sisi / titik / garis.\n• Lihat arah panah / posisi hitam-putih.\n• Kalo gambar muter, cek searah jarum jam atau berlawanan."
 },
 "TKP": {
  "1. Pelayanan Publik": "🤲 TKP - PELAYANAN PUBLIK\n\nPrinsip: Ramah, cepat, transparan, tidak pungli, tidak diskriminasi.\n\nContoh kasus:\nAda warga marah karena antre lama. Jawaban terbaik: Minta maaf, jelaskan dengan sopan, tawarkan solusi, prioritaskan sesuai prosedur.\nJawaban SALAH: Marah balik, cuekin, suruh pulang.\n\nTRIK TKP: Pilih jawaban PALING aktif menolong + paling sesuai aturan + paling tidak merugikan orang lain.",
  "2. Jejaring & Profesional": "💼 TKP - JEJARING & PROFESIONAL\n\n• Kerja tim: Bagi tugas, komunikasi terbuka, tidak egois.\n• Atasan salah: Ingatkan dengan sopan & data, bukan gosip / diam saja.\n• Rekan kerja konflik: Jadi penengah, fokus ke tujuan kerja.\n• Integritas: Tolak suap, tolak gratifikasi, lapor jika ada pelanggaran.\n\nNilai tertinggi = jawaban yang proaktif, jujur, dan menjaga nama instansi.",
  "3. Sosial Budaya & IT": "🌐 TKP - SOSIAL BUDAYA & IT\n\n• Sosial Budaya: Hormati adat lain, tidak SARA, gotong royong, musyawarah.\n• Teknologi Informasi: Gunakan IT untuk efisiensi, jaga data pribadi, saring hoaks.\n• Anti Radikalisme: Tolak kekerasan atas nama agama/suku, dukung persatuan.\n\nTRIK: Jangan pilih jawaban yang pasif ('biarin aja', 'bukan urusan saya') atau ekstrim ('lawan dengan kekerasan'). Pilih yang moderat & solutif."
 }
}

def menu_utama_markup():
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("📝 Mulai TO", callback_data="mulai"))
    m.add(InlineKeyboardButton("📚 Materi", callback_data="materi_menu"))
    m.add(InlineKeyboardButton("🏆 Ranking", callback_data="ranking"))
    m.add(InlineKeyboardButton("📊 Skor Saya", callback_data="skor_saya"))
    return m

def kirim_soal(chat_id, uid, idx):
    q = soal_list[idx]
    teks = f"Soal {idx+1}/{len(soal_list)}\n\n{q.get('soal')}\n\n"
    for k in ["A","B","C","D","E"]:
        if k in q: teks += f"{k}. {q[k]}\n"
    st = user_state.get(uid, {"benar":0,"jawab":0})
    teks += f"\n📊 Skor: {st['benar']} benar dari {st['jawab']}"
    markup = InlineKeyboardMarkup()
    markup.row(*[InlineKeyboardButton(k, callback_data=f"jawab:{idx}:{k}") for k in ["A","B","C","D","E"] if k in q])
    bot.send_message(chat_id, teks, reply_markup=markup)

def kirim_ranking(chat_id):
    data = load_skor()
    if not data:
        bot.send_message(chat_id, "🏆 Ranking masih kosong. Kerjain TO dulu!", reply_markup=menu_utama_markup()); return
    urut = sorted(data.items(), key=lambda x: x[1].get("benar",0), reverse=True)[:10]
    teks = "🏆 TOP 10 RANKING\n\n"
    for i,(uid,s) in enumerate(urut,1):
        persen = round(s["benar"]/s["jawab"]*100,1) if s["jawab"] else 0
        teks += f"{i}. {s.get('nama','Peserta')} - {s['benar']} benar / {s['jawab']} soal ({persen}%)\n"
    bot.send_message(chat_id, teks, reply_markup=menu_utama_markup())

def kirim_materi_menu(chat_id):
    m = InlineKeyboardMarkup()
    m.add(InlineKeyboardButton("🇮🇩 TWK", callback_data="materi_kat:TWK"))
    m.add(InlineKeyboardButton("🔢 TIU", callback_data="materi_kat:TIU"))
    m.add(InlineKeyboardButton("🤲 TKP", callback_data="materi_kat:TKP"))
    m.add(InlineKeyboardButton("⬅️ Kembali ke Menu Utama", callback_data="menu_utama"))
    bot.send_message(chat_id, "📚 Pilih Materi:", reply_markup=m)

@bot.message_handler(commands=["start","materi","ranking","skor"])
def cmd(m):
    user_nama[str(m.from_user.id)] = m.from_user.first_name or "Peserta"
    if m.text == "/materi": kirim_materi_menu(m.chat.id)
    elif m.text == "/ranking": kirim_ranking(m.chat.id)
    elif m.text == "/skor":
        data = load_skor(); s = data.get(str(m.from_user.id), {"benar":0,"jawab":0})
        persen = round(s["benar"]/s["jawab"]*100,1) if s["jawab"] else 0
        bot.send_message(m.chat.id, f"📊 Skor Kamu: {s['benar']} benar / {s['jawab']} ({persen}%)", reply_markup=menu_utama_markup())
    else:
        bot.send_message(m.chat.id, f"Soal ready: {len(soal_list)}\nPilih menu:", reply_markup=menu_utama_markup())

@bot.callback_query_handler(func=lambda c: True)
def cb(c):
    uid = c.from_user.id
    user_nama[str(uid)] = c.from_user.first_name or "Peserta"
    if c.data == "menu_utama":
        bot.send_message(c.message.chat.id, "Pilih menu:", reply_markup=menu_utama_markup())
    elif c.data == "mulai":
        user_state[uid] = {"benar":0,"jawab":0}
        kirim_soal(c.message.chat.id, uid, 0)
    elif c.data == "materi_menu": kirim_materi_menu(c.message.chat.id)
    elif c.data.startswith("materi_kat:"):
        kat = c.data.split(":")[1]
        m = InlineKeyboardMarkup()
        for judul in MATERI[kat].keys():
            m.add(InlineKeyboardButton(judul, callback_data=f"materi_isi:{kat}:{judul}"))
        m.add(InlineKeyboardButton("⬅️ Kembali", callback_data="materi_menu"))
        bot.send_message(c.message.chat.id, f"📚 Materi {kat} - Pilih sub-materi:", reply_markup=m)
    elif c.data.startswith("materi_isi:"):
        _, kat, judul = c.data.split(":", 2)
        m = InlineKeyboardMarkup()
        m.add(InlineKeyboardButton("⬅️ Kembali ke "+kat, callback_data=f"materi_kat:{kat}"))
        m.add(InlineKeyboardButton("🏠 Menu Utama", callback_data="menu_utama"))
        bot.send_message(c.message.chat.id, MATERI[kat][judul], reply_markup=m)
    elif c.data == "ranking": kirim_ranking(c.message.chat.id)
    elif c.data == "skor_saya":
        data = load_skor(); s = data.get(str(uid), {"benar":0,"jawab":0})
        persen = round(s["benar"]/s["jawab"]*100,1) if s["jawab"] else 0
        bot.send_message(c.message.chat.id, f"📊 Skor Kamu: {s['benar']} benar / {s['jawab']} ({persen}%)", reply_markup=menu_utama_markup())
    elif c.data.startswith("jawab:"):
        _, idx, pilih = c.data.split(":"); idx=int(idx)
        q = soal_list[idx]; benar = str(q.get("jawaban","")).strip().upper()
        st = user_state.get(uid, {"benar":0,"jawab":0}); st["jawab"]+=1
        is_benar = (pilih==benar)
        if is_benar: st["benar"]+=1
        user_state[uid]=st
        data=load_skor(); data[str(uid)]={"nama":user_nama.get(str(uid),"Peserta"),"benar":st["benar"],"jawab":st["jawab"]}; save_skor(data)
        hasil = "✅ BENAR" if is_benar else f"❌ SALAH. Jawaban: {benar}"
        markup = InlineKeyboardMarkup()
        if idx+1 < len(soal_list): markup.add(InlineKeyboardButton("➡️ Soal Berikutnya", callback_data=f"next:{idx+1}"))
        else:
            persen = round(st["benar"]/st["jawab"]*100,1) if st["jawab"] else 0
            hasil += f"\n\n🎉 TO SELESAI! Skor: {st['benar']}/{st['jawab']} ({persen}%)"
            markup.add(InlineKeyboardButton("🏆 Ranking", callback_data="ranking"))
        bot.send_message(c.message.chat.id, f"{hasil}\n\n{q.get('pembahasan','')}", reply_markup=markup)
    elif c.data.startswith("next:"):
        kirim_soal(c.message.chat.id, uid, int(c.data.split(":")[1]))
    bot.answer_callback_query(c.id)

print(f"Soal ke-load: {len(soal_list)}")
bot.infinity_polling()
