"""
Test với account hiện tại - các cách khác nhau
"""
import time
import requests
import base64
from axiomtradeapi import AxiomTradeClient
from config import config

def test_with_delay():
    """Test với delay để tránh rate limit"""
    print("⏰ TEST VỚI DELAY")
    print("=" * 20)
    
    email = config.AXIOM_USERNAME
    password = config.AXIOM_PASSWORD
    
    print(f"Email: {email}")
    print(f"Password: {'*' * len(password)}")
    
    # Đợi 30 giây trước khi test
    print("⏰ Đợi 30 giây để tránh rate limit...")
    time.sleep(30)
    
    try:
        client = AxiomTradeClient(username=email, password=password)
        axiom_b64 = client.get_b64_password(password)
        
        print(f"Axiom B64: {axiom_b64}")
        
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
            return True
        else:
            print("❌ Vẫn bị lỗi")
            return False
            
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

def test_different_servers():
    """Test với các server khác nhau"""
    print("\n🌐 TEST CÁC SERVER KHÁC NHAU")
    print("=" * 35)
    
    email = config.AXIOM_USERNAME
    password = config.AXIOM_PASSWORD
    
    client = AxiomTradeClient(username=email, password=password)
    axiom_b64 = client.get_b64_password(password)
    
    servers = [
        "https://api6.axiom.trade",
        "https://api.axiom.trade",
        "https://api5.axiom.trade",
        "https://api4.axiom.trade",
        "https://api3.axiom.trade"
    ]
    
    for server in servers:
        endpoint = f"{server}/login-password-v2"
        print(f"\n🔗 Testing: {endpoint}")
        
        try:
            payload = {"email": email, "b64Password": axiom_b64}
            
            response = requests.post(
                endpoint,
                json=payload,
                headers={
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                },
                timeout=5
            )
            
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                print("🎉 SUCCESS!")
                return True
            elif response.status_code not in [404, 502]:
                print(f"Response: {response.text}")
            
        except Exception as e:
            print(f"Error: {e}")
        
        # Đợi 5 giây giữa các request
        time.sleep(5)
    
    return False

def test_with_different_headers():
    """Test với các headers khác nhau"""
    print("\n📋 TEST VỚI CÁC HEADERS KHÁC NHAU")
    print("=" * 40)
    
    email = config.AXIOM_USERNAME
    password = config.AXIOM_PASSWORD
    
    client = AxiomTradeClient(username=email, password=password)
    axiom_b64 = client.get_b64_password(password)
    
    headers_list = [
        {
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        {
            "Content-Type": "application/json",
            "Accept": "*/*"
        },
        {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        },
        {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "X-Requested-With": "XMLHttpRequest"
        }
    ]
    
    for i, headers in enumerate(headers_list, 1):
        print(f"\n🧪 Test {i}: Headers {headers}")
        
        try:
            payload = {"email": email, "b64Password": axiom_b64}
            
            response = requests.post(
                "https://api6.axiom.trade/login-password-v2",
                json=payload,
                headers=headers,
                timeout=10
            )
            
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            
            if response.status_code == 200:
                print("🎉 SUCCESS!")
                return True
                
        except Exception as e:
            print(f"Error: {e}")
        
        # Đợi 10 giây giữa các test
        time.sleep(10)
    
    return False

def test_password_variations():
    """Test với các biến thể password"""
    print("\n🔐 TEST VỚI CÁC BIẾN THỂ PASSWORD")
    print("=" * 40)
    
    email = config.AXIOM_USERNAME
    base_password = config.AXIOM_PASSWORD
    
    # Các biến thể password có thể
    password_variations = [
        base_password,
        base_password + "!",
        base_password + "@",
        base_password + "1",
        base_password + "123",
        base_password.upper(),
        base_password.lower(),
        base_password.capitalize()
    ]
    
    for i, password in enumerate(password_variations, 1):
        print(f"\n🧪 Test {i}: Password '{password}'")
        
        try:
            client = AxiomTradeClient(username=email, password=password)
            axiom_b64 = client.get_b64_password(password)
            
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
                print("🎉 SUCCESS!")
                return True
                
        except Exception as e:
            print(f"Error: {e}")
        
        # Đợi 15 giây giữa các test
        time.sleep(15)
    
    return False

if __name__ == "__main__":
    print("🔐 AXIOM ACCOUNT TESTER")
    print("=" * 25)
    
    print("Chọn option:")
    print("1. Test với delay")
    print("2. Test các server khác nhau")
    print("3. Test với headers khác nhau")
    print("4. Test với biến thể password")
    print("5. Tất cả")
    
    choice = input("Nhập lựa chọn (1/2/3/4/5): ").strip()
    
    if choice == "1":
        test_with_delay()
    elif choice == "2":
        test_different_servers()
    elif choice == "3":
        test_with_different_headers()
    elif choice == "4":
        test_password_variations()
    elif choice == "5":
        test_with_delay()
        test_different_servers()
        test_with_different_headers()
        test_password_variations()
    else:
        print("❌ Lựa chọn không hợp lệ")
