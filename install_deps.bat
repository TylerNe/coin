@echo off
chcp 65001 >nul
title Install Dependencies - Axiom Sniper Bot

echo.
echo ========================================
echo    INSTALL DEPENDENCIES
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

echo ✅ Python đã được cài đặt
echo.

REM Cài đặt dependencies
echo 📦 Đang cài đặt dependencies...
echo.

pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo ❌ Lỗi cài đặt dependencies!
    echo Vui lòng kiểm tra kết nối internet và thử lại
    pause
    exit /b 1
)

echo.
echo ✅ Cài đặt dependencies thành công!
echo.
echo Bây giờ bạn có thể chạy bot bằng cách:
echo 1. Tạo file .env với thông tin cấu hình
echo 2. Chạy run_bot.bat
echo.
pause
