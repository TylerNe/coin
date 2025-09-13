"""
Test AxiomTradeClient WebSocket theo hướng dẫn
"""
import logging
import time
import asyncio
from axiomtradeapi import AxiomTradeClient
from config import config

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def on_trade(tr):
    """Callback khi có trade từ Axiom"""
    try:
        print(f"[TRADE] {tr.get('mint', 'N/A')} | Price: {tr.get('price', 'N/A')} | Side: {tr.get('side', 'N/A')} | Amount: {tr.get('amount', 'N/A')}")
    except Exception as e:
        print(f"Lỗi xử lý trade: {e}")

def on_new_token(token_data):
    """Callback khi có token mới từ Axiom"""
    try:
        print(f"[NEW TOKEN] {token_data.get('symbol', 'N/A')} ({token_data.get('mint', 'N/A')}) | Liquidity: {token_data.get('liquidity', 'N/A')}")
    except Exception as e:
        print(f"Lỗi xử lý token mới: {e}")

async def test_axiom_websocket():
    """Test WebSocket connection với Axiom"""
    try:
        print("🔌 Đang khởi tạo AxiomTradeClient...")
        
        # Khởi tạo client
        client = AxiomTradeClient(
            username=config.AXIOM_USERNAME,
            password=config.AXIOM_PASSWORD,
            auth_token=config.AXIOM_AUTH_TOKEN
        )
        
        print("🔐 Đang authenticate...")
        
        # Authenticate
        if not client.is_authenticated():
            if config.AXIOM_USERNAME and config.AXIOM_PASSWORD:
                b64_password = client.get_b64_password(config.AXIOM_PASSWORD)
                result = client.complete_login(config.AXIOM_USERNAME, b64_password)
                if result:
                    print("✅ Đã authenticate thành công!")
                else:
                    print("❌ Authenticate thất bại!")
                    return
            else:
                print("❌ Thiếu username/password trong config.json")
                print("💡 Hãy chỉnh sửa file config.json với credentials thật")
                return
        else:
            print("✅ Đã authenticated")
        
        print("📡 Đang subscribe new tokens...")
        
        # Subscribe new tokens
        client.subscribe_new_tokens(on_new_token)
        
        # Test với SOL mint để subscribe trades
        SOL_MINT = "So11111111111111111111111111111111111111112"
        print(f"📈 Đang subscribe trades cho SOL ({SOL_MINT})...")
        
        # Subscribe trades (nếu method tồn tại)
        if hasattr(client, 'subscribe_trades'):
            client.subscribe_trades(SOL_MINT, on_trade)
            print("✅ Đã subscribe trades")
        else:
            print("⚠️ Method subscribe_trades không tồn tại")
        
        print("🎯 Đang chờ events... (Nhấn Ctrl+C để dừng)")
        print("=" * 60)
        
        # Chờ events
        while True:
            await asyncio.sleep(1)
            
    except KeyboardInterrupt:
        print("\n👋 Đã dừng test")
    except Exception as e:
        print(f"❌ Lỗi: {e}")

if __name__ == "__main__":
    asyncio.run(test_axiom_websocket())
