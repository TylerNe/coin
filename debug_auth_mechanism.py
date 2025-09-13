"""
Debug authentication mechanism theo hướng dẫn chi tiết
"""
import base64
import binascii
import requests
import json
from axiomtradeapi import AxiomTradeClient
from config import config

def debug_auth_mechanism():
    """Debug cơ chế authentication"""
    print("🔍 DEBUG AUTHENTICATION MECHANISM")
    print("=" * 50)
    
    email = config.AXIOM_USERNAME
    password = config.AXIOM_PASSWORD
    
    print(f"Email: {email}")
    print(f"Password: {password}")
    print(f"Password length: {len(password)}")
    
    # 1. Kiểm tra ký tự ẩn
    print(f"\n🔍 Password hex: {password.encode('utf-8').hex()}")
    print(f"Email:password hex: {f'{email}:{password}'.encode('utf-8').hex()}")
    
    # 2. Test Base64 chuẩn cho Basic Auth
    print(f"\n🔐 BASIC AUTH BASE64:")
    raw_basic = f"{email}:{password}".encode("utf-8")
    b64_basic = base64.b64encode(raw_basic).decode()
    print(f"Raw: {raw_basic}")
    print(f"B64: {b64_basic}")
    
    # Giải mã để kiểm tra
    try:
        decoded = base64.b64decode(b64_basic).decode('utf-8')
        print(f"Decoded: {decoded}")
        print(f"Matches: {decoded == f'{email}:{password}'}")
    except Exception as e:
        print(f"Decode error: {e}")
    
    # 3. So sánh với AxiomTradeClient
    print(f"\n🔍 AXIOMTRADECLIENT BASE64:")
    try:
        client = AxiomTradeClient(username=email, password=password)
        axiom_b64 = client.get_b64_password(password)
        print(f"Axiom B64: {axiom_b64}")
        
        # Giải mã Axiom B64
        try:
            axiom_decoded = base64.b64decode(axiom_b64).decode('utf-8')
            print(f"Axiom Decoded: {axiom_decoded}")
        except Exception as e:
            print(f"Axiom decode error: {e}")
            # Có thể là binary data
            try:
                axiom_raw = base64.b64decode(axiom_b64)
                print(f"Axiom Raw hex: {axiom_raw.hex()}")
            except Exception as e2:
                print(f"Axiom raw decode error: {e2}")
                
    except Exception as e:
        print(f"AxiomTradeClient error: {e}")
    
    # 4. Test với requests trực tiếp
    print(f"\n🌐 TEST VỚI REQUESTS TRỰC TIẾP:")
    
    # Test Basic Auth
    print("Test 1: Basic Auth")
    try:
        headers = {
            "Authorization": f"Basic {b64_basic}",
            "Accept": "application/json",
            "Content-Type": "application/json"
        }
        
        # Thử endpoint login
        response = requests.post(
            "https://api6.axiom.trade/login-password-v2",
            headers=headers,
            timeout=10
        )
        
        print(f"Status: {response.status_code}")
        print(f"Headers: {dict(response.headers)}")
        print(f"Response: {response.text}")
        
    except Exception as e:
        print(f"Basic Auth error: {e}")
    
    # Test JSON body
    print("\nTest 2: JSON Body")
    try:
        payload = {
            "email": email,
            "password": password
        }
        
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        response = requests.post(
            "https://api6.axiom.trade/login-password-v2",
            json=payload,
            headers=headers,
            timeout=10
        )
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
    except Exception as e:
        print(f"JSON Body error: {e}")
    
    # Test với b64Password trong JSON
    print("\nTest 3: JSON với b64Password")
    try:
        payload = {
            "email": email,
            "b64Password": b64_basic
        }
        
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        response = requests.post(
            "https://api6.axiom.trade/login-password-v2",
            json=payload,
            headers=headers,
            timeout=10
        )
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
        
    except Exception as e:
        print(f"b64Password JSON error: {e}")

def test_different_endpoints():
    """Test các endpoint khác nhau"""
    print(f"\n🌐 TEST CÁC ENDPOINT KHÁC NHAU")
    print("=" * 40)
    
    email = config.AXIOM_USERNAME
    password = config.AXIOM_PASSWORD
    b64_basic = base64.b64encode(f"{email}:{password}".encode("utf-8")).decode()
    
    endpoints = [
        "https://api6.axiom.trade/login-password-v2",
        "https://api6.axiom.trade/login",
        "https://api6.axiom.trade/auth/login",
        "https://api6.axiom.trade/api/login",
        "https://api.axiom.trade/login-password-v2",
        "https://api.axiom.trade/login"
    ]
    
    for endpoint in endpoints:
        print(f"\n🔗 Testing: {endpoint}")
        try:
            # Test với JSON body
            payload = {
                "email": email,
                "password": password
            }
            
            response = requests.post(
                endpoint,
                json=payload,
                headers={
                    "Content-Type": "application/json",
                    "Accept": "application/json"
                },
                timeout=5
            )
            
            print(f"  Status: {response.status_code}")
            if response.status_code != 404:
                print(f"  Response: {response.text[:200]}...")
            
        except Exception as e:
            print(f"  Error: {e}")

if __name__ == "__main__":
    print("🔍 AXIOM AUTHENTICATION DEBUGGER")
    print("=" * 40)
    
    print("Chọn option:")
    print("1. Debug authentication mechanism")
    print("2. Test các endpoint khác nhau")
    print("3. Cả hai")
    
    choice = input("Nhập lựa chọn (1/2/3): ").strip()
    
    if choice == "1":
        debug_auth_mechanism()
    elif choice == "2":
        test_different_endpoints()
    elif choice == "3":
        debug_auth_mechanism()
        test_different_endpoints()
    else:
        print("❌ Lựa chọn không hợp lệ")
