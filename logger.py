"""
Logger module cho Axiom Sniper Bot
"""
import logging
import asyncio
from datetime import datetime
from typing import Optional
from config import Config

class Logger:
    def __init__(self):
        # Setup console logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        self.logger = logging.getLogger(__name__)
        
        # Setup file logging with UTF-8 encoding
        file_handler = logging.FileHandler('axiom_bot.log', encoding='utf-8')
        file_handler.setLevel(logging.INFO)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        self.logger.addHandler(file_handler)
    
    def info(self, message: str):
        """Log thông tin"""
        self.logger.info(message)
        print(f"ℹ️  {message}")
    
    def success(self, message: str):
        """Log thành công"""
        self.logger.info(f"SUCCESS: {message}")
        print(f"✅ {message}")
    
    def warning(self, message: str):
        """Log cảnh báo"""
        self.logger.warning(message)
        print(f"⚠️  {message}")
    
    def error(self, message: str):
        """Log lỗi"""
        self.logger.error(message)
        print(f"❌ {message}")
    
    def debug(self, message: str):
        """Log debug"""
        self.logger.debug(message)
        print(f"🔍 {message}")
    
    async def send_telegram_alert(self, message: str):
        """Gửi alert qua Telegram"""
        if not Config.TELEGRAM_BOT_TOKEN or not Config.TELEGRAM_CHAT_ID:
            return
        
        try:
            import requests
            url = f"https://api.telegram.org/bot{Config.TELEGRAM_BOT_TOKEN}/sendMessage"
            data = {
                'chat_id': Config.TELEGRAM_CHAT_ID,
                'text': f"🤖 Axiom Bot Alert:\n{message}",
                'parse_mode': 'HTML'
            }
            requests.post(url, data=data, timeout=10)
        except Exception as e:
            self.error(f"Lỗi gửi Telegram alert: {e}")
    
    async def send_discord_alert(self, message: str):
        """Gửi alert qua Discord"""
        if not Config.DISCORD_WEBHOOK_URL:
            return
        
        try:
            import requests
            data = {
                'content': f"🤖 **Axiom Bot Alert**\n{message}"
            }
            requests.post(Config.DISCORD_WEBHOOK_URL, json=data, timeout=10)
        except Exception as e:
            self.error(f"Lỗi gửi Discord alert: {e}")
    
    async def send_alert(self, message: str, level: str = "info"):
        """Gửi alert qua tất cả kênh"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        full_message = f"[{timestamp}] {message}"
        
        # Log locally
        if level == "error":
            self.error(message)
        elif level == "warning":
            self.warning(message)
        elif level == "success":
            self.success(message)
        else:
            self.info(message)
        
        # Send to external channels
        await asyncio.gather(
            self.send_telegram_alert(full_message),
            self.send_discord_alert(full_message),
            return_exceptions=True
        )
