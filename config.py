"""
Cấu hình cho Axiom Sniper Bot - JSON Version
"""
import os
import json
from typing import Optional

class Config:
    def __init__(self, config_file: str = "config.json"):
        """Load config từ JSON file"""
        self.config_file = config_file
        self.config_data = self._load_config()
    
    def _load_config(self) -> dict:
        """Load config từ JSON file"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                print(f"⚠️ File {self.config_file} không tồn tại. Tạo file mẫu...")
                self._create_sample_config()
                return {}
        except Exception as e:
            print(f"❌ Lỗi đọc config: {e}")
            return {}
    
    def _create_sample_config(self):
        """Tạo file config mẫu"""
        sample_config = {
            "wallet": {
                "private_key": "your_wallet_private_key_here",
                "address": "your_wallet_address_here"
            },
            "axiom": {
                "username": "your_axiom_username",
                "password": "your_axiom_password",
                "auth_token": ""
            },
            "rpc": {
                "url": "https://api.mainnet-beta.solana.com",
                "ws_url": "wss://api.mainnet-beta.solana.com"
            },
            "trading": {
                "max_buy_amount_sol": 0.01,
                "min_buy_amount_sol": 0.001,
                "slippage_percent": 15,
                "take_profit_percent": 30,
                "stop_loss_percent": 15,
                "honeypot_test_amount_sol": 0.0001,
                "priority_fee_lamports": 1000000,
                "max_retries": 3,
                "retry_delay_seconds": 1.0
            },
            "filter": {
                "max_ticker_length": 6,
                "min_liquidity_sol": 1.0,
                "max_token_age_minutes": 5,
                "blacklisted_tickers": ["TEST", "FAKE", "SCAM", "RUG", "HONEY", "POT", "BOT", "AI", "GPT"]
            },
            "notifications": {
                "telegram": {
                    "bot_token": "your_telegram_bot_token",
                    "chat_id": "your_telegram_chat_id"
                },
                "discord": {
                    "webhook_url": "your_discord_webhook_url"
                }
            },
            "logging": {
                "level": "INFO",
                "file": "axiom_bot.log"
            }
        }
        
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(sample_config, f, indent=2, ensure_ascii=False)
            print(f"✅ Đã tạo file {self.config_file} mẫu")
        except Exception as e:
            print(f"❌ Lỗi tạo config mẫu: {e}")
    
    def get(self, key_path: str, default=None):
        """Lấy giá trị từ config theo đường dẫn (vd: 'wallet.private_key')"""
        try:
            keys = key_path.split('.')
            value = self.config_data
            for key in keys:
                value = value[key]
            return value
        except (KeyError, TypeError):
            return default
    
    # Wallet settings
    @property
    def WALLET_PRIVATE_KEY(self) -> Optional[str]:
        return self.get('wallet.private_key')
    
    @property
    def WALLET_ADDRESS(self) -> Optional[str]:
        return self.get('wallet.address')
    
    # Axiom credentials
    @property
    def AXIOM_USERNAME(self) -> Optional[str]:
        return self.get('axiom.username')
    
    @property
    def AXIOM_PASSWORD(self) -> Optional[str]:
        return self.get('axiom.password')
    
    @property
    def AXIOM_AUTH_TOKEN(self) -> Optional[str]:
        return self.get('axiom.auth_token')
    
    # RPC settings
    @property
    def RPC_URL(self) -> str:
        return self.get('rpc.url', 'https://api.mainnet-beta.solana.com')
    
    @property
    def WS_URL(self) -> str:
        return self.get('rpc.ws_url', 'wss://api.mainnet-beta.solana.com')
    
    # Trading settings
    @property
    def MAX_BUY_AMOUNT_SOL(self) -> float:
        return self.get('trading.max_buy_amount_sol', 0.01)
    
    @property
    def MIN_BUY_AMOUNT_SOL(self) -> float:
        return self.get('trading.min_buy_amount_sol', 0.001)
    
    @property
    def SLIPPAGE_PERCENT(self) -> int:
        return self.get('trading.slippage_percent', 15)
    
    @property
    def TAKE_PROFIT_PERCENT(self) -> float:
        return self.get('trading.take_profit_percent', 30)
    
    @property
    def STOP_LOSS_PERCENT(self) -> float:
        return self.get('trading.stop_loss_percent', 15)
    
    @property
    def HONEYPOT_TEST_AMOUNT_SOL(self) -> float:
        return self.get('trading.honeypot_test_amount_sol', 0.0001)
    
    @property
    def PRIORITY_FEE_LAMPORTS(self) -> int:
        return self.get('trading.priority_fee_lamports', 1000000)
    
    @property
    def MAX_RETRIES(self) -> int:
        return self.get('trading.max_retries', 3)
    
    @property
    def RETRY_DELAY_SECONDS(self) -> float:
        return self.get('trading.retry_delay_seconds', 1.0)
    
    # Filter settings
    @property
    def MAX_TICKER_LENGTH(self) -> int:
        return self.get('filter.max_ticker_length', 6)
    
    @property
    def MIN_LIQUIDITY_SOL(self) -> float:
        return self.get('filter.min_liquidity_sol', 1.0)
    
    @property
    def MAX_TOKEN_AGE_MINUTES(self) -> int:
        return self.get('filter.max_token_age_minutes', 5)
    
    @property
    def BLACKLISTED_TICKERS(self) -> list:
        return self.get('filter.blacklisted_tickers', ["TEST", "FAKE", "SCAM", "RUG", "HONEY", "POT", "BOT", "AI", "GPT"])
    
    # Notification settings
    @property
    def TELEGRAM_BOT_TOKEN(self) -> Optional[str]:
        return self.get('notifications.telegram.bot_token')
    
    @property
    def TELEGRAM_CHAT_ID(self) -> Optional[str]:
        return self.get('notifications.telegram.chat_id')
    
    @property
    def DISCORD_WEBHOOK_URL(self) -> Optional[str]:
        return self.get('notifications.discord.webhook_url')
    
    # Logging settings
    @property
    def LOG_LEVEL(self) -> str:
        return self.get('logging.level', 'INFO')
    
    @property
    def LOG_FILE(self) -> str:
        return self.get('logging.file', 'axiom_bot.log')

# Tạo instance global
config = Config()