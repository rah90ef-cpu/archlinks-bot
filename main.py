import telebot, json, os
from telebot import types

TOKEN = "9198771012:AAFbjzBAmSXwDsuxH2ycVNwq02MpCojHNDg"
bot = telebot.TeleBot(TOKEN)
os.makedirs("data", exist_ok=True)

# نستخدم كود قصير لكل جامعة عشان الزر يشتغل
UNIVERSITIES = {
    "U1": {"name": "جامعة الملك سعود", "city": "الرياض", "type": "حكومية", "specs": ["العمارة", "التخطيط العمراني", "علوم البناء", "التصميم الداخلي", "التصميم الجرافيكي", "الفنون"]},
    "U2": {"name": "جامعة الملك فهد", "city": "الظهران", "type": "حكومية", "specs": ["العمارة", "التخطيط العمراني", "هندسة العمارة"]},
    "U3": {"name": "جامعة الملك عبدالعزيز", "city": "جدة", "type": "حكومية", "specs": ["العمارة", "التخطيط العمراني", "التصميم الداخلي", "الفنون"]},
    "U4": {"name": "جامعة الإمام عبدالرحمن", "city": "الدمام", "type": "حكومية", "specs": ["العمارة", "البناء", "التخطيط العمراني", "التصميم الداخلي", "التصميم الجرافيكي"]},
    "U5": {"name": "جامعة أم القرى", "city": "مكة", "type": "حكومية", "specs": ["العمارة الإسلامية", "التصميم الجرافيكي", "التصميم الداخلي"]},
    "U6": {"name": "جامعة الإمام محمد بن سعود", "city": "الرياض", "type": "حكومية", "specs": ["الهندسة المعمارية"]},
    "U7": {"name": "جامعة الأميرة نورة", "city": "الرياض", "type": "حكومية", "specs": ["العمارة", "التصميم الداخلي", "التصميم الجرافيكي"]},
    "U8": {"name": "جامعة الملك خالد", "city": "أبها", "type": "حكومية", "specs": ["العمارة"]},
    "U9": {"name": "جامعة القصيم", "city": "بريدة", "type": "حكومية", "specs": ["العمارة والتخطيط", "التصميم الداخلي"]},
    "U10": {"name": "جامعة طيبة", "city": "المدينة", "type": "حكومية", "specs": ["العمارة", "التصميم الداخلي"]},
    "U11": {"name": "جامعة الطائف", "city": "الطائف", "type": "حكومية", "specs": ["التصميم الداخلي", "التصميم الجرافيكي"]},
    "U12": {"name": "جامعة جازان", "city": "جازان", "type": "حكومية", "specs": ["العمارة", "التصميم الداخلي"]},
    "U13": {"name": "جامعة حائل", "city": "حائل", "type": "حكومية", "specs": ["العمارة", "التصميم الداخلي"]},
    "U14": {"name": "جامعة تبوك", "city": "تبوك", "type": "حكومية", "specs": ["العمارة", "التصميم الداخلي"]},
    "U15": {"name": "جامعة الجوف", "city": "سكاكا", "type": "حكومية", "specs": ["العمارة", "التصميم الداخلي"]},
    "U16": {"name": "جامعة المجمعة", "city": "المجمعة", "type": "حكومية", "specs": ["الهندسة المعمارية", "التصميم الداخلي"]},
    "U17": {"name": "جامعة نجران", "city": "نجران", "type": "حكومية", "specs": ["العمارة", "التصميم الداخلي"]},
    "U18": {"name": "جامعة الحدود الشمالية", "city": "عرعر", "type": "حكومية", "specs": ["العمارة", "التصميم الداخلي"]},
    "U19": {"name": "جامعة الباحة", "city": "الباحة", "type": "حكومية", "specs": ["العمارة"]},
    "U20": {"name": "جامعة جدة", "city": "جدة", "type": "حكومية", "specs": ["العمارة"]},
    "U21": {"name": "جامعة الأمير سطام", "city": "الخرج", "type": "حكومية", "specs": ["هندسة معمارية"]},
    "P1": {"name": "جامعة الأمير سلطان", "city": "الرياض", "type": "أهلية", "specs": ["العمارة", "التصميم الداخلي"]},
    "P2": {"name": "جامعة دار العلوم", "city": "الرياض", "type": "أهلية", "specs": ["العمارة", "التصميم الداخلي", "التصميم الجرافيكي"]},
    "P3": {"name": "جامعة اليمامة", "city": "الرياض", "type": "أهلية", "specs": ["العمارة", "التصميم الداخلي"]},
    "P4": {"name": "جامعة الفيصل", "city": "الرياض", "type": "أهلية", "specs": ["التصميم الداخلي"]},
    "P5": {"name": "جامعة عفت", "city": "جدة", "type": "أهلية", "specs": ["العمارة", "التصميم الداخلي", "التصميم البصري"]},
    "P6": {"name": "جامعة دار الحكمة", "city": "جدة", "type": "أهلية", "specs": ["العمارة", "التصميم الداخلي"]},
    "P7": {"name": "جامعة الأعمال UBT", "city": "جدة", "type": "أهلية", "specs": ["التصميم الداخلي", "التصميم الجرافيكي"]},
    "P8": {"name": "كلية جدة العالمية", "city": "جدة", "type": "أهلية", "specs": ["التصميم الداخلي", "التصميم الجرافيكي"]},
    "P9": {"name": "جامعة الأمير محمد بن فهد", "city": "الخبر", "type": "أهلية", "specs": ["العمارة", "التصميم الداخلي", "التصميم الجرافيكي"]},
    "P10": {"name": "كليات الأصالة", "city": "الدمام", "type": "أهلية", "specs": ["العمارة", "التصميم الداخلي"]},
    "P11": {"name": "جامعة الأمير مقرن", "city": "المدينة", "type": "أهلية", "specs": ["العمارة"]},
    "T1": {"name": "الكليات التقنية للبنين", "city": "متعددة", "type": "تقنية", "specs": ["العمارة", "البناء", "التخطيط", "التصميم الداخلي"]},
    "T2": {"name": "الكليات التقنية للبنات", "city": "متعددة", "type": "تقنية", "specs": ["التصميم الداخلي", "التصميم الجرافيكي"]},
    "T3": {"name": "المعهد الملكي للفنون", "city": "الرياض", "type": "تقنية", "specs": ["الفنون التقليدية"]},
}

