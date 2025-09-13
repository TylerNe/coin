"""
Axiom Trade Executor - Module để thực hiện giao dịch trên Axiom
"""
import asyncio
import time
from typing import Optional, Dict, Any
from axiomtradeapi import AxiomTradeClient
from solana.rpc.async_api import AsyncClient
# from solana.transaction import Transaction  # Comment out để tránh lỗi import
from config import Config
from logger import Logger

class AxiomExecutor:
    def __init__(self):
        # AxiomTradeClient cần authentication credentials
        self.client = AxiomTradeClient(
            username=Config.AXIOM_USERNAME,
            password=Config.AXIOM_PASSWORD,
            auth_token=Config.AXIOM_AUTH_TOKEN
        )
        self.solana_client = AsyncClient(Config.RPC_URL)
        self.logger = Logger()
        self.active_positions = {}  # Track active positions
        self._authenticated = False
        
    async def authenticate(self) -> bool:
        """Authenticate với Axiom API"""
        try:
            if not self.client.is_authenticated():
                self.logger.info("Đang authenticate với Axiom...")
                
                # Thử login
                if Config.AXIOM_USERNAME and Config.AXIOM_PASSWORD:
                    # Login với username/password
                    b64_password = self.client.get_b64_password(Config.AXIOM_PASSWORD)
                    result = self.client.complete_login(Config.AXIOM_USERNAME, b64_password)
                    if result:
                        self._authenticated = True
                        self.logger.info("✅ Đã authenticate với Axiom")
                        return True
                
                self.logger.warning("❌ Không thể authenticate với Axiom")
                return False
            else:
                self._authenticated = True
                self.logger.info("✅ Axiom đã authenticated")
                return True
                
        except Exception as e:
            self.logger.error(f"Lỗi authenticate Axiom: {e}")
            return False
        
    async def get_balance(self, address: str) -> float:
        """Lấy số dư SOL của wallet"""
        try:
            # Sử dụng method đúng từ AxiomTradeClient
            balance = self.client.GetBalance(address)
            return balance / 1e9  # Convert lamports to SOL
        except Exception as e:
            self.logger.error(f"Lỗi khi lấy balance: {e}")
            return 0.0
    
    async def check_token_liquidity(self, mint: str) -> float:
        """Kiểm tra liquidity của token"""
        try:
            # Sử dụng Jupiter API hoặc Raydium API để check liquidity
            # Đây là placeholder - cần implement thực tế
            return 1.0  # Placeholder
        except Exception as e:
            self.logger.error(f"Lỗi khi check liquidity: {e}")
            return 0.0
    
    async def honeypot_test(self, mint: str) -> bool:
        """Test honeypot bằng cách simulate bán nhỏ"""
        try:
            # Build một transaction bán nhỏ để test
            test_amount = Config.HONEYPOT_TEST_AMOUNT_SOL
            
            # Placeholder - cần implement thực tế với Jupiter/Raydium
            # Nếu có thể bán được thì không phải honeypot
            return True
        except Exception as e:
            self.logger.error(f"Honeypot test failed: {e}")
            return False
    
    async def buy_token(self, mint: str, sol_amount: float) -> Optional[str]:
        """Mua token với số SOL chỉ định"""
        try:
            # Kiểm tra balance trước
            balance = await self.get_balance(Config.WALLET_ADDRESS)
            if balance < sol_amount:
                self.logger.error(f"Không đủ SOL. Balance: {balance}, Cần: {sol_amount}")
                return None
            
            # Kiểm tra liquidity
            liquidity = await self.check_token_liquidity(mint)
            if liquidity < Config.MIN_LIQUIDITY_SOL:
                self.logger.warning(f"Token {mint} có liquidity thấp: {liquidity}")
                return None
            
            # Honeypot test
            if not await self.honeypot_test(mint):
                self.logger.warning(f"Token {mint} có thể là honeypot")
                return None
            
            # Build buy transaction
            tx = await self.client.build_buy_tx(
                mint=mint,
                sol_amount=sol_amount,
                slippage=Config.SLIPPAGE_PERCENT
            )
            
            # Set priority fee
            tx.recent_blockhash = await self.solana_client.get_latest_blockhash()
            
            # Send transaction
            signature = await self.client.send_transaction(tx)
            
            # Track position
            self.active_positions[mint] = {
                'buy_price': 0,  # Sẽ update sau
                'buy_amount': sol_amount,
                'buy_time': time.time(),
                'signature': signature
            }
            
            self.logger.success(f"Đã mua token {mint} với {sol_amount} SOL. Signature: {signature}")
            return signature
            
        except Exception as e:
            self.logger.error(f"Lỗi khi mua token {mint}: {e}")
            return None
    
    async def sell_token(self, mint: str, percentage: float = 100) -> Optional[str]:
        """Bán token với phần trăm chỉ định"""
        try:
            if mint not in self.active_positions:
                self.logger.error(f"Không tìm thấy position cho token {mint}")
                return None
            
            position = self.active_positions[mint]
            
            # Build sell transaction
            tx = await self.client.build_sell_tx(
                mint=mint,
                percentage=percentage,
                slippage=Config.SLIPPAGE_PERCENT
            )
            
            # Send transaction
            signature = await self.client.send_transaction(tx)
            
            self.logger.success(f"Đã bán {percentage}% token {mint}. Signature: {signature}")
            
            # Remove position nếu bán hết
            if percentage >= 100:
                del self.active_positions[mint]
            
            return signature
            
        except Exception as e:
            self.logger.error(f"Lỗi khi bán token {mint}: {e}")
            return None
    
    async def get_token_price(self, mint: str) -> float:
        """Lấy giá hiện tại của token"""
        try:
            # Placeholder - cần implement với Jupiter API
            return 0.0
        except Exception as e:
            self.logger.error(f"Lỗi khi lấy giá token {mint}: {e}")
            return 0.0
    
    def get_active_positions(self) -> Dict[str, Any]:
        """Lấy danh sách các position đang active"""
        return self.active_positions.copy()
    
    async def close_all_positions(self):
        """Đóng tất cả positions"""
        for mint in list(self.active_positions.keys()):
            await self.sell_token(mint, 100)
            await asyncio.sleep(1)  # Delay giữa các lệnh bán
