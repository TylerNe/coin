"""
Test chi tiết với credentials đã reset
"""
import base64
import requests
import json
from axiomtradeapi import AxiomTradeClient

def test_reset_credentials():
    """Test với credentials đã reset"""
    print("🔐 TEST CREDENTIALS ĐÃ RESET")
    print("=" * 35)
    
    email = "tomvo360@gmail.com"
    password = "TomVo0108"
    
    print(f"Email: '{email}'")
    print(f"Password: '{password}'")
    print(f"Email length: {len(email)}")
    print(f"Password length: {len(password)}")
    print(f"Email hex: {email.encode('utf-8').hex()}")
    print(f"Password hex: {password.encode('utf-8').hex()}")
    
    # Test 1: AxiomTradeClient
    print(f"\n🧪 Test 1: AxiomTradeClient")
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
            print("🎉 SUCCESS!")
            return True
            
    except Exception as e:
        print(f"Error: {e}")
    
    # Test 2: Standard B64
    print(f"\n🧪 Test 2: Standard B64")
    try:
        standard_b64 = base64.b64encode(f"{email}:{password}".encode("utf-8")).decode()
        print(f"Standard B64: {standard_b64}")
        
        payload = {"email": email, "b64Password": standard_b64}
        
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
    
    # Test 3: Plain password
    print(f"\n🧪 Test 3: Plain password")
    try:
        payload = {"email": email, "password": password}
        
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
    
    # Test 4: Different servers
    print(f"\n🧪 Test 4: Different servers")
    servers = [
        "https://api6.axiom.trade",
        "https://api.axiom.trade",
        "https://api5.axiom.trade"
    ]
    
    for server in servers:
        endpoint = f"{server}/login-password-v2"
        print(f"\nTesting: {endpoint}")
        
        try:
            client = AxiomTradeClient(username=email, password=password)
            axiom_b64 = client.get_b64_password(password)
            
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
    
    return False

def test_password_variations():
    """Test với các biến thể password"""
    print(f"\n🔐 TEST PASSWORD VARIATIONS")
    print("=" * 30)
    
    email = "tomvo360@gmail.com"
    base_password = "TomVo0108"
    
    # Các biến thể có thể
    variations = [
        base_password,
        base_password.strip(),
        base_password + " ",
        " " + base_password,
        base_password + "\n",
        base_password + "\r",
        base_password.replace("o", "0"),
        base_password.replace("O", "0"),
        base_password.replace("l", "1"),
        base_password.replace("I", "1")
    ]
    
    for i, pwd in enumerate(variations, 1):
        print(f"\n🧪 Test {i}: Password '{pwd}' (len: {len(pwd)})")
        print(f"Hex: {pwd.encode('utf-8').hex()}")
        
        try:
            client = AxiomTradeClient(username=email, password=pwd)
            axiom_b64 = client.get_b64_password(pwd)
            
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
            
            if response.status_code == 200:
                print("🎉 SUCCESS!")
                return True
                
        except Exception as e:
            print(f"Error: {e}")
    
    return False

if __name__ == "__main__":
    print("🔐 AXIOM RESET CREDENTIALS TESTER")
    print("=" * 40)
    
    print("Chọn option:")
    print("1. Test credentials đã reset")
    print("2. Test password variations")
    print("3. Cả hai")
    
    choice = input("Nhập lựa chọn (1/2/3): ").strip()
    
    if choice == "1":
        test_reset_credentials()
    elif choice == "2":
        test_password_variations()
    elif choice == "3":
        test_reset_credentials()
        test_password_variations()
    else:
        print("❌ Lựa chọn không hợp lệ")
