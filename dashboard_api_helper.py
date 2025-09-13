"""
Hướng dẫn tìm API settings trong dashboard
"""
import webbrowser

def find_api_settings():
    """Hướng dẫn tìm API settings"""
    print("🔍 TÌM API SETTINGS TRONG DASHBOARD")
    print("=" * 40)
    
    print("📋 Hướng dẫn:")
    print("1. Trong dashboard Axiom, tìm các mục sau:")
    print("   - 'API Settings' hoặc 'API Keys'")
    print("   - 'Developer Settings'")
    print("   - 'Advanced Settings'")
    print("   - 'Account Settings' > 'API'")
    print("   - 'Security' > 'API Keys'")
    
    print("\n2. Tìm các thông tin:")
    print("   - API Key/Token")
    print("   - API Secret")
    print("   - API Endpoint URL")
    print("   - Authentication method")
    
    print("\n3. Nếu không tìm thấy:")
    print("   - Check 'Help' hoặc 'Documentation'")
    print("   - Contact support")
    print("   - Check email từ Axiom")
    
    print("\n🌐 Mở dashboard...")
    try:
        webbrowser.open("https://axiom.trade")
        print("✅ Đã mở https://axiom.trade")
    except:
        print("❌ Không thể mở trình duyệt")
        print("💡 Vui lòng truy cập thủ công: https://axiom.trade")

def test_with_api_key():
    """Test với API key nếu có"""
    print("\n🔑 TEST VỚI API KEY")
    print("=" * 20)
    
    api_key = input("Nhập API Key (nếu có): ").strip()
    
    if not api_key:
        print("❌ Không có API Key")
        return False
    
    try:
        import requests
        
        # Test với API key
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }
        
        # Test các endpoint có thể
        endpoints = [
            "https://api6.axiom.trade/user/profile",
            "https://api6.axiom.trade/auth/verify",
            "https://api6.axiom.trade/api/user",
            "https://api6.axiom.trade/me"
        ]
        
        for endpoint in endpoints:
            print(f"\n🔗 Testing: {endpoint}")
            
            try:
                response = requests.get(endpoint, headers=headers, timeout=5)
                print(f"Status: {response.status_code}")
                print(f"Response: {response.text[:200]}...")
                
                if response.status_code == 200:
                    print("🎉 SUCCESS!")
                    return True
                    
            except Exception as e:
                print(f"Error: {e}")
        
        return False
        
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

def wait_and_retry():
    """Đợi và thử lại"""
    print("\n⏰ ĐỢI VÀ THỬ LẠI")
    print("=" * 20)
    
    print("Rate limit thường hết sau 30-60 phút")
    print("Hoặc bạn có thể:")
    print("1. Dùng VPN để đổi IP")
    print("2. Dùng mobile data")
    print("3. Đợi và thử lại")
    
    wait_time = input("Nhập số phút muốn đợi (hoặc Enter để thoát): ").strip()
    
    if wait_time.isdigit():
        minutes = int(wait_time)
        print(f"⏰ Đợi {minutes} phút...")
        
        import time
        for i in range(minutes):
            print(f"⏰ Còn {minutes - i} phút...")
            time.sleep(60)
        
        print("🔄 Thử lại authentication...")
        
        # Test lại
        try:
            from config import config
            from axiomtradeapi import AxiomTradeClient
            import requests
            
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
    print("🔐 AXIOM DASHBOARD API HELPER")
    print("=" * 30)
    
    print("Chọn option:")
    print("1. Hướng dẫn tìm API settings")
    print("2. Test với API key")
    print("3. Đợi và thử lại")
    print("4. Thoát")
    
    choice = input("Nhập lựa chọn (1/2/3/4): ").strip()
    
    if choice == "1":
        find_api_settings()
    elif choice == "2":
        test_with_api_key()
    elif choice == "3":
        wait_and_retry()
    elif choice == "4":
        print("👋 Tạm biệt!")
    else:
        print("❌ Lựa chọn không hợp lệ")
