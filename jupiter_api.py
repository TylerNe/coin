"""
Jupiter API Integration - Lấy token mới từ Jupiter
"""
import aiohttp
import asyncio
from typing import Dict, Any, List, Optional
from logger import Logger

class JupiterAPI:
    def __init__(self):
        self.logger = Logger()
        self.base_url = "https://quote-api.jup.ag/v6"
        self.session = None
        
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def get_new_tokens(self) -> List[Dict[str, Any]]:
        """Lấy danh sách token mới từ Jupiter"""
        try:
            if not self.session:
                return []
            
            # Sử dụng Solana token list thay vì Jupiter API
            url = "https://raw.githubusercontent.com/solana-labs/token-list/main/src/tokens/solana.tokenlist.json"
            
            async with self.session.get(url, headers={'Accept': 'application/json'}) as response:
                if response.status == 200:
                    text = await response.text()
                    data = await response.json()
                    tokens = data.get('tokens', [])
                    
                    # Filter token mới (có thể dựa vào timestamp hoặc metadata)
                    new_tokens = []
                    for token in tokens[:10]:  # Lấy 10 token đầu tiên
                        token_info = {
                            'mint': token.get('address', ''),
                            'ticker': token.get('symbol', ''),
                            'name': token.get('name', ''),
                            'decimals': token.get('decimals', 9),
                            'liquidity': 1.0,  # Placeholder
                            'created_at': 0,  # Placeholder
                            'price': 0.001  # Placeholder
                        }
                        new_tokens.append(token_info)
                    
                    return new_tokens
                else:
                    self.logger.error(f"Jupiter API error: {response.status}")
                    return []
                    
        except Exception as e:
            self.logger.error(f"Lỗi khi lấy token từ Jupiter: {e}")
            return []
    
    async def get_token_price(self, mint: str) -> float:
        """Lấy giá token từ Jupiter"""
        try:
            if not self.session:
                return 0.0
            
            # Jupiter price API
            url = f"{self.base_url}/price"
            params = {'ids': mint}
            
            async with self.session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()
                    price_data = data.get('data', {}).get(mint, {})
                    return float(price_data.get('price', 0.0))
                else:
                    return 0.0
                    
        except Exception as e:
            self.logger.debug(f"Không thể lấy giá token {mint}: {e}")
            return 0.0
