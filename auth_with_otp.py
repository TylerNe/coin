"""
Authentication với OTP cho Axiom Trade
"""
import logging
from axiomtradeapi import AxiomTradeClient
from config import config

logging.basicConfig(level=logging.INFO)

def auth_with_otp():
    """Authentication với OTP"""
    try:
        print("🔐 Authentication với OTP...")
        
        client = AxiomTradeClient(
            username=config.AXIOM_USERNAME,
            password=config.AXIOM_PASSWORD,
            auth_token=config.AXIOM_AUTH_TOKEN
        )
        
        print(f"Username: {config.AXIOM_USERNAME}")
        print(f"Is authenticated: {client.is_authenticated()}")
        
        if client.is_authenticated():
            print("✅ Đã authenticated!")
            return True
        
        # Step 1: Login để trigger OTP
        print("\n📡 Bước 1: Gửi request login...")
        b64_password = client.get_b64_password(config.AXIOM_PASSWORD)
        
        try:
            result1 = client.login_step1_try_servers(config.AXIOM_USERNAME, b64_password)
            print(f"Login step1 result: {result1}")
        except Exception as e:
            print(f"Login step1 error: {e}")
        
        # Step 2: Nhập OTP
        print("\n📱 Bước 2: Nhập OTP code...")
        print("💡 Check email/SMS để lấy OTP code")
        
        otp_code = input("Nhập OTP code: ").strip()
        
        if not otp_code:
            print("❌ Không có OTP code")
            return False
        
        # Step 3: Complete login với OTP
        print(f"\n🔑 Bước 3: Complete login với OTP: {otp_code}")
        
        try:
            result2 = client.login_step2(otp_code)
            print(f"Login step2 result: {result2}")
            
            if client.is_authenticated():
                print("🎉 Authentication thành công!")
                
                # Lấy auth token
                if hasattr(client, 'auth_manager'):
                    auth_manager = client.auth_manager
                    if hasattr(auth_manager, 'get_access_token'):
                        token = auth_manager.get_access_token()
                        print(f"🔑 Access Token: {token}")
                        
                        # Cập nhật config.json
                        import json
                        with open('config.json', 'r') as f:
                            config_data = json.load(f)
                        
                        config_data['axiom']['auth_token'] = token
                        
                        with open('config.json', 'w') as f:
                            json.dump(config_data, f, indent=2)
                        
                        print("✅ Đã lưu auth_token vào config.json")
                        
                        # Test các method
                        print("\n🧪 Test các method...")
                        try:
                            trending = client.get_trending_tokens()
                            print(f"Trending tokens: {len(trending) if trending else 0} tokens")
                        except Exception as e:
                            print(f"get_trending_tokens: {e}")
                        
                        return True
                    else:
                        print("⚠️ Không thể lấy access token")
                        return True
                else:
                    print("⚠️ Không có auth_manager")
                    return True
            else:
                print("❌ Authentication thất bại sau OTP")
                return False
                
        except Exception as e:
            print(f"❌ Lỗi login step2: {e}")
            return False
        
    except Exception as e:
        print(f"❌ Lỗi tổng thể: {e}")
        return False

if __name__ == "__main__":
    print("🔐 Axiom Trade Authentication với OTP")
    print("=" * 50)
    
    success = auth_with_otp()
    
    if success:
        print("\n🎉 Authentication thành công!")
        print("💡 Bây giờ bạn có thể chạy bot:")
        print("   python main.py")
    else:
        print("\n❌ Authentication thất bại")
        print("💡 Thử lại hoặc tạo account mới")
