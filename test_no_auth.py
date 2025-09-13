"""
Tạo script để test với credentials khác hoặc tạo account mới
"""
import logging
from axiomtradeapi import AxiomTradeClient

logging.basicConfig(level=logging.INFO)

def test_without_auth():
    """Test AxiomTradeClient mà không cần authentication"""
    try:
        print("🔍 Test AxiomTradeClient không authentication...")
        
        # Thử khởi tạo client mà không có credentials
        client = AxiomTradeClient()
        
        print(f"Client: {client}")
        print(f"Is authenticated: {client.is_authenticated()}")
        
        # Thử các method public
        print("\n📊 Thử các method public...")
        
        # Thử get_trending_tokens
        try:
            trending = client.get_trending_tokens()
            print(f"Trending tokens: {trending}")
        except Exception as e:
            print(f"get_trending_tokens failed: {e}")
        
        # Thử get_tokens
        try:
            tokens = client.get_tokens()
            print(f"Tokens: {tokens}")
        except Exception as e:
            print(f"get_tokens failed: {e}")
        
        # Thử GetTokenPrice
        try:
            sol_price = client.GetTokenPrice("So11111111111111111111111111111111111111112")
            print(f"SOL price: {sol_price}")
        except Exception as e:
            print(f"GetTokenPrice failed: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

def create_new_account():
    """Hướng dẫn tạo account mới"""
    print("""
    🆕 HƯỚNG DẪN TẠO ACCOUNT MỚI:
    
    1. Truy cập: https://axiom.trade
    2. Nhấn "Sign Up" hoặc "Register"
    3. Điền thông tin:
       - Email: your_email@example.com
       - Password: your_password
       - Confirm password
    4. Verify email (nếu cần)
    5. Đăng nhập và lấy credentials
    
    📝 SAU KHI CÓ ACCOUNT MỚI:
    - Cập nhật config.json với email/password mới
    - Chạy lại test_axiom_websocket.py
    """)

if __name__ == "__main__":
    print("🔍 Chọn option:")
    print("1. Test không authentication")
    print("2. Hướng dẫn tạo account mới")
    
    choice = input("Nhập lựa chọn (1/2): ").strip()
    
    if choice == "1":
        test_without_auth()
    elif choice == "2":
        create_new_account()
    else:
        print("❌ Lựa chọn không hợp lệ")
