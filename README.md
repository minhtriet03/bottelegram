# Telegram Translator Bot

Bot Telegram tự động dịch Anh ↔ Việt sử dụng Google Translate API.

## Tính năng

- Tự động detect ngôn ngữ (Anh/Việt)
- Dịch 2 chiều Anh ↔ Việt
- Hoạt động trong chat riêng và nhóm
- Typing indicator khi đang dịch
- Error handling và logging

## Cài đặt

### Local Development

1. Clone repository:
```bash
git clone https://github.com/yourusername/BotTele.git
cd BotTele
```

2. Tạo virtual environment:
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1  # Windows
```

3. Cài dependencies:
```bash
pip install -r requirements.txt
```

4. Thiết lập environment variables:
```bash
setx TG_API_ID "your_api_id"
setx TG_API_HASH "your_api_hash"
setx TG_BOT_TOKEN "your_bot_token"
```

5. Chạy bot:
```bash
python usefulBot-1.py
```

### Deploy trên Render

1. Push code lên GitHub
2. Tạo Web Service trên Render
3. Thêm Environment Variables:
   - `TG_API_ID`
   - `TG_API_HASH`
   - `TG_BOT_TOKEN`
4. Deploy

## Sử dụng

- Gửi `/start` để xem hướng dẫn
- Gửi text tiếng Anh → bot dịch sang tiếng Việt
- Gửi text tiếng Việt → bot dịch sang tiếng Anh

## Cấu hình

Để đổi ngôn ngữ khác, sửa trong function `auto_translate()`:
- Thay `"vi"` bằng mã ngôn ngữ mới (ví dụ: `"zh"` cho tiếng Trung)
- Cập nhật help text trong `start_command()`

## Dependencies

- pyrogram: Telegram API client
- deep-translator: Google Translate API
- langdetect: Language detection
- tgcrypto: Encryption for Telegram
