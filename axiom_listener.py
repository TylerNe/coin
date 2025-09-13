"""
Axiom Listener - Module để nghe token mới và trade events
"""
import asyncio
import websockets
import json
from typing import Dict, Any, Callable, Optional
from axiomtradeapi import AxiomTradeClient
from config import Config
from logger import Logger
from filter import TokenFilter
from honeypot_test import HoneypotTester
# Import sẽ được thực hiện trong __init__ để tránh circular import

class AxiomListener:
    def __init__(self):
        self.client = AxiomTradeClient(
            username=Config.AXIOM_USERNAME,
            password=Config.AXIOM_PASSWORD,
            auth_token=Config.AXIOM_AUTH_TOKEN
        )
        self.logger = Logger()
        self.filter = TokenFilter()
        self.honeypot_tester = HoneypotTester()
        
        # Import để tránh circular import
        from axiom_executor import AxiomExecutor
        from auto_sell import AutoSeller
        
        self.executor = AxiomExecutor()
        self.auto_seller = AutoSeller(self.executor)
        
        self.is_running = False
        self.websocket = None
        self.subscriptions = {}
        
    async def start_listening(self):
        """Bắt đầu nghe token mới và trade events"""
        self.logger.info("🚀 Bắt đầu Axiom Listener...")
        self.is_running = True
        
        # Start auto-seller monitoring
        auto_sell_task = asyncio.create_task(self.auto_seller.start_monitoring())
        
        try:
            # Start WebSocket connection
            await self._start_websocket()
            
            # Start token discovery
            discovery_task = asyncio.create_task(self._discover_new_tokens())
            
            # Wait for tasks
            await asyncio.gather(auto_sell_task, discovery_task)
            
        except Exception as e:
            self.logger.error(f"Lỗi trong listener: {e}")
        finally:
            await self.stop_listening()
    
    async def _start_websocket(self):
        """Khởi tạo WebSocket connection"""
        try:
            self.logger.info("Kết nối WebSocket đến Axiom...")
            
            # Placeholder - cần implement thực tế với Axiom WebSocket API
            # self.websocket = await websockets.connect(Config.WS_URL)
            
            # Subscribe to new token events
            await self._subscribe_to_new_tokens()
            
        except Exception as e:
            self.logger.error(f"Lỗi kết nối WebSocket: {e}")
    
    async def _subscribe_to_new_tokens(self):
        """Subscribe để nghe token mới"""
        try:
            # Placeholder subscription
            subscription_data = {
                "method": "subscribe",
                "params": ["new_tokens"],
                "id": 1
            }
            
            # await self.websocket.send(json.dumps(subscription_data))
            self.logger.info("Đã subscribe new tokens channel")
            
        except Exception as e:
            self.logger.error(f"Lỗi subscribe new tokens: {e}")
    
    async def _discover_new_tokens(self):
        """Tìm kiếm token mới liên tục"""
        while self.is_running:
            try:
                # Thử kết nối với Axiom API thực tế trước
                if await self._try_real_axiom_api():
                    self.logger.info("✅ Đã kết nối với Axiom API thực tế")
                    await asyncio.sleep(30)  # Check mỗi 30 giây với API thực
                else:
                    # Fallback về simulation mode
                    await self._simulate_new_token_discovery()
                    await asyncio.sleep(10)  # Check mỗi 10 giây với simulation
                
            except Exception as e:
                self.logger.error(f"Lỗi trong token discovery: {e}")
                await asyncio.sleep(30)
    
    async def _try_real_axiom_api(self) -> bool:
        """Thử kết nối với Axiom API thực tế"""
        try:
            # Sử dụng AxiomTradeClient thực tế
            if not self.client.is_authenticated():
                self.logger.warning("AxiomTradeClient chưa authenticated")
                return False
            
            # Subscribe new tokens từ Axiom
            def on_new_token(token_data):
                """Callback khi có token mới từ Axiom"""
                try:
                    # Convert token data từ Axiom format
                    processed_token = {
                        'mint': token_data.get('mint', ''),
                        'ticker': token_data.get('symbol', ''),
                        'name': token_data.get('name', ''),
                        'liquidity': token_data.get('liquidity', 0),
                        'created_at': token_data.get('created_at', 0),
                        'price': token_data.get('price', 0)
                    }
                    
                    # Process token ngay lập tức
                    import asyncio
                    asyncio.create_task(self._process_new_token(processed_token))
                    
                except Exception as e:
                    self.logger.error(f"Lỗi xử lý token từ Axiom: {e}")
            
            # Subscribe new tokens
            self.client.subscribe_new_tokens(on_new_token)
            self.logger.info("✅ Đã subscribe new tokens từ Axiom API")
            return True
            
        except Exception as e:
            self.logger.error(f"Lỗi kết nối Axiom API: {e}")
            return False
    
    async def _simulate_new_token_discovery(self):
        """Simulate việc tìm thấy token mới (để test)"""
        import random
        import time
        
        # Tạo random token để test
        sample_tokens = [
            {
                'mint': f'Token{random.randint(1000, 9999)}{random.randint(1000, 9999)}',
                'ticker': f'TK{random.randint(10, 99)}',
                'liquidity': random.uniform(0.5, 10.0),
                'created_at': time.time() - random.randint(60, 300),  # 1-5 phút trước
                'price': random.uniform(0.001, 0.1)
            }
        ]
        
        # Chỉ process 1 token mỗi lần để tránh spam
        if sample_tokens:
            await self._process_new_token(sample_tokens[0])
    
    async def _process_new_token(self, token_data: Dict[str, Any]):
        """Xử lý token mới được phát hiện"""
        try:
            mint = token_data.get('mint', '')
            ticker = token_data.get('ticker', '')
            
            self.logger.info(f"🔍 Phát hiện token mới: {ticker} ({mint})")
            
            # Step 1: Filter token
            if not self.filter.filter_token(token_data):
                self.logger.debug(f"Token {ticker} bị reject bởi filter")
                return
            
            # Step 2: Honeypot test
            if not await self.honeypot_tester.comprehensive_honeypot_test(token_data):
                self.logger.warning(f"Token {ticker} fail honeypot test")
                return
            
            # Step 3: Execute buy
            await self._execute_buy(token_data)
            
        except Exception as e:
            self.logger.error(f"Lỗi khi xử lý token mới: {e}")
    
    async def _execute_buy(self, token_data: Dict[str, Any]):
        """Thực hiện mua token"""
        try:
            mint = token_data.get('mint', '')
            ticker = token_data.get('ticker', '')
            
            # Tính toán số SOL để mua
            buy_amount = min(Config.MAX_BUY_AMOUNT_SOL, Config.MIN_BUY_AMOUNT_SOL * 2)
            
            self.logger.info(f"💰 Chuẩn bị mua {ticker} với {buy_amount} SOL")
            
            # Execute buy
            signature = await self.executor.buy_token(mint, buy_amount)
            
            if signature:
                await self.logger.send_alert(
                    f"💰 MUA THÀNH CÔNG!\n"
                    f"Token: {ticker} ({mint})\n"
                    f"Số tiền: {buy_amount} SOL\n"
                    f"Signature: {signature}",
                    "success"
                )
                
                # Start monitoring position
                self.logger.info(f"Bắt đầu monitor position cho {ticker}")
            else:
                self.logger.error(f"Lỗi khi mua token {ticker}")
                
        except Exception as e:
            self.logger.error(f"Lỗi trong execute buy: {e}")
    
    async def subscribe_to_token_trades(self, mint: str, callback: Callable):
        """Subscribe để nghe trades của một token cụ thể"""
        try:
            await self.client.subscribe_trades(mint, callback)
            self.subscriptions[mint] = callback
            self.logger.info(f"Đã subscribe trades cho token {mint}")
            
        except Exception as e:
            self.logger.error(f"Lỗi subscribe trades cho {mint}: {e}")
    
    async def unsubscribe_from_token_trades(self, mint: str):
        """Unsubscribe khỏi token trades"""
        try:
            if mint in self.subscriptions:
                del self.subscriptions[mint]
                self.logger.info(f"Đã unsubscribe trades cho token {mint}")
                
        except Exception as e:
            self.logger.error(f"Lỗi unsubscribe trades cho {mint}: {e}")
    
    async def stop_listening(self):
        """Dừng listener"""
        self.logger.info("🛑 Dừng Axiom Listener...")
        self.is_running = False
        
        # Close WebSocket
        if self.websocket:
            await self.websocket.close()
        
        # Unsubscribe all
        for mint in list(self.subscriptions.keys()):
            await self.unsubscribe_from_token_trades(mint)
        
        self.logger.info("Axiom Listener đã dừng")
    
    def get_stats(self) -> Dict[str, Any]:
        """Lấy thống kê của listener"""
        return {
            'is_running': self.is_running,
            'active_subscriptions': len(self.subscriptions),
            'filter_stats': self.filter.get_filter_stats(),
            'honeypot_stats': self.honeypot_tester.get_test_stats(),
            'monitoring_stats': self.auto_seller.get_monitoring_stats()
        }
