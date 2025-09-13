"""
Debug B64 Password encoding
"""
import base64
import logging
from axiomtradeapi import AxiomTradeClient
from config import config

logging.basicConfig(level=logging.DEBUG)

def debug_b64_password():
    """Debug cách encode password"""
    print("🔍 DEBUG B64 PASSWORD ENCODING")
    print("=" * 40)
    
    username = config.AXIOM_USERNAME
    password = config.AXIOM_PASSWORD
    
    print(f"Username: {username}")
    print(f"Password: {password}")
    
    # Test các cách encode khác nhau
    print("\n🔐 Test các cách encode password:")
    
    # Method 1: AxiomTradeClient.get_b64_password()
    try:
        client = AxiomTradeClient(username=username, password=password)
        b64_from_client = client.get_b64_password(password)
        print(f"1. AxiomTradeClient.get_b64_password(): {b64_from_client}")
    except Exception as e:
        print(f"1. AxiomTradeClient.get_b64_password() failed: {e}")
    
    # Method 2: Standard base64.b64encode()
    try:
        b64_standard = base64.b64encode(password.encode('utf-8')).decode('utf-8')
        print(f"2. base64.b64encode(): {b64_standard}")
    except Exception as e:
        print(f"2. base64.b64encode() failed: {e}")
    
    # Method 3: base64.b64encode() với different encoding
    try:
        b64_latin1 = base64.b64encode(password.encode('latin-1')).decode('utf-8')
        print(f"3. base64.b64encode(latin-1): {b64_latin1}")
    except Exception as e:
        print(f"3. base64.b64encode(latin-1) failed: {e}")
    
    # Method 4: base64.b64encode() với ascii
    try:
        b64_ascii = base64.b64encode(password.encode('ascii')).decode('utf-8')
        print(f"4. base64.b64encode(ascii): {b64_ascii}")
    except Exception as e:
        print(f"4. base64.b64encode(ascii) failed: {e}")
    
    # Method 5: Manual encoding
    try:
        # Thử encode như AxiomTradeClient có thể làm
        password_bytes = password.encode('utf-8')
        b64_manual = base64.b64encode(password_bytes).decode('ascii')
        print(f"5. Manual encoding: {b64_manual}")
    except Exception as e:
        print(f"5. Manual encoding failed: {e}")
    
    # Test với các password khác nhau
    print("\n🧪 Test với các password khác nhau:")
    test_passwords = [
        "TomVo0108!",
        "TomVo0108",
        "tomvo0108!",
        "tomvo0108",
        "test123",
        "password123"
    ]
    
    for pwd in test_passwords:
        try:
            client = AxiomTradeClient(username=username, password=pwd)
            b64 = client.get_b64_password(pwd)
            print(f"Password '{pwd}' -> B64: {b64}")
        except Exception as e:
            print(f"Password '{pwd}' -> Error: {e}")

def test_different_encodings():
    """Test authentication với các encoding khác nhau"""
    print("\n🔐 TEST AUTHENTICATION VỚI CÁC ENCODING KHÁC NHAU")
    print("=" * 55)
    
    username = config.AXIOM_USERNAME
    password = config.AXIOM_PASSWORD
    
    # Test với AxiomTradeClient.get_b64_password()
    try:
        print("Test 1: AxiomTradeClient.get_b64_password()")
        client = AxiomTradeClient(
            username=username,
            password=password,
            auth_token=""
        )
        
        b64_password = client.get_b64_password(password)
        print(f"B64 Password: {b64_password}")
        
        result = client.complete_login(username, b64_password)
        print(f"Login result: {result}")
        
        if client.is_authenticated():
            print("✅ Authentication thành công!")
            return True
        else:
            print("❌ Authentication thất bại")
            
    except Exception as e:
        print(f"❌ Lỗi: {e}")
    
    # Test với manual base64 encoding
    try:
        print("\nTest 2: Manual base64 encoding")
        import base64
        
        b64_password = base64.b64encode(password.encode('utf-8')).decode('utf-8')
        print(f"Manual B64 Password: {b64_password}")
        
        client = AxiomTradeClient(
            username=username,
            password=password,
            auth_token=""
        )
        
        result = client.complete_login(username, b64_password)
        print(f"Login result: {result}")
        
        if client.is_authenticated():
            print("✅ Authentication thành công với manual encoding!")
            return True
        else:
            print("❌ Authentication thất bại với manual encoding")
            
    except Exception as e:
        print(f"❌ Lỗi manual encoding: {e}")
    
    return False

if __name__ == "__main__":
    print("🔍 AXIOM PASSWORD ENCODING DEBUGGER")
    print("=" * 40)
    
    print("Chọn option:")
    print("1. Debug B64 password encoding")
    print("2. Test authentication với các encoding khác nhau")
    print("3. Cả hai")
    
    choice = input("Nhập lựa chọn (1/2/3): ").strip()
    
    if choice == "1":
        debug_b64_password()
    elif choice == "2":
        test_different_encodings()
    elif choice == "3":
        debug_b64_password()
        test_different_encodings()
    else:
        print("❌ Lựa chọn không hợp lệ")