def save_link(uid, spec_idx, platform, link, username):
    name = UNIVERSITIES[uid]["name"]
    path = f"data/{uid}.json"
    data = []
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    data.append({"spec": UNIVERSITIES[uid]["specs"][spec_idx], "platform": platform, "link": link, "by": username})
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_links(uid, spec_idx):
    path = f"data/{uid}.json"
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    spec_name = UNIVERSITIES[uid]["specs"][spec_idx]
    return [d for d in data if d["spec"] == spec_name]

user_state = {}

@bot.message_handler(commands=['start'])
def start(message):
    m = types.ReplyKeyboardMarkup(resize_keyboard=True)
    m.add("🎓 تصفح حسب الجامعة", "➕ اضافة رابط محادثة")
    bot.send_message(message.chat.id, "اهلا فيك 🏛️\nبوت روابط طلاب العمارة والتصميم والفنون - السعودية\n\nاختر:", reply_markup=m)

@bot.message_handler(func=lambda m: m.text == "🎓 تصفح حسب الجامعة")
def by_type(message):
    mk = types.InlineKeyboardMarkup()
    mk.add(types.InlineKeyboardButton("🏛️ حكومية", callback_data="t_gov"))
    mk.add(types.InlineKeyboardButton("💎 أهلية - خاصة", callback_data="t_pri"))
    mk.add(types.InlineKeyboardButton("🔧 تقنية ودبلوم", callback_data="t_tec"))
    bot.send_message(message.chat.id, "اختر نوع الجامعة:", reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data.startswith("t_"))
def list_unis(call):
    bot.answer_callback_query(call.id)
    mp = {"t_gov": "حكومية", "t_pri": "أهلية", "t_tec": "تقنية"}
    t = mp[call.data]
    mk = types.InlineKeyboardMarkup()
    for uid, info in UNIVERSITIES.items():
        if info["type"] == t:
            mk.add(types.InlineKeyboardButton(f"{info['name']} - {info['city']}", callback_data=f"u_{uid}"))
    bot.send_message(call.message.chat.id, f"جامعات {t}:", reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data.startswith("u_"))
