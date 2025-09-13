"""
Test password khác nhau và debug chi tiết
"""
import logging
from axiomtradeapi import AxiomTradeClient
from config import config

logging.basicConfig(level=logging.DEBUG)

def test_different_passwords():
    """Test với các password khác nhau"""
    print("🔍 TEST PASSWORD KHÁC NHAU")
    print("=" * 40)
    
    username = config.AXIOM_USERNAME
    print(f"Username: {username}")
    
    # Các password có thể thử
    passwords_to_try = [
        "TomVo0108!",  # Password hiện tại
        "TomVo0108",   # Không có dấu !
        "tomvo0108!",  # Chữ thường
        "tomvo0108",   # Chữ thường không dấu
        "TomVo0108!@", # Thêm ký tự
        "TomVo0108!@#", # Thêm ký tự
    ]
    
    for i, password in enumerate(passwords_to_try, 1):
        print(f"\n🔐 Test {i}: {password}")
        print("-" * 30)
        
        try:
            client = AxiomTradeClient(
                username=username,
                password=password,
                auth_token=""
            )
            
            # Test authentication
            b64_password = client.get_b64_password(password)
            print(f"B64 Password: {b64_password}")
            
            result = client.complete_login(username, b64_password)
            print(f"Login result: {result}")
            
            if client.is_authenticated():
                print("✅ AUTHENTICATION THÀNH CÔNG!")
                print(f"Password đúng: {password}")
                
                # Lấy auth token
                if hasattr(client, 'auth_manager'):
                    auth_manager = client.auth_manager
                    if hasattr(auth_manager, 'get_access_token'):
                        token = auth_manager.get_access_token()
                        print(f"Auth Token: {token}")
                        
                        # Cập nhật config
                        import json
                        with open('config.json', 'r') as f:
                            config_data = json.load(f)
                        
                        config_data['axiom']['password'] = password
                        config_data['axiom']['auth_token'] = token
                        
                        with open('config.json', 'w') as f:
                            json.dump(config_data, f, indent=2)
                        
                        print("✅ Đã cập nhật config.json")
                        return True
                
                return True
            else:
                print("❌ Authentication thất bại")
                
        except Exception as e:
            print(f"❌ Lỗi: {e}")
    
    print("\n❌ Tất cả password đều thất bại")
    return False

def manual_password_test():
    """Test password thủ công"""
    print("\n🔧 TEST PASSWORD THỦ CÔNG")
    print("=" * 30)
    
    username = config.AXIOM_USERNAME
    print(f"Username: {username}")
    
    while True:
        password = input("Nhập password (hoặc 'quit' để thoát): ").strip()
        
        if password.lower() == 'quit':
            break
        
        if not password:
            print("❌ Password không được để trống")
            continue
        
        try:
            print(f"Testing password: {password}")
            
            client = AxiomTradeClient(
                username=username,
                password=password,
                auth_token=""
            )
            
            b64_password = client.get_b64_password(password)
            result = client.complete_login(username, b64_password)
            
            if client.is_authenticated():
                print("🎉 AUTHENTICATION THÀNH CÔNG!")
                print(f"Password đúng: {password}")
                
                # Lấy auth token
                if hasattr(client, 'auth_manager'):
                    auth_manager = client.auth_manager
                    if hasattr(auth_manager, 'get_access_token'):
                        token = auth_manager.get_access_token()
                        print(f"Auth Token: {token}")
                        
                        # Cập nhật config
                        import json
                        with open('config.json', 'r') as f:
                            config_data = json.load(f)
                        
                        config_data['axiom']['password'] = password
                        config_data['axiom']['auth_token'] = token
                        
                        with open('config.json', 'w') as f:
                            json.dump(config_data, f, indent=2)
                        
                        print("✅ Đã cập nhật config.json")
                        return True
                
                return True
            else:
                print("❌ Authentication thất bại")
                
        except Exception as e:
            print(f"❌ Lỗi: {e}")

if __name__ == "__main__":
    print("🔐 AXIOM PASSWORD TESTER")
    print("=" * 30)
    
    print("Chọn option:")
    print("1. Test các password có thể")
    print("2. Test password thủ công")
    print("3. Thoát")
    
    choice = input("Nhập lựa chọn (1/2/3): ").strip()
    
    if choice == "1":
        test_different_passwords()
    elif choice == "2":
        manual_password_test()
    elif choice == "3":
        print("👋 Tạm biệt!")
    else:
        print("❌ Lựa chọn không hợp lệ")
