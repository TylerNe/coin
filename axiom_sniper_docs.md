# Axiom Sniper Bot Docs

Tài liệu dành riêng cho việc xây dựng sniper bot trên **Axiom (Solana)**.  
Mục tiêu: Cursor Copilot có thể tham chiếu khi bạn viết code Python/TypeScript.

---

## 1. Giới thiệu Axiom
- Axiom là nền tảng trading trên Solana, được hỗ trợ bởi Y Combinator.
- Nổi bật:
  - **MEV-resistant execution** (hạn chế bị front-run).
  - **Auto strategies / agents**: cho phép triển khai rule-based hoặc agent-based trading.
  - Đạt doanh thu >$100M chỉ trong 129 ngày kể từ khi launch → thanh khoản & volume cao.

---

## 2. Axiom Python SDK – `AxiomTradeAPI-py`

### Installation
```bash
pip install axiomtradeapi
```

### Các class chính

* `AxiomTradeClient`

  * Kết nối RPC/WebSocket.
  * Các hàm cơ bản:

    * `get_balance(address)` – lấy số dư.
    * `get_balances(addresses)` – lấy nhiều số dư cùng lúc.
    * `send_transaction(tx)` – gửi giao dịch.
    * `subscribe_trades(mint, callback)` – lắng nghe real-time trade của một token.

### Cấu hình

* **Retry logic**: tự động thử lại khi RPC fail.
* **Timeouts**: config để không bị treo request.
* **WebSocket streaming**: cập nhật real-time giá và giao dịch.

📚 Docs: [chipadevteam.github.io/AxiomTradeAPI-py](https://chipadevteam.github.io/AxiomTradeAPI-py/installation/?utm_source=chatgpt.com)

---

## 3. Axiom Agents

### Agent Creation

* Axiom hỗ trợ tạo "agent" để tự động hóa trade.
* Dùng **ai16z API & SDK** để:

  * Deploy agent.
  * Tích hợp nhiều kênh (Telegram, Twitter, Discord).
  * Quản lý state & rule của bot.

📚 Docs:

* [Agent Creation](https://docs.axiomsolana.ai/getting-started/agent-creation?utm_source=chatgpt.com)
* [Leveraging ai16z API](https://docs.axiomsolana.ai/technical-overview/leveraging-ai16z-api-and-sdk?utm_source=chatgpt.com)

---

## 4. Flow cơ bản cho Axiom Sniper Bot

1. **Nghe token mới**

   * Qua Axiom API / WebSocket stream.
   * Hoặc dùng aggregator như Bitquery để theo dõi listing.

2. **Filter token**

   * Ticker ≤ 6 ký tự, exclude blacklist.
   * Min liquidity / min volume.
   * Thời gian ra mắt < 5 phút.

3. **Honeypot test**

   * Simulate một lệnh bán nhỏ trước khi mua lớn.

4. **Mua token**

   * Build transaction với `AxiomTradeClient`.
   * Ưu tiên **priority fee** thấp latency.

5. **Auto-sell**

   * TP +30%, SL −15% hoặc theo bonding curve migration.
   * Dùng WebSocket stream để theo dõi giá.

---

## 5. Modules gợi ý

| Module              | Mô tả                                               |
| ------------------- | --------------------------------------------------- |
| `axiom_listener.py` | Lắng nghe token mới qua Axiom API/WS.               |
| `axiom_executor.py` | Hàm `buy(mint, amount)` và `sell(mint, amount)`.    |
| `filter.py`         | Lọc token theo rule (ticker, liquidity, blacklist). |
| `honeypot_test.py`  | Simulate bán nhỏ để tránh honeypot.                 |
| `auto_sell.py`      | TP/SL module theo PnL.                              |
| `logger.py`         | Ghi log và gửi alert Telegram/Discord.              |

---

## 6. Ví dụ Python cơ bản

```python
from axiomtradeapi import AxiomTradeClient

client = AxiomTradeClient(rpc="https://your-rpc")

# Check balance
balance = client.get_balance("YourWalletAddress")
print("Balance:", balance)

# Subscribe trade stream
def on_trade(trade):
    print("New trade:", trade)

client.subscribe_trades("MintAddressHere", on_trade)

# Buy token
tx = client.build_buy_tx(mint="MintAddressHere", sol_amount=0.05, slippage=15)
sig = client.send_transaction(tx)
print("Buy sig:", sig)
```

---

## 7. Lưu ý bảo mật & rủi ro

* Dùng **ví riêng** cho bot.
* Test với số vốn nhỏ (0.001–0.005 SOL).
* Luôn có **filter + honeypot test** trước khi bắn lệnh lớn.
* Kiểm tra API key / rate limit của Axiom khi chạy lâu dài.

---
