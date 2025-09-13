@echo off
chcp 65001 >nul
title Create .env with Your Info

echo.
echo ========================================
echo    CREATE .ENV WITH YOUR INFO
echo ========================================
echo.

if exist .env (
    echo ⚠️  File .env đã tồn tại!
    echo Bạn có muốn ghi đè không? (y/n)
    set /p choice=
    if /i not "%choice%"=="y" (
        echo Hủy tạo file .env
        pause
        exit /b 0
    )
)

echo 📝 Đang tạo file .env với thông tin của bạn...
echo.

REM Tạo file .env với thông tin thực tế
(
echo # Axiom Sniper Bot Environment Variables
echo.
echo # Wallet Configuration
echo WALLET_PRIVATE_KEY=383RgSQy6htZKNJ6B1MFQqCi645ahC5NCqtPsawdMSHaamHnXsHqbTU3uG6M73grd4jpfbkioXrAhWw1KcF3eTBx
echo WALLET_ADDRESS=GtDp5jVHCBBqzp6CWB1qxdikXBaMdPiNUrPuz1ajaWGi
echo.
echo # Axiom Credentials
echo AXIOM_USERNAME=tomvo360@gmail.com
echo AXIOM_PASSWORD=TomVo0108!
echo AXIOM_AUTH_TOKEN=
echo.
echo # RPC Configuration
echo RPC_URL=https://api.mainnet-beta.solana.com
echo WS_URL=wss://api.mainnet-beta.solana.com
echo.
echo # Trading Configuration
echo MAX_BUY_AMOUNT_SOL=0.01
echo MIN_BUY_AMOUNT_SOL=0.001
echo SLIPPAGE_PERCENT=15
echo.
echo # Take Profit / Stop Loss
echo TAKE_PROFIT_PERCENT=30
echo STOP_LOSS_PERCENT=15
echo.
echo # Token Filtering
echo MAX_TICKER_LENGTH=6
echo MIN_LIQUIDITY_SOL=1.0
echo MAX_TOKEN_AGE_MINUTES=5
echo.
echo # Honeypot Test
echo HONEYPOT_TEST_AMOUNT_SOL=0.0001
echo.
echo # Notifications
echo TELEGRAM_BOT_TOKEN=your_telegram_bot_token
echo TELEGRAM_CHAT_ID=your_telegram_chat_id
echo DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/1416362946552139937/JLEmfXbvwRekc_iBDWA00Qsc1IwVRPFGOm6fABasasy3e8EbBRdujnoKAe7ptXRTpihd
echo.
echo # Priority Fees
echo PRIORITY_FEE_LAMPORTS=1000000
echo.
echo # Retry Settings
echo MAX_RETRIES=3
echo RETRY_DELAY_SECONDS=1.0
) > .env

echo ✅ File .env đã được tạo với thông tin của bạn!
echo.
echo 📋 Thông tin đã được cấu hình:
echo    - Wallet: GtDp5jVHCBBqzp6CWB1qxdikXBaMdPiNUrPuz1ajaWGi
echo    - Axiom Username: tomvo360@gmail.com
echo    - Discord Webhook: Đã cấu hình
echo.
echo 🚀 Bây giờ bạn có thể chạy bot bằng run_bot.bat
echo.
pause
