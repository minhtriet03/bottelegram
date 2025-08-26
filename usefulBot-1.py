import os
import logging
import asyncio
from pyrogram import Client, filters
from pyrogram.enums import ChatAction
from langdetect import detect, DetectorFactory
from deep_translator import GoogleTranslator

# --- Cấu hình & Thông tin bot ---
# Ưu tiên lấy từ biến môi trường để bảo mật (fallback sang giá trị mẫu)
API_ID = int(os.getenv("TG_API_ID", "15514193"))  # điền API_ID lấy ở my.telegram.org nếu không dùng env
API_HASH = os.getenv("TG_API_HASH", "7047eb487de88b91bc789cb87a63202b")
BOT_TOKEN = os.getenv("TG_BOT_TOKEN", "8460857126:AAGDD4afaJyBcPTOnvQux_8BzNr0FIybjXU")

# Ổn định kết quả detect của langdetect
DetectorFactory.seed = 0

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

app = Client(
    "translate-bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
)

def auto_translate(text: str) -> str | None:
    """Dịch EN ↔ VI tự động. Trả None nếu không cần dịch hoặc lỗi."""
    if not text or not text.strip():
        return None

    # Detect language
    try:
        detected = detect(text)
    except Exception:
        detected = "en" if text.isascii() else "vi"

    try:
        if detected.startswith("en"):
            return GoogleTranslator(source="en", target="vi").translate(text)
        if detected.startswith("vi"):
            return GoogleTranslator(source="vi", target="en").translate(text)
        # Fallback hướng về phía còn lại dựa theo ASCII
        if text.isascii():
            return GoogleTranslator(source="auto", target="vi").translate(text)
        return GoogleTranslator(source="auto", target="en").translate(text)
    except Exception as exc:
        logging.exception("Translate failed: %s", exc)
        return None


@app.on_message(filters.command(["start"]))
async def start_command(client, message):
    help_text = (
        "Xin chào! Tôi là bot thông dịch Anh ↔ Việt.\n"
        "- Gửi cho tôi đoạn văn tiếng Anh, tôi sẽ dịch sang tiếng Việt.\n"
        "- Gửi tiếng Việt, tôi sẽ dịch sang tiếng Anh.\n"
        "Hoạt động trong chat riêng và cả nhóm."
    )
    await message.reply_text(help_text)

# Bắt tin nhắn trong private và group
@app.on_message(filters.text & (filters.private | filters.group))
async def translate_message(client, message):
    try:
        await client.send_chat_action(message.chat.id, ChatAction.TYPING)
    except Exception:
        pass

    try:
        translated = await asyncio.to_thread(auto_translate, message.text)
        if translated and translated.strip() and translated.strip() != message.text.strip():
            await message.reply_text(translated)
    except Exception as exc:
        logging.exception("Handle message failed: %s", exc)
        # Thông báo lỗi trong private, im lặng trong group để tránh spam
        if message.chat.type == "private":
            await message.reply_text("Sorry, there was an error translating. Please try again!")

print("🤖 Bot is running...")
app.run()