def list_specs(call):
    bot.answer_callback_query(call.id)
    uid = call.data.replace("u_", "")
    mk = types.InlineKeyboardMarkup()
    for i, s in enumerate(UNIVERSITIES[uid]["specs"]):
        mk.add(types.InlineKeyboardButton(s, callback_data=f"s_{uid}_{i}"))
    bot.send_message(call.message.chat.id, f"🏛️ {UNIVERSITIES[uid]['name']}\nاختر تخصصك:", reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data.startswith("s_"))
def show(call):
    bot.answer_callback_query(call.id)
    _, uid, idx = call.data.split("_")
    idx = int(idx)
    links = get_links(uid, idx)
    if not links:
        bot.send_message(call.message.chat.id, f"لا يوجد روابط بعد لـ {UNIVERSITIES[uid]['specs'][idx]} في {UNIVERSITIES[uid]['name']}\n\nكن أول من يضيف: /add")
    else:
        txt = f"🏛️ {UNIVERSITIES[uid]['name']}\n🎨 {UNIVERSITIES[uid]['specs'][idx]}\n\n"
        for l in links:
            icon = "✈️ تليجرام" if l["platform"] == "telegram" else "💚 واتساب"
            txt += f"{icon}:\n{l['link']}\n\n"
        bot.send_message(call.message.chat.id, txt)

@bot.message_handler(commands=['add'])
def add_cmd(message):
    mk = types.InlineKeyboardMarkup()
    # نعرض أول 10 فقط عشان ما يعلق، وبعدين نكمل
    for uid, info in list(UNIVERSITIES.items())[:15]:
        mk.add(types.InlineKeyboardButton(info['name'], callback_data=f"a_{uid}"))
    bot.send_message(message.chat.id, "اختر الجامعة (الجزء الأول):", reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data.startswith("a_"))
def add_spec(call):
    bot.answer_callback_query(call.id)
    uid = call.data.replace("a_", "")
    user_state[call.from_user.id] = {"uid": uid}
    mk = types.InlineKeyboardMarkup()
    for i, s in enumerate(UNIVERSITIES[uid]["specs"]):
        mk.add(types.InlineKeyboardButton(s, callback_data=f"b_{i}"))
    bot.send_message(call.message.chat.id, f"جامعة: {UNIVERSITIES[uid]['name']}\nاختر التخصص:", reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data.startswith("b_"))
def add_plat(call):
    bot.answer_callback_query(call.id)
    idx = int(call.data.replace("b_", ""))
    user_state[call.from_user.id]["spec_idx"] = idx
    mk = types.InlineKeyboardMarkup()
    mk.add(types.InlineKeyboardButton("✈️ تليجرام", callback_data="p_telegram"))
    mk.add(types.InlineKeyboardButton("💚 واتساب", callback_data="p_whatsapp"))
    bot.send_message(call.message.chat.id, "نوع الرابط؟ لازم محادثة مو قناة", reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data.startswith("p_"))
def ask_link(call):
    bot.answer_callback_query(call.id)
    plat = call.data.replace("p_", "")
    user_state[call.from_user.id]["platform"] = plat
    bot.send_message(call.message.chat.id, "ارسل رابط المحادثة الآن:")

@bot.message_handler(func=lambda m: m.from_user.id in user_state and "platform" in user_state.get(m.from_user.id, {}) and m.text.startswith("http"))
def save_it(message):
    st = user_state.pop(message.from_user.id)
    save_link(st["uid"], st["spec_idx"], st["platform"], message.text, message.from_user.username)
    bot.send_message(message.chat.id, f"تم الحفظ ✅\nفي: {UNIVERSITIES[st['uid']]['name']}\nالتخصص: {UNIVERSITIES[st['uid']]['specs'][st['spec_idx']] }")

@bot.message_handler(func=lambda m: m.text == "➕ اضافة رابط محادثة")
def add_btn(message):
    add_cmd(message)

print("البوت شغال...")
bot.polling(none_stop=True)