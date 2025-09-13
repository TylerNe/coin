"""
Auto Sell - Module để tự động bán token theo TP/SL
"""
import asyncio
import time
from typing import Dict, Any, Optional
from config import Config
from logger import Logger
from axiom_executor import AxiomExecutor

class AutoSeller:
    def __init__(self, executor: AxiomExecutor):
        self.executor = executor
        self.logger = Logger()
        self.monitoring_positions = {}  # Track positions đang monitor
        self.price_history = {}  # Lưu lịch sử giá
    
    async def start_monitoring(self):
        """Bắt đầu monitor các positions"""
        self.logger.info("Bắt đầu monitor auto-sell...")
        
        while True:
            try:
                await self._check_all_positions()
                await asyncio.sleep(5)  # Check mỗi 5 giây
            except Exception as e:
                self.logger.error(f"Lỗi trong monitoring loop: {e}")
                await asyncio.sleep(10)
    
    async def _check_all_positions(self):
        """Kiểm tra tất cả positions"""
        positions = self.executor.get_active_positions()
        
        for mint, position in positions.items():
            if mint not in self.monitoring_positions:
                self.monitoring_positions[mint] = {
                    'start_time': time.time(),
                    'highest_price': 0,
                    'lowest_price': float('inf')
                }
            
            await self._check_position(mint, position)
    
    async def _check_position(self, mint: str, position: Dict[str, Any]):
        """Kiểm tra một position cụ thể"""
        try:
            # Lấy giá hiện tại
            current_price = await self.executor.get_token_price(mint)
            if current_price <= 0:
                return  # Không thể lấy giá
            
            # Update price history
            if mint not in self.price_history:
                self.price_history[mint] = []
            
            self.price_history[mint].append({
                'price': current_price,
                'timestamp': time.time()
            })
            
            # Giữ chỉ 100 điểm giá gần nhất
            if len(self.price_history[mint]) > 100:
                self.price_history[mint] = self.price_history[mint][-100:]
            
            # Update monitoring data
            monitor_data = self.monitoring_positions[mint]
            monitor_data['highest_price'] = max(monitor_data['highest_price'], current_price)
            monitor_data['lowest_price'] = min(monitor_data['lowest_price'], current_price)
            
            # Tính PnL
            buy_price = position.get('buy_price', 0)
            if buy_price > 0:
                pnl_percent = ((current_price - buy_price) / buy_price) * 100
                
                # Check Take Profit
                if pnl_percent >= Config.TAKE_PROFIT_PERCENT:
                    await self._execute_take_profit(mint, position, current_price, pnl_percent)
                    return
                
                # Check Stop Loss
                if pnl_percent <= -Config.STOP_LOSS_PERCENT:
                    await self._execute_stop_loss(mint, position, current_price, pnl_percent)
                    return
                
                # Log PnL
                if abs(pnl_percent) >= 5:  # Log khi PnL >= 5%
                    self.logger.info(f"Token {mint}: PnL {pnl_percent:.2f}% (Giá: {current_price})")
            
        except Exception as e:
            self.logger.error(f"Lỗi khi check position {mint}: {e}")
    
    async def _execute_take_profit(self, mint: str, position: Dict[str, Any], current_price: float, pnl_percent: float):
        """Thực hiện Take Profit"""
        try:
            self.logger.success(f"🎯 TAKE PROFIT: Token {mint} đạt +{pnl_percent:.2f}%")
            
            # Bán 100% position
            signature = await self.executor.sell_token(mint, 100)
            
            if signature:
                await self.logger.send_alert(
                    f"🎯 TAKE PROFIT thành công!\n"
                    f"Token: {mint}\n"
                    f"PnL: +{pnl_percent:.2f}%\n"
                    f"Signature: {signature}",
                    "success"
                )
                
                # Remove khỏi monitoring
                if mint in self.monitoring_positions:
                    del self.monitoring_positions[mint]
            else:
                self.logger.error(f"Lỗi khi execute take profit cho {mint}")
                
        except Exception as e:
            self.logger.error(f"Lỗi trong take profit: {e}")
    
    async def _execute_stop_loss(self, mint: str, position: Dict[str, Any], current_price: float, pnl_percent: float):
        """Thực hiện Stop Loss"""
        try:
            self.logger.warning(f"🛑 STOP LOSS: Token {mint} xuống -{abs(pnl_percent):.2f}%")
            
            # Bán 100% position
            signature = await self.executor.sell_token(mint, 100)
            
            if signature:
                await self.logger.send_alert(
                    f"🛑 STOP LOSS triggered!\n"
                    f"Token: {mint}\n"
                    f"PnL: {pnl_percent:.2f}%\n"
                    f"Signature: {signature}",
                    "warning"
                )
                
                # Remove khỏi monitoring
                if mint in self.monitoring_positions:
                    del self.monitoring_positions[mint]
            else:
                self.logger.error(f"Lỗi khi execute stop loss cho {mint}")
                
        except Exception as e:
            self.logger.error(f"Lỗi trong stop loss: {e}")
    
    async def manual_sell(self, mint: str, percentage: float = 100) -> bool:
        """Bán thủ công một token"""
        try:
            signature = await self.executor.sell_token(mint, percentage)
            
            if signature:
                self.logger.success(f"Đã bán {percentage}% token {mint}")
                
                # Remove khỏi monitoring nếu bán hết
                if percentage >= 100 and mint in self.monitoring_positions:
                    del self.monitoring_positions[mint]
                
                return True
            else:
                self.logger.error(f"Lỗi khi bán token {mint}")
                return False
                
        except Exception as e:
            self.logger.error(f"Lỗi trong manual sell: {e}")
            return False
    
    def get_monitoring_stats(self) -> Dict[str, Any]:
        """Lấy thống kê monitoring"""
        total_positions = len(self.monitoring_positions)
        
        stats = {
            'total_monitoring': total_positions,
            'positions': {}
        }
        
        for mint, data in self.monitoring_positions.items():
            duration = time.time() - data['start_time']
            stats['positions'][mint] = {
                'duration_minutes': duration / 60,
                'highest_price': data['highest_price'],
                'lowest_price': data['lowest_price'],
                'price_points': len(self.price_history.get(mint, []))
            }
        
        return stats
    
    async def emergency_sell_all(self):
        """Bán khẩn cấp tất cả positions"""
        self.logger.warning("🚨 EMERGENCY SELL ALL triggered!")
        
        positions = self.executor.get_active_positions()
        for mint in positions.keys():
            await self.manual_sell(mint, 100)
            await asyncio.sleep(1)  # Delay giữa các lệnh bán
        
        await self.logger.send_alert("🚨 Emergency sell all completed!", "warning")
