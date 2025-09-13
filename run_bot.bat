@echo off
chcp 65001 >nul
title Axiom Sniper Bot

echo.
echo ========================================
echo    AXIOM SNIPER BOT
echo ========================================
echo.

REM Kiểm tra Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python không được cài đặt hoặc không có trong PATH
    echo Vui lòng cài đặt Python từ https://python.org
    pause
    exit /b 1
)

REM Kiểm tra file .env
if not exist .env (
    echo ⚠️  File .env không tồn tại!
    echo Vui lòng tạo file .env với thông tin cấu hình
    echo.
    echo Ví dụ:
    echo WALLET_PRIVATE_KEY=your_private_key
    echo WALLET_ADDRESS=your_wallet_address
    echo AXIOM_USERNAME=your_email
    echo AXIOM_PASSWORD=your_password
    echo.
    pause
    exit /b 1
)

REM Kiểm tra dependencies
echo 🔍 Kiểm tra dependencies...
python -c "import axiomtradeapi, solana, websockets" >nul 2>&1
if errorlevel 1 (
    echo ❌ Thiếu dependencies!
    echo Đang cài đặt dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Lỗi cài đặt dependencies
        pause
        exit /b 1
    )
)

echo ✅ Dependencies OK
echo.

REM Chạy bot
echo 🚀 Khởi động Axiom Sniper Bot...
echo Nhấn Ctrl+C để dừng bot
echo.

python main.py

echo.
echo 👋 Bot đã dừng
pause
