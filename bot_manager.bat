@echo off
chcp 65001 >nul
title Axiom Sniper Bot Manager

:menu
cls
echo.
echo ========================================
echo    AXIOM SNIPER BOT MANAGER
echo ========================================
echo.
echo 1. Cài đặt Dependencies
echo 2. Tạo file .env
echo 3. Chạy Bot
echo 4. Kiểm tra Bot Status
echo 5. Xem Logs
echo 6. Thoát
echo.
set /p choice="Chọn tùy chọn (1-6): "

if "%choice%"=="1" goto install
if "%choice%"=="2" goto create_env
if "%choice%"=="3" goto run_bot
if "%choice%"=="4" goto check_status
if "%choice%"=="5" goto view_logs
if "%choice%"=="6" goto exit
goto menu

:install
call install_deps.bat
goto menu

:create_env
call create_env.bat
goto menu

:run_bot
call run_bot.bat
goto menu

:check_status
cls
echo.
echo ========================================
echo    BOT STATUS CHECK
echo ========================================
echo.

if not exist .env (
    echo ❌ File .env không tồn tại
    echo Vui lòng chạy tùy chọn 2 để tạo file .env
    pause
    goto menu
)

echo ✅ File .env tồn tại

python -c "import axiomtradeapi, solana, websockets; print('✅ Dependencies OK')" 2>nul
if errorlevel 1 (
    echo ❌ Dependencies chưa được cài đặt
    echo Vui lòng chạy tùy chọn 1 để cài đặt dependencies
) else (
    echo ✅ Dependencies OK
)

if exist axiom_bot.log (
    echo ✅ Log file tồn tại
    for %%A in (axiom_bot.log) do echo    Size: %%~zA bytes
) else (
    echo ⚠️  Log file chưa được tạo
)

echo.
pause
goto menu

:view_logs
cls
echo.
echo ========================================
echo    VIEW LOGS
echo ========================================
echo.

if not exist axiom_bot.log (
    echo ❌ Log file không tồn tại
    echo Bot chưa được chạy lần nào
    pause
    goto menu
)

echo 📋 Nội dung log file (10 dòng cuối):
echo.
tail -n 10 axiom_bot.log 2>nul
if errorlevel 1 (
    powershell "Get-Content axiom_bot.log -Tail 10"
)

echo.
echo Nhấn Enter để xem toàn bộ log file...
pause
notepad axiom_bot.log
goto menu

:exit
echo.
echo 👋 Tạm biệt!
pause
exit /b 0
