"""
Test với API Token trực tiếp
"""
import logging
from axiomtradeapi import AxiomTradeClient

logging.basicConfig(level=logging.INFO)

def test_with_api_token():
    """Test với API token"""
    print("🔑 Test với API Token...")
    
    # Nhập API token từ user
    api_token = input("Nhập API Token từ Axiom dashboard: ").strip()
    
    if not api_token:
        print("❌ Không có API token")
        return False
    
    try:
        # Thử khởi tạo client với API token
        client = AxiomTradeClient(auth_token=api_token)
        
        print(f"Client: {client}")
        print(f"Is authenticated: {client.is_authenticated()}")
        
        if client.is_authenticated():
            print("✅ Authentication thành công với API token!")
            
            # Test các method
            try:
                trending = client.get_trending_tokens()
                print(f"Trending tokens: {trending}")
            except Exception as e:
                print(f"get_trending_tokens failed: {e}")
            
            return True
        else:
            print("❌ API token không hợp lệ")
            return False
            
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

if __name__ == "__main__":
    test_with_api_token()
