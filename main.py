"""
Main Bot - File chính để chạy Axiom Sniper Bot
"""
import asyncio
import signal
import sys
from typing import Optional
from config import Config
from logger import Logger
# Import sẽ được thực hiện trong __init__ để tránh circular import

class AxiomSniperBot:
    def __init__(self):
        self.logger = Logger()
        
        # Import để tránh circular import
        from axiom_listener import AxiomListener
        from axiom_executor import AxiomExecutor
        from auto_sell import AutoSeller
        
        self.listener = AxiomListener()
        self.executor = AxiomExecutor()
        self.auto_seller = AutoSeller(self.executor)
        self.is_running = False
        
    async def start(self):
        """Khởi động bot"""
        try:
            self.logger.info("🤖 Khởi động Axiom Sniper Bot...")
            
            # Kiểm tra cấu hình
            if not await self._validate_config():
                self.logger.error("Cấu hình không hợp lệ!")
                return
            
            # Hiển thị thông tin bot
            await self._show_bot_info()
            
            # Setup signal handlers
            self._setup_signal_handlers()
            
            self.is_running = True
            
            # Bắt đầu listener
            await self.listener.start_listening()
            
        except KeyboardInterrupt:
            self.logger.info("Bot bị dừng bởi user")
        except Exception as e:
            self.logger.error(f"Lỗi khi khởi động bot: {e}")
        finally:
            await self.stop()
    
    async def _validate_config(self) -> bool:
        """Kiểm tra cấu hình"""
        try:
            # Kiểm tra wallet
            if not Config.WALLET_PRIVATE_KEY or not Config.WALLET_ADDRESS:
                self.logger.error("Thiếu WALLET_PRIVATE_KEY hoặc WALLET_ADDRESS")
                return False
            
            # Kiểm tra RPC
            if not Config.RPC_URL:
                self.logger.error("Thiếu RPC_URL")
                return False
            
            # Authenticate với Axiom trước
            if not await self.executor.authenticate():
                self.logger.error("Không thể authenticate với Axiom")
                return False
            
            # Test connection
            balance = await self.executor.get_balance(Config.WALLET_ADDRESS)
            if balance <= 0:
                self.logger.warning(f"Wallet balance thấp: {balance} SOL")
            
            self.logger.success("Cấu hình hợp lệ!")
            return True
            
        except Exception as e:
            self.logger.error(f"Lỗi validate config: {e}")
            return False
    
    async def _show_bot_info(self):
        """Hiển thị thông tin bot"""
        try:
            balance = await self.executor.get_balance(Config.WALLET_ADDRESS)
            
            info = f"""
🤖 AXIOM SNIPER BOT INFO
═══════════════════════════════════════
📊 Wallet: {Config.WALLET_ADDRESS[:8]}...{Config.WALLET_ADDRESS[-8:]}
💰 Balance: {balance:.4f} SOL
🎯 Max Buy: {Config.MAX_BUY_AMOUNT_SOL} SOL
🎯 Min Buy: {Config.MIN_BUY_AMOUNT_SOL} SOL
📈 Take Profit: +{Config.TAKE_PROFIT_PERCENT}%
📉 Stop Loss: -{Config.STOP_LOSS_PERCENT}%
🔍 Max Ticker Length: {Config.MAX_TICKER_LENGTH}
💧 Min Liquidity: {Config.MIN_LIQUIDITY_SOL} SOL
⏰ Max Token Age: {Config.MAX_TOKEN_AGE_MINUTES} phút
═══════════════════════════════════════
            """
            
            self.logger.info(info)
            
            # Gửi alert khởi động
            await self.logger.send_alert(
                f"🤖 Axiom Sniper Bot đã khởi động!\n"
                f"Balance: {balance:.4f} SOL\n"
                f"Max Buy: {Config.MAX_BUY_AMOUNT_SOL} SOL",
                "success"
            )
            
        except Exception as e:
            self.logger.error(f"Lỗi hiển thị bot info: {e}")
    
    def _setup_signal_handlers(self):
        """Setup signal handlers để dừng bot gracefully"""
        def signal_handler(signum, frame):
            self.logger.info(f"Nhận signal {signum}, đang dừng bot...")
            asyncio.create_task(self.stop())
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
    
    async def stop(self):
        """Dừng bot"""
        if not self.is_running:
            return
        
        self.logger.info("🛑 Đang dừng Axiom Sniper Bot...")
        self.is_running = False
        
        try:
            # Dừng listener
            await self.listener.stop_listening()
            
            # Emergency sell all positions
            await self.auto_seller.emergency_sell_all()
            
            # Hiển thị stats cuối
            await self._show_final_stats()
            
            self.logger.success("Bot đã dừng thành công!")
            
        except Exception as e:
            self.logger.error(f"Lỗi khi dừng bot: {e}")
    
    async def _show_final_stats(self):
        """Hiển thị thống kê cuối"""
        try:
            stats = self.listener.get_stats()
            
            final_stats = f"""
📊 FINAL STATS
═══════════════════════════════════════
🔍 Filter Stats:
   - Processed Tokens: {stats['filter_stats']['processed_tokens']}
   - Blacklisted Tickers: {stats['filter_stats']['blacklisted_tickers']}

🕳️ Honeypot Test Stats:
   - Total Tests: {stats['honeypot_stats']['total_tests']}
   - Passed: {stats['honeypot_stats']['passed_tests']}
   - Failed: {stats['honeypot_stats']['failed_tests']}
   - Pass Rate: {stats['honeypot_stats']['pass_rate']:.1f}%

📈 Monitoring Stats:
   - Active Positions: {stats['monitoring_stats']['total_monitoring']}
═══════════════════════════════════════
            """
            
            self.logger.info(final_stats)
            
        except Exception as e:
            self.logger.error(f"Lỗi hiển thị final stats: {e}")
    
    async def get_status(self) -> dict:
        """Lấy trạng thái hiện tại của bot"""
        try:
            balance = await self.executor.get_balance(Config.WALLET_ADDRESS)
            positions = self.executor.get_active_positions()
            stats = self.listener.get_stats()
            
            return {
                'is_running': self.is_running,
                'balance': balance,
                'active_positions': len(positions),
                'positions': positions,
                'stats': stats
            }
        except Exception as e:
            self.logger.error(f"Lỗi lấy status: {e}")
            return {'error': str(e)}

async def main():
    """Main function"""
    bot = AxiomSniperBot()
    await bot.start()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n👋 Bot đã dừng!")
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        sys.exit(1)
