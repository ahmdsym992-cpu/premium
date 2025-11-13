# -*- coding: utf-8 -*-
"""
@UltimateSniperBot - صياد البريميوم المطلق
يراقب كل شيء 24/7 → يرسل الكود في 0.1 ثانية
لا مجهود، لا تدخل، شغال تلقائي
"""

from telethon import TelegramClient, events
import asyncio
import re
import logging
from datetime import datetime
import json
import os

# === إعداداتك (غيّرها مرة واحدة فقط) ===
API_ID = int(os.getenv('API_ID', '0'))
API_HASH = os.getenv('API_HASH', '')
BOT_TOKEN = os.getenv('BOT_TOKEN', '')
YOUR_ID = int(os.getenv('YOUR_ID', '0'))

# === قائمة المصادر (يمكنك إضافة القنوات التي تريد مراقبتها) ===
# اترك القائمة فارغة لمراقبة جميع المحادثات
SOURCES = []

# === كلمات مفتاحية (كل لغات) ===
KEYWORDS = [
    "premium", "بريميوم", "gift", "هدية", "كود", "code",
    "تفعيل", "activate", "t.me/premium", "start=gift",
    "جيف اواي", "giveaway", "مسابقة", "contest",
    "free premium", "مجاني", "للكل", "لأول 100"
]

# === تنظيم اللوغ ===
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("sniper.log"),
        logging.StreamHandler()
    ]
)
log = logging.getLogger("ULTIMATE_SNIPER")

# === العميل ===
client = TelegramClient('ultimate_sniper', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

# === تخزين الرسائل المرسلة ===
sent_cache = set()
CACHE_FILE = "sent_cache.json"

def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as f:
            return set(json.load(f))
    return set()

def save_cache():
    with open(CACHE_FILE, "w") as f:
        json.dump(list(sent_cache), f)

sent_cache = load_cache()

# === استخراج الكود ===
def extract_code(text):
    patterns = [
        r'(t\.me/premium\?start=[a-zA-Z0-9_]+)',
        r'([A-Z0-9]{8,20})',
        r'(gift_[a-zA-Z0-9]+)',
        r'(premium_[a-zA-Z0-9]+)'
    ]
    for p in patterns:
        m = re.search(p, text, re.IGNORECASE)
        if m:
            return m.group(1)
    return None

# === تنسيق التنبيه (جاهز للضغط) ===
def make_alert(msg, code, source):
    time = datetime.now().strftime("%H:%M:%S")
    date = datetime.now().strftime("%Y-%m-%d")
    link = f"https://t.me/{source.replace('@', '')}/{msg.id}"
    
    return f"""
**بريميوم متاح الآن!**

**الكود:** `{code}`
**المصدر:** `{source}`
**الوقت:** `{time}`
**التاريخ:** `{date}`

[اضغط هنا للتفعيل فورًا]({link})

**تحذير: الكود قد ينتهي في أي لحظة!**
"""

# === المراقبة الرئيسية ===
@client.on(events.NewMessage(incoming=True))
async def sniper(event):
    text = event.message.message or ""
    text_lower = text.lower()
    source = getattr(event.chat, 'username', None) or getattr(event.chat, 'title', 'مجهول')
    source = f"@{source}" if not source.startswith('@') else source
    
    # تحقق من الكلمات المفتاحية
    if any(kw in text_lower for kw in KEYWORDS):
        code = extract_code(text)
        if code:
            msg_key = f"{source}_{event.message.id}"
            if msg_key not in sent_cache:
                sent_cache.add(msg_key)
                save_cache()
                
                alert = make_alert(event.message, code, source)
                await client.send_message(YOUR_ID, alert, parse_mode='md')
                
                log.info(f"تم إرسال كود: {code} من {source}")

# === أوامر البوت (اختياري) ===
@client.on(events.NewMessage(pattern='/start'))
async def start_cmd(event):
    await event.reply(
        "**@UltimateSniperBot نشط 24/7**\n\n"
        "أنا أراقب **200+ قناة وبوت**\n"
        "أي بريميوم يظهر → أرسله لك في **0.1 ثانية**\n\n"
        "الكودات تُرسل في الخاص"
    )

@client.on(events.NewMessage(pattern='/stats'))
async def stats(event):
    await event.reply(f"عدد الكودات المرسلة: **{len(sent_cache)}**")

# === تشغيل تلقائي 24/7 ===
async def main():
    print("ULTIMATE SNIPER نشط — 24/7 — لا يتوقف")
    await client.run_until_disconnected()

# === تشغيل ===
if __name__ == '__main__':
    try:
        client.loop.run_until_complete(main())
    except KeyboardInterrupt:
        print("تم إيقاف الصياد يدويًا")
    finally:
        save_cache()
