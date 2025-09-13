"""
Token Filter - Module để lọc token theo các rules
"""
import time
from typing import Dict, Any, List
from config import Config
from logger import Logger

class TokenFilter:
    def __init__(self):
        self.logger = Logger()
        self.blacklisted_tickers = set(Config.BLACKLISTED_TICKERS)
        self.processed_tokens = set()  # Tránh xử lý trùng lặp
    
    def is_valid_ticker(self, ticker: str) -> bool:
        """Kiểm tra ticker có hợp lệ không"""
        if not ticker:
            return False
        
        # Kiểm tra độ dài
        if len(ticker) > Config.MAX_TICKER_LENGTH:
            return False
        
        # Kiểm tra blacklist
        if ticker.upper() in self.blacklisted_tickers:
            return False
        
        # Kiểm tra ký tự đặc biệt
        if not ticker.isalnum():
            return False
        
        return True
    
    def is_token_age_valid(self, token_data: Dict[str, Any]) -> bool:
        """Kiểm tra token có quá cũ không"""
        try:
            # Giả sử token_data có field 'created_at' hoặc 'timestamp'
            created_time = token_data.get('created_at', token_data.get('timestamp', 0))
            current_time = time.time()
            
            # Convert to minutes
            age_minutes = (current_time - created_time) / 60
            
            return age_minutes <= Config.MAX_TOKEN_AGE_MINUTES
        except Exception as e:
            self.logger.error(f"Lỗi kiểm tra token age: {e}")
            return False
    
    def has_minimum_liquidity(self, token_data: Dict[str, Any]) -> bool:
        """Kiểm tra token có đủ liquidity không"""
        try:
            liquidity = token_data.get('liquidity', 0)
            return liquidity >= Config.MIN_LIQUIDITY_SOL
        except Exception as e:
            self.logger.error(f"Lỗi kiểm tra liquidity: {e}")
            return False
    
    def is_not_processed(self, mint: str) -> bool:
        """Kiểm tra token đã được xử lý chưa"""
        return mint not in self.processed_tokens
    
    def mark_as_processed(self, mint: str):
        """Đánh dấu token đã được xử lý"""
        self.processed_tokens.add(mint)
        
        # Giới hạn số lượng để tránh memory leak
        if len(self.processed_tokens) > 10000:
            # Xóa 50% token cũ nhất
            tokens_list = list(self.processed_tokens)
            self.processed_tokens = set(tokens_list[5000:])
    
    def filter_token(self, token_data: Dict[str, Any]) -> bool:
        """
        Lọc token theo tất cả các rules
        Returns True nếu token pass tất cả filters
        """
        try:
            mint = token_data.get('mint', '')
            ticker = token_data.get('ticker', '')
            
            # Kiểm tra cơ bản
            if not mint or not ticker:
                return False
            
            # Kiểm tra đã xử lý chưa
            if not self.is_not_processed(mint):
                return False
            
            # Kiểm tra ticker
            if not self.is_valid_ticker(ticker):
                self.logger.debug(f"Token {ticker} ({mint}) bị reject: ticker không hợp lệ")
                return False
            
            # Kiểm tra tuổi token
            if not self.is_token_age_valid(token_data):
                self.logger.debug(f"Token {ticker} ({mint}) bị reject: quá cũ")
                return False
            
            # Kiểm tra liquidity
            if not self.has_minimum_liquidity(token_data):
                self.logger.debug(f"Token {ticker} ({mint}) bị reject: liquidity thấp")
                return False
            
            # Pass tất cả filters
            self.logger.info(f"Token {ticker} ({mint}) đã pass filters")
            self.mark_as_processed(mint)
            return True
            
        except Exception as e:
            self.logger.error(f"Lỗi khi filter token: {e}")
            return False
    
    def get_filter_stats(self) -> Dict[str, int]:
        """Lấy thống kê về filtering"""
        return {
            'processed_tokens': len(self.processed_tokens),
            'blacklisted_tickers': len(self.blacklisted_tickers)
        }
    
    def add_to_blacklist(self, ticker: str):
        """Thêm ticker vào blacklist"""
        self.blacklisted_tickers.add(ticker.upper())
        self.logger.info(f"Đã thêm {ticker} vào blacklist")
    
    def remove_from_blacklist(self, ticker: str):
        """Xóa ticker khỏi blacklist"""
        self.blacklisted_tickers.discard(ticker.upper())
        self.logger.info(f"Đã xóa {ticker} khỏi blacklist")
