"""
Tạo account mới cho Axiom Trade
"""
import webbrowser
import json

def create_new_account():
    """Hướng dẫn tạo account mới"""
    print("🆕 TẠO ACCOUNT MỚI CHO AXIOM TRADE")
    print("=" * 50)
    
    print("📋 Hướng dẫn:")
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
    print("2. Chạy: python auth_with_otp.py")
    print("3. Nhập OTP code khi được yêu cầu")
    print("4. Chạy bot: python main.py")

def update_config():
    """Cập nhật config với credentials mới"""
    print("\n🔧 CẬP NHẬT CONFIG.JSON")
    print("=" * 30)
    
    email = input("Nhập email mới: ").strip()
    password = input("Nhập password mới: ").strip()
    
    if not email or not password:
        print("❌ Email và password không được để trống")
        return
    
    try:
        # Đọc config hiện tại
        with open('config.json', 'r') as f:
            config_data = json.load(f)
        
        # Cập nhật credentials
        config_data['axiom']['username'] = email
        config_data['axiom']['password'] = password
        config_data['axiom']['auth_token'] = ""  # Reset token
        
        # Lưu config
        with open('config.json', 'w') as f:
            json.dump(config_data, f, indent=2)
        
        print("✅ Đã cập nhật config.json")
        print(f"Email: {email}")
        print(f"Password: {'*' * len(password)}")
        
        print("\n🧪 Test authentication...")
        print("Chạy: python auth_with_otp.py")
        
    except Exception as e:
        print(f"❌ Lỗi cập nhật config: {e}")

def reset_password():
    """Hướng dẫn reset password"""
    print("\n🔄 RESET PASSWORD")
    print("=" * 20)
    
    print("1. Truy cập: https://axiom.trade")
    print("2. Nhấn 'Forgot Password'")
    print("3. Nhập email: tomvo360@gmail.com")
    print("4. Check email để reset password")
    print("5. Tạo password mới")
    print("6. Cập nhật config.json với password mới")

if __name__ == "__main__":
    print("🔐 AXIOM TRADE - GIẢI QUYẾT AUTHENTICATION")
    print("=" * 45)
    
    print("Chọn option:")
    print("1. Tạo account mới")
    print("2. Cập nhật config với credentials mới")
    print("3. Reset password cho tomvo360@gmail.com")
    print("4. Thoát")
    
    choice = input("\nNhập lựa chọn (1/2/3/4): ").strip()
    
    if choice == "1":
        create_new_account()
    elif choice == "2":
        update_config()
    elif choice == "3":
        reset_password()
    elif choice == "4":
        print("👋 Tạm biệt!")
    else:
        print("❌ Lựa chọn không hợp lệ")
