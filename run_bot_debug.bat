@echo off
chcp 65001 >nul
title Axiom Sniper Bot - Debug Mode

echo.
echo ========================================
echo    AXIOM SNIPER BOT - DEBUG MODE
echo ========================================
echo.

REM Kiểm tra Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python không được cài đặt hoặc không có trong PATH
    pause
    exit /b 1
)

REM Kiểm tra file .env
if not exist .env (
    echo ⚠️  File .env không tồn tại!
    echo Đang tạo file .env với thông tin mặc định...
    call setup_env.bat
)

echo ✅ File .env OK

REM Kiểm tra dependencies
echo 🔍 Kiểm tra dependencies...
python -c "import axiomtradeapi, solana, websockets, aiohttp" >nul 2>&1
if errorlevel 1 (
    echo ❌ Thiếu dependencies!
    echo Đang cài đặt dependencies...
    pip install -r requirements.txt
)

echo ✅ Dependencies OK
echo.

REM Chạy bot với debug info
echo 🚀 Khởi động Axiom Sniper Bot (Debug Mode)...
echo 📊 Bot sẽ hiển thị nhiều token khác nhau
echo 📊 Sử dụng Jupiter API để lấy token thực tế
echo 📊 Nhấn Ctrl+C để dừng bot
echo.

python main.py

echo.
echo 👋 Bot đã dừng
pause
