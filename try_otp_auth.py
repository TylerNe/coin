"""
Thử authentication với OTP/2FA
"""
import logging
from axiomtradeapi import AxiomTradeClient
from config import config

logging.basicConfig(level=logging.INFO)

def try_otp_auth():
    """Thử authentication với OTP"""
    try:
        print("🔐 Thử authentication với OTP...")
        
        client = AxiomTradeClient(
            username=config.AXIOM_USERNAME,
            password=config.AXIOM_PASSWORD,
            auth_token=config.AXIOM_AUTH_TOKEN
        )
        
        # Method: login_step1_try_servers
        print("📡 Thử login_step1_try_servers...")
        b64_password = client.get_b64_password(config.AXIOM_PASSWORD)
        
        # Thử login_step1_try_servers
        result = client.login_step1_try_servers(config.AXIOM_USERNAME, b64_password)
        print(f"Login step1 result: {result}")
        
        # Nếu thành công, thử login_step2
        if result and hasattr(result, 'get') and result.get('success'):
            print("✅ Step 1 thành công! Thử step 2...")
            
            # Có thể cần OTP code từ user
            otp_code = input("Nhập OTP code từ email/SMS (nếu có): ").strip()
            if otp_code:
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
                            return True
        
        print("❌ Authentication thất bại")
        return False
        
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

if __name__ == "__main__":
    try_otp_auth()
