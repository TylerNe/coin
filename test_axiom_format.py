"""
Test với AxiomTradeClient B64 và các format khác
"""
import base64
import requests
import json
from axiomtradeapi import AxiomTradeClient
from config import config

def test_axiom_b64_format():
    """Test với AxiomTradeClient B64 format"""
    print("🔍 TEST AXIOMTRADECLIENT B64 FORMAT")
    print("=" * 45)
    
    email = config.AXIOM_USERNAME
    password = config.AXIOM_PASSWORD
    
    # Lấy B64 từ AxiomTradeClient
    client = AxiomTradeClient(username=email, password=password)
    axiom_b64 = client.get_b64_password(password)
    
    print(f"Email: {email}")
    print(f"Password: {password}")
    print(f"Axiom B64: {axiom_b64}")
    
    # Test các format khác nhau
    test_cases = [
        {
            "name": "AxiomTradeClient B64",
            "payload": {"email": email, "b64Password": axiom_b64}
        },
        {
            "name": "Standard B64",
            "payload": {"email": email, "b64Password": base64.b64encode(f"{email}:{password}".encode("utf-8")).decode()}
        },
        {
            "name": "Plain password",
            "payload": {"email": email, "password": password}
        },
        {
            "name": "Username field",
            "payload": {"username": email, "password": password}
        },
        {
            "name": "Username + B64",
            "payload": {"username": email, "b64Password": axiom_b64}
        }
    ]
    
    for test_case in test_cases:
        print(f"\n🧪 Test: {test_case['name']}")
        print(f"Payload: {test_case['payload']}")
        
        try:
            response = requests.post(
                "https://api6.axiom.trade/login-password-v2",
                json=test_case['payload'],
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
    
    return False

def test_different_servers():
    """Test với các server khác nhau"""
    print(f"\n🌐 TEST CÁC SERVER KHÁC NHAU")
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
        "https://api3.axiom.trade",
        "https://api2.axiom.trade",
        "https://api1.axiom.trade"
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
            if response.status_code not in [404, 502]:
                print(f"Response: {response.text[:100]}...")
            
        except Exception as e:
            print(f"Error: {e}")

def test_with_different_credentials():
    """Test với credentials khác nhau"""
    print(f"\n🔐 TEST VỚI CREDENTIALS KHÁC NHAU")
    print("=" * 40)
    
    # Test với email khác nhau
    test_emails = [
        "tomvo360@gmail.com",
        "tomvo360@yahoo.com", 
        "tomvo360@hotmail.com",
        "test@example.com"
    ]
    
    password = config.AXIOM_PASSWORD
    
    for email in test_emails:
        print(f"\n📧 Testing email: {email}")
        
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
                timeout=5
            )
            
            print(f"Status: {response.status_code}")
            print(f"Response: {response.text}")
            
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    print("🔍 AXIOM AUTHENTICATION FORMAT TESTER")
    print("=" * 45)
    
    print("Chọn option:")
    print("1. Test AxiomTradeClient B64 format")
    print("2. Test các server khác nhau")
    print("3. Test với credentials khác nhau")
    print("4. Tất cả")
    
    choice = input("Nhập lựa chọn (1/2/3/4): ").strip()
    
    if choice == "1":
        test_axiom_b64_format()
    elif choice == "2":
        test_different_servers()
    elif choice == "3":
        test_with_different_credentials()
    elif choice == "4":
        test_axiom_b64_format()
        test_different_servers()
        test_with_different_credentials()
    else:
        print("❌ Lựa chọn không hợp lệ")
