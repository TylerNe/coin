"""
Tạo account mới và test authentication
"""
import webbrowser
import json
import time
import requests
import base64
from axiomtradeapi import AxiomTradeClient

def create_new_account_guide():
    """Hướng dẫn tạo account mới"""
    print("🆕 HƯỚNG DẪN TẠO ACCOUNT MỚI")
    print("=" * 35)
    
    print("📋 Bước 1: Tạo account mới")
    print("1. Truy cập: https://axiom.trade")
    print("2. Nhấn 'Sign Up' hoặc 'Register'")
    print("3. Điền thông tin:")
    print("   - Email: your_new_email@example.com")
    print("   - Password: your_strong_password")
    print("   - Confirm password")
    print("4. Verify email (nếu cần)")
    print("5. Đăng nhập để test")
    
    print("\n🌐 Mở trình duyệt...")
    try:
        webbrowser.open("https://axiom.trade")
        print("✅ Đã mở https://axiom.trade")
    except:
        print("❌ Không thể mở trình duyệt")
        print("💡 Vui lòng truy cập thủ công: https://axiom.trade")
    
    print("\n📝 SAU KHI TẠO ACCOUNT:")
    print("1. Cập nhật config.json với email/password mới")
    print("2. Chạy: python test_new_account.py")
    print("3. Nếu thành công, chạy bot: python main.py")

def test_new_account():
    """Test với account mới"""
    print("\n🔐 TEST VỚI ACCOUNT MỚI")
    print("=" * 30)
    
    email = input("Nhập email mới: ").strip()
    password = input("Nhập password mới: ").strip()
    
    if not email or not password:
        print("❌ Email và password không được để trống")
        return False
    
    print(f"\n🧪 Testing với:")
    print(f"Email: {email}")
    print(f"Password: {'*' * len(password)}")
    
    try:
        # Test với AxiomTradeClient
        print("\n1. Test với AxiomTradeClient...")
        client = AxiomTradeClient(username=email, password=password)
        axiom_b64 = client.get_b64_password(password)
        
        print(f"Axiom B64: {axiom_b64}")
        
        # Test authentication
        payload = {"email": email, "b64Password": axiom_b64}
        
        response = requests.post(
            "https://api6.axiom.trade/login-password-v2",
            json=payload,
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json"
            },
            timeout=10
        )
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            print("🎉 AUTHENTICATION THÀNH CÔNG!")
            
            # Cập nhật config
            with open('config.json', 'r') as f:
                config_data = json.load(f)
            
            config_data['axiom']['username'] = email
            config_data['axiom']['password'] = password
            
            with open('config.json', 'w') as f:
                json.dump(config_data, f, indent=2)
            
            print("✅ Đã cập nhật config.json")
            return True
        else:
            print("❌ Authentication thất bại")
            return False
            
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

def wait_and_retry():
    """Đợi và thử lại sau rate limit"""
    print("\n⏰ ĐỢI VÀ THỬ LẠI SAU RATE LIMIT")
    print("=" * 40)
    
    print("Rate limit thường hết sau 15-30 phút")
    print("Hoặc bạn có thể:")
    print("1. Dùng VPN để đổi IP")
    print("2. Dùng mobile data")
    print("3. Đợi và thử lại sau")
    
    wait_time = input("Nhập số phút muốn đợi (hoặc Enter để thoát): ").strip()
    
    if wait_time.isdigit():
        minutes = int(wait_time)
        print(f"⏰ Đợi {minutes} phút...")
        
        for i in range(minutes):
            print(f"⏰ Còn {minutes - i} phút...")
            time.sleep(60)
        
        print("🔄 Thử lại authentication...")
        
        # Test lại
        try:
            from config import config
            client = AxiomTradeClient(
                username=config.AXIOM_USERNAME,
                password=config.AXIOM_PASSWORD
            )
            
            axiom_b64 = client.get_b64_password(config.AXIOM_PASSWORD)
            payload = {"email": config.AXIOM_USERNAME, "b64Password": axiom_b64}
            
            response = requests.post(
                "https://api6.axiom.trade/login-password-v2",
                json=payload,
                headers={
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                },
                timeout=10
            )
            
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code == 200:
                print("🎉 AUTHENTICATION THÀNH CÔNG!")
                return True
            else:
                print("❌ Vẫn bị lỗi")
                return False
                
        except Exception as e:
            print(f"❌ Lỗi: {e}")
            return False
    else:
        print("👋 Tạm biệt!")
        return False

if __name__ == "__main__":
    print("🔐 AXIOM ACCOUNT MANAGER")
    print("=" * 25)
    
    print("Chọn option:")
    print("1. Hướng dẫn tạo account mới")
    print("2. Test với account mới")
    print("3. Đợi và thử lại sau rate limit")
    print("4. Thoát")
    
    choice = input("Nhập lựa chọn (1/2/3/4): ").strip()
    
    if choice == "1":
        create_new_account_guide()
    elif choice == "2":
        test_new_account()
    elif choice == "3":
        wait_and_retry()
    elif choice == "4":
        print("👋 Tạm biệt!")
    else:
        print("❌ Lựa chọn không hợp lệ")
