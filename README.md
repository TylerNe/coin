# Axiom Sniper Bot

Bot sniper tự động cho Axiom (Solana) với các tính năng:

## 🚀 Tính năng chính

- **Auto Token Discovery**: Tự động phát hiện token mới trên Axiom
- **Smart Filtering**: Lọc token theo ticker, liquidity, tuổi token
- **Honeypot Protection**: Test honeypot trước khi mua
- **Auto Trading**: Mua/bán tự động với TP/SL
- **Real-time Monitoring**: Theo dõi positions và PnL
- **Multi-channel Alerts**: Thông báo qua Telegram/Discord

## 📁 Cấu trúc dự án

```
Bot-coin/
├── axiom_sniper_docs.md    # Tài liệu Axiom
├── requirements.txt        # Dependencies
├── config.py              # Cấu hình bot
├── logger.py              # Logging & alerts
├── axiom_executor.py      # Axiom trading client
├── axiom_listener.py      # Token discovery & monitoring
├── filter.py              # Token filtering logic
├── honeypot_test.py       # Honeypot detection
├── auto_sell.py           # TP/SL automation
├── main.py                # Main bot runner
└── .env.example           # Environment variables template
```

## 🛠️ Cài đặt

1. **Clone repository**
```bash
git clone <your-repo>
cd Bot-coin
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Setup environment**
```bash
cp .env.example .env
# Edit .env với thông tin wallet và API keys
```

4. **Chạy bot**
```bash
python main.py
```

## ⚙️ Cấu hình

Chỉnh sửa file `.env`:

- `WALLET_PRIVATE_KEY`: Private key của wallet
- `WALLET_ADDRESS`: Địa chỉ wallet
- `RPC_URL`: Solana RPC endpoint
- `MAX_BUY_AMOUNT_SOL`: Số SOL tối đa mỗi lần mua
- `TAKE_PROFIT_PERCENT`: % lãi để bán
- `STOP_LOSS_PERCENT`: % lỗ để cắt lỗ

## 🔧 Modules

### `axiom_executor.py`
- Kết nối AxiomTradeClient
- Thực hiện buy/sell transactions
- Quản lý positions

### `axiom_listener.py`
- Nghe token mới qua WebSocket
- Xử lý token discovery pipeline
- Orchestrate các modules khác

### `filter.py`
- Lọc token theo rules
- Blacklist management
- Token validation

### `honeypot_test.py`
- Test honeypot trước khi mua
- Contract analysis
- Sellability check

### `auto_sell.py`
- Monitor positions
- Execute TP/SL
- Emergency sell all

### `logger.py`
- Console & file logging
- Telegram/Discord alerts
- Error tracking

## 🚨 Lưu ý bảo mật

- **Dùng ví riêng** cho bot trading
- **Test với số tiền nhỏ** trước khi chạy production
- **Luôn có filter + honeypot test**
- **Monitor logs** thường xuyên
- **Backup private key** an toàn

## 📊 Monitoring

Bot sẽ gửi alerts qua:
- Console logs
- Telegram (nếu config)
- Discord webhook (nếu config)
- Log file (`axiom_bot.log`)

## 🛑 Dừng bot

- Nhấn `Ctrl+C` để dừng gracefully
- Bot sẽ tự động bán tất cả positions
- Hiển thị final stats

## 🔄 Updates

Để update bot:
1. Dừng bot hiện tại
2. Pull code mới
3. Install dependencies mới
4. Restart bot

---

**⚠️ Disclaimer**: Trading bot có rủi ro cao. Chỉ sử dụng với số tiền bạn có thể chấp nhận mất.
