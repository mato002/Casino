"""
Stake Controller Module
Manages Martingale doubling logic and stake calculations
"""

from typing import Optional
from ..config import BASE_STAKE, MAX_STAKE, CURRENCY
from ..utils.result_collector import ResultType

class StakeController:
    def __init__(self):
        self.current_stake = BASE_STAKE
        self.consecutive_losses = 0
        self.initial_stake = BASE_STAKE
        self.currency = CURRENCY
    
    def get_current_stake(self) -> int:
        """Get the current stake amount"""
        return self.current_stake
    
    def double_stake(self) -> None:
        """Double the stake after a loss"""
        new_stake = self.current_stake * 2
        
        if new_stake > MAX_STAKE:
            print(f"⚠️  Maximum stake limit reached: {MAX_STAKE} {self.currency}")
            self.current_stake = MAX_STAKE
        else:
            self.current_stake = new_stake
        
        self.consecutive_losses += 1
        print(f"💸 Loss detected! Doubling stake to: {self.current_stake} {self.currency} (Loss #{self.consecutive_losses})")
    
    def reset_stake(self) -> None:
        """Reset stake to base amount after a win"""
        self.current_stake = self.initial_stake
        self.consecutive_losses = 0
        print(f"✅ Win! Resetting stake to: {self.current_stake} {self.currency}")
    
    def handle_loss(self) -> None:
        """Handle a loss by doubling the stake"""
        self.double_stake()
    
    def handle_win(self) -> None:
        """Handle a win by resetting the stake"""
        self.reset_stake()
    
    def get_stake_status(self) -> str:
        """Get current stake status information"""
        if self.consecutive_losses == 0:
            return f"💰 Current stake: {self.current_stake} {self.currency} (No losses)"
        else:
            return f"📈 Current stake: {self.current_stake} {self.currency} ({self.consecutive_losses} consecutive losses)"
    
    def calculate_potential_profit(self) -> int:
        """Calculate potential profit from current stake"""
        return self.current_stake
    
    def is_at_max_stake(self) -> bool:
        """Check if current stake is at maximum limit"""
        return self.current_stake >= MAX_STAKE
    
    def get_risk_level(self) -> str:
        """Get current risk level based on consecutive losses"""
        if self.consecutive_losses == 0:
            return "🟢 LOW"
        elif self.consecutive_losses <= 2:
            return "🟡 MEDIUM"
        elif self.consecutive_losses <= 4:
            return "🟠 HIGH"
        else:
            return "🔴 CRITICAL"
