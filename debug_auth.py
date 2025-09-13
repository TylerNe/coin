"""
Debug Axiom Authentication Process
"""
import logging
from axiomtradeapi import AxiomTradeClient
from config import config

# Setup logging để xem chi tiết
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

def debug_auth():
    """Debug authentication process"""
    try:
        print("🔍 Debug Axiom Authentication...")
        print(f"Username: {config.AXIOM_USERNAME}")
        print(f"Password: {'*' * len(config.AXIOM_PASSWORD) if config.AXIOM_PASSWORD else 'None'}")
        
        # Khởi tạo client
        client = AxiomTradeClient(
            username=config.AXIOM_USERNAME,
            password=config.AXIOM_PASSWORD,
            auth_token=config.AXIOM_AUTH_TOKEN
        )
        
        print(f"Client initialized: {client}")
        print(f"Is authenticated: {client.is_authenticated()}")
        
        # Thử các method authentication khác nhau
        print("\n🔐 Thử các method authentication...")
        
        # Method 1: complete_login
        try:
            print("Method 1: complete_login")
            b64_password = client.get_b64_password(config.AXIOM_PASSWORD)
            print(f"B64 Password: {b64_password}")
            
            result = client.complete_login(config.AXIOM_USERNAME, b64_password)
            print(f"Login result: {result}")
            
            if client.is_authenticated():
                print("✅ Authentication thành công!")
                # Lấy auth token nếu có
                if hasattr(client, 'get_auth_token'):
                    token = client.get_auth_token()
                    print(f"Auth Token: {token}")
                return True
                
        except Exception as e:
            print(f"❌ Method 1 failed: {e}")
        
        # Method 2: login_step1
        try:
            print("\nMethod 2: login_step1")
            result1 = client.login_step1(config.AXIOM_USERNAME)
            print(f"Login step 1 result: {result1}")
            
            if hasattr(client, 'login_step2'):
                result2 = client.login_step2(config.AXIOM_PASSWORD)
                print(f"Login step 2 result: {result2}")
                
        except Exception as e:
            print(f"❌ Method 2 failed: {e}")
        
        # Method 3: refresh_access_token_direct
        try:
            print("\nMethod 3: refresh_access_token_direct")
            if hasattr(client, 'refresh_access_token_direct'):
                result = client.refresh_access_token_direct()
                print(f"Refresh token result: {result}")
                
        except Exception as e:
            print(f"❌ Method 3 failed: {e}")
        
        # Kiểm tra các thuộc tính của client
        print(f"\n🔍 Client attributes:")
        attrs = [attr for attr in dir(client) if not attr.startswith('_')]
        for attr in attrs:
            try:
                value = getattr(client, attr)
                if callable(value):
                    print(f"  {attr}: method")
                else:
                    print(f"  {attr}: {value}")
            except:
                print(f"  {attr}: <unable to access>")
        
        return False
        
    except Exception as e:
        print(f"❌ Lỗi tổng thể: {e}")
        return False

if __name__ == "__main__":
    debug_auth()
