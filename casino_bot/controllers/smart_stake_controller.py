"""
Smart Stake Controller Module
Implements intelligent staking strategies beyond basic Martingale
"""

from typing import Optional, Dict, List
from enum import Enum
import math
from ..config import BASE_STAKE, MAX_STAKE, CURRENCY
from ..utils.result_collector import ResultType

class StakingStrategy(Enum):
    CONSERVATIVE = "conservative"
    MODERATE = "moderate"
    AGGRESSIVE = "aggressive"
    FIBONACCI = "fibonacci"
    LABOUCHERE = "labouchere"
    D_ALEMBERT = "d_alembert"
    PAROLI = "paroli"

class SmartStakeController:
    def __init__(self, strategy: StakingStrategy = StakingStrategy.MODERATE):
        self.strategy = strategy
        self.base_stake = BASE_STAKE
        self.current_stake = BASE_STAKE
        self.consecutive_losses = 0
        self.consecutive_wins = 0
        self.currency = CURRENCY
        
        # Strategy-specific variables
        self.fibonacci_sequence = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]
        self.fibonacci_index = 0
        self.labouchere_sequence = [1, 2, 3, 4, 5]  # Can be customized
        self.d_alembert_unit = BASE_STAKE
        self.paroli_wins = 0
        
        # Performance tracking
        self.session_profit = 0
        self.total_wins = 0
        self.total_losses = 0
        self.max_consecutive_losses = 0
        self.max_consecutive_wins = 0
        
        # Risk management
        self.stop_loss = BASE_STAKE * 100  # Stop after losing 10x base stake
        self.take_profit = BASE_STAKE * 50   # Take profit at 5x base stake
        self.max_daily_loss = BASE_STAKE * 200
        
    def calculate_stake(self, confidence: float = 0.7, risk_level: str = "medium") -> int:
        """Calculate stake based on strategy and confidence"""
        
        if self.strategy == StakingStrategy.CONSERVATIVE:
            return self._conservative_stake(confidence)
        elif self.strategy == StakingStrategy.MODERATE:
            return self._moderate_stake(confidence)
        elif self.strategy == StakingStrategy.AGGRESSIVE:
            return self._aggressive_stake(confidence)
        elif self.strategy == StakingStrategy.FIBONACCI:
            return self._fibonacci_stake(confidence)
        elif self.strategy == StakingStrategy.LABOUCHERE:
            return self._labouchere_stake(confidence)
        elif self.strategy == StakingStrategy.D_ALEMBERT:
            return self._d_alembert_stake(confidence)
        elif self.strategy == StakingStrategy.PAROLI:
            return self._paroli_stake(confidence)
        else:
            return self.base_stake
    
    def _conservative_stake(self, confidence: float) -> int:
        """Conservative staking: small increases, quick resets"""
        if self.consecutive_losses == 0:
            return self.base_stake
        elif self.consecutive_losses == 1:
            return min(self.base_stake * 1.5, MAX_STAKE)
        elif self.consecutive_losses == 2:
            return min(self.base_stake * 2, MAX_STAKE)
        else:
            return min(self.base_stake * 2.5, MAX_STAKE)
    
    def _moderate_stake(self, confidence: float) -> int:
        """Moderate staking: balanced approach"""
        if self.consecutive_losses == 0:
            return self.base_stake
        elif self.consecutive_losses <= 2:
            return min(self.base_stake * (self.consecutive_losses + 1), MAX_STAKE)
        elif self.consecutive_losses <= 4:
            return min(self.base_stake * 3, MAX_STAKE)
        else:
            return min(self.base_stake * 4, MAX_STAKE)
    
    def _aggressive_stake(self, confidence: float) -> int:
        """Aggressive staking: traditional Martingale with limits"""
        if self.consecutive_losses == 0:
            return self.base_stake
        else:
            new_stake = self.base_stake * (2 ** self.consecutive_losses)
            return min(new_stake, MAX_STAKE)
    
    def _fibonacci_stake(self, confidence: float) -> int:
        """Fibonacci sequence staking"""
        if self.consecutive_losses == 0:
            self.fibonacci_index = 0
            return self.base_stake
        else:
            # Move forward in Fibonacci sequence on loss
            self.fibonacci_index = min(self.fibonacci_index + 1, len(self.fibonacci_sequence) - 1)
            fib_multiplier = self.fibonacci_sequence[self.fibonacci_index]
            return min(self.base_stake * fib_multiplier, MAX_STAKE)
    
    def _labouchere_stake(self, confidence: float) -> int:
        """Labouchere system (cancellation)"""
        if not self.labouchere_sequence:
            self.labouchere_sequence = [1, 2, 3, 4, 5]
        
        if self.consecutive_losses == 0:
            # On win, cancel outer numbers
            if len(self.labouchere_sequence) >= 2:
                stake = self.base_stake * (self.labouchere_sequence[0] + self.labouchere_sequence[-1])
                self.labouchere_sequence = self.labouchere_sequence[1:-1]
            else:
                stake = self.base_stake
                self.labouchere_sequence = [1, 2, 3, 4, 5]
        else:
            # On loss, add stake to end of sequence
            if self.labouchere_sequence:
                stake = self.base_stake * (self.labouchere_sequence[0] + self.labouchere_sequence[-1])
                self.labouchere_sequence.append(self.consecutive_losses + 1)
            else:
                stake = self.base_stake
                self.labouchere_sequence = [1, 2, 3, 4, 5]
        
        return min(int(stake), MAX_STAKE)
    
    def _d_alembert_stake(self, confidence: float) -> int:
        """D'Alembert system: add one unit on loss, subtract on win"""
        if self.consecutive_losses == 0:
            # On win, decrease by one unit
            self.current_stake = max(self.current_stake - self.d_alembert_unit, self.base_stake)
        else:
            # On loss, increase by one unit
            self.current_stake = min(self.current_stake + self.d_alembert_unit, MAX_STAKE)
        
        return int(self.current_stake)
    
    def _paroli_stake(self, confidence: float) -> int:
        """Paroli system: double on win, reset on loss"""
        if self.consecutive_losses > 0:
            # Reset on loss
            self.paroli_wins = 0
            return self.base_stake
        else:
            # Double on win (up to 3 times)
            self.paroli_wins += 1
            if self.paroli_wins <= 3:
                return min(self.base_stake * (2 ** (self.paroli_wins - 1)), MAX_STAKE)
            else:
                # Reset after 3 wins
                self.paroli_wins = 0
                return self.base_stake
    
    def handle_win(self, stake: int, profit: int) -> None:
        """Handle a win"""
        self.consecutive_losses = 0
        self.consecutive_wins += 1
        self.session_profit += profit
        self.total_wins += 1
        self.max_consecutive_wins = max(self.max_consecutive_wins, self.consecutive_wins)
        
        # Reset strategy-specific variables
        if self.strategy == StakingStrategy.FIBONACCI:
            self.fibonacci_index = 0
        elif self.strategy == StakingStrategy.PAROLI:
            # Paroli handles wins in calculation
            pass
        
        print(f"✅ WIN! Stake: {stake} {self.currency}, Profit: {profit} {self.currency}")
        print(f"📊 Session Profit: {self.session_profit} {self.currency}")
    
    def handle_loss(self, stake: int) -> None:
        """Handle a loss"""
        self.consecutive_losses += 1
        self.consecutive_wins = 0
        self.session_profit -= stake
        self.total_losses += 1
        self.max_consecutive_losses = max(self.max_consecutive_losses, self.consecutive_losses)
        
        print(f"❌ LOSS! Stake: {stake} {self.currency}")
        print(f"📊 Session Profit: {self.session_profit} {self.currency}")
        print(f"🔥 Consecutive Losses: {self.consecutive_losses}")
    
    def should_stop_betting(self) -> tuple[bool, str]:
        """Check if betting should stop based on risk management"""
        if self.session_profit <= -self.stop_loss:
            return True, f"Stop loss reached: {-self.session_profit} {self.currency}"
        
        if self.session_profit >= self.take_profit:
            return True, f"Take profit reached: {self.session_profit} {self.currency}"
        
        if self.consecutive_losses >= 6:
            return True, f"Too many consecutive losses: {self.consecutive_losses}"
        
        if self.current_stake >= MAX_STAKE and self.consecutive_losses >= 3:
            return True, "Maximum stake reached with multiple losses"
        
        return False, ""
    
    def get_risk_assessment(self) -> Dict:
        """Get current risk assessment"""
        risk_score = 0
        
        # Loss streak risk
        if self.consecutive_losses >= 4:
            risk_score += 3
        elif self.consecutive_losses >= 2:
            risk_score += 2
        elif self.consecutive_losses >= 1:
            risk_score += 1
        
        # Session profit risk
        if self.session_profit <= -self.stop_loss * 0.8:
            risk_score += 3
        elif self.session_profit <= -self.stop_loss * 0.5:
            risk_score += 2
        elif self.session_profit <= -self.stop_loss * 0.3:
            risk_score += 1
        
        # Stake size risk
        if self.current_stake >= MAX_STAKE * 0.8:
            risk_score += 2
        elif self.current_stake >= MAX_STAKE * 0.5:
            risk_score += 1
        
        risk_level = "LOW"
        if risk_score >= 6:
            risk_level = "CRITICAL"
        elif risk_score >= 4:
            risk_level = "HIGH"
        elif risk_score >= 2:
            risk_level = "MEDIUM"
        
        return {
            'risk_score': risk_score,
            'risk_level': risk_level,
            'consecutive_losses': self.consecutive_losses,
            'session_profit': self.session_profit,
            'current_stake': self.current_stake
        }
    
    def get_status(self) -> str:
        """Get current status string"""
        risk = self.get_risk_assessment()
        return (f"💰 Current Stake: {self.current_stake} {self.currency} | "
                f"📊 Session P/L: {self.session_profit:+d} {self.currency} | "
                f"🔥 Loss Streak: {self.consecutive_losses} | "
                f"⚠️ Risk: {risk['risk_level']}")
    
    def get_statistics(self) -> Dict:
        """Get comprehensive statistics"""
        total_bets = self.total_wins + self.total_losses
        win_rate = (self.total_wins / total_bets * 100) if total_bets > 0 else 0
        
        return {
            'strategy': self.strategy.value,
            'current_stake': self.current_stake,
            'session_profit': self.session_profit,
            'total_wins': self.total_wins,
            'total_losses': self.total_losses,
            'win_rate': round(win_rate, 2),
            'consecutive_losses': self.consecutive_losses,
            'consecutive_wins': self.consecutive_wins,
            'max_consecutive_losses': self.max_consecutive_losses,
            'max_consecutive_wins': self.max_consecutive_wins,
            'risk_assessment': self.get_risk_assessment()
        }
    
    def reset_session(self) -> None:
        """Reset session variables"""
        self.current_stake = self.base_stake
        self.consecutive_losses = 0
        self.consecutive_wins = 0
        self.session_profit = 0
        self.fibonacci_index = 0
        self.paroli_wins = 0
        self.labouchere_sequence = [1, 2, 3, 4, 5]
        
        print("🔄 Session reset completed")
    
    def change_strategy(self, new_strategy: StakingStrategy) -> None:
        """Change staking strategy"""
        self.strategy = new_strategy
        self.reset_session()
        print(f"🎯 Strategy changed to: {new_strategy.value.upper()}")
