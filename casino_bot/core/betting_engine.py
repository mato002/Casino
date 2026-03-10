"""
Betting Engine Module
Handles automatic bet placement and result processing
"""

from typing import Optional, Tuple, Dict, Any
from dataclasses import dataclass
from ..utils.result_collector import ResultType
from ..controllers.stake_controller import StakeController
import random

@dataclass
class BetResult:
    """Represents the result of a placed bet"""
    stake: int
    target: ResultType
    actual_result: ResultType
    won: bool
    profit: int
    timestamp: str

class BettingEngine:
    def __init__(self, stake_controller: StakeController):
        self.stake_controller = stake_controller
        self.active_bet: Optional[Tuple[int, ResultType]] = None
        self.bet_history: list[BetResult] = []
        self.total_profit = 0
    
    def place_bet(self, target: ResultType) -> bool:
        """
        Place a bet on the specified target
        Returns True if bet placed successfully
        """
        if self.active_bet is not None:
            print("⚠️  Bet already active! Cannot place new bet.")
            return False
        
        stake = self.stake_controller.get_current_stake()
        self.active_bet = (stake, target)
        
        print(f"🎲 PLACING BET: {stake} {self.stake_controller.currency} on {target.value}")
        return True
    
    def process_result(self, actual_result: ResultType) -> Optional[BetResult]:
        """
        Process the actual game result and determine bet outcome
        Returns BetResult if there was an active bet, None otherwise
        """
        if self.active_bet is None:
            return None
        
        stake, target = self.active_bet
        won = (actual_result == target)
        profit = stake if won else -stake
        
        bet_result = BetResult(
            stake=stake,
            target=target,
            actual_result=actual_result,
            won=won,
            profit=profit,
            timestamp=self._get_timestamp()
        )
        
        self.bet_history.append(bet_result)
        self.total_profit += profit
        
        # Handle stake adjustments
        if won:
            self.stake_controller.handle_win()
            print(f"🎉 BET WON! +{stake} {self.stake_controller.currency}")
        else:
            self.stake_controller.handle_loss()
            print(f"😞 BET LOST! -{stake} {self.stake_controller.currency}")
        
        # Clear active bet
        self.active_bet = None
        
        return bet_result
    
    def has_active_bet(self) -> bool:
        """Check if there's currently an active bet"""
        return self.active_bet is not None
    
    def get_active_bet_info(self) -> Optional[str]:
        """Get information about the current active bet"""
        if self.active_bet is None:
            return None
        
        stake, target = self.active_bet
        return f"Active bet: {stake} {self.stake_controller.currency} on {target.value}"
    
    def get_bet_summary(self) -> str:
        """Get summary of betting performance"""
        if not self.bet_history:
            return "No bets placed yet"
        
        total_bets = len(self.bet_history)
        wins = sum(1 for bet in self.bet_history if bet.won)
        losses = total_bets - wins
        win_rate = (wins / total_bets * 100) if total_bets > 0 else 0
        
        return (f"📊 Betting Summary: {total_bets} bets, "
                f"{wins} wins, {losses} losses, "
                f"{win_rate:.1f}% win rate, "
                f"Total P/L: {self.total_profit:+d} {self.stake_controller.currency}")
    
    def get_last_bet(self) -> Optional[BetResult]:
        """Get the most recent bet result"""
        return self.bet_history[-1] if self.bet_history else None
    
    def _get_timestamp(self) -> str:
        """Get current timestamp string"""
        from datetime import datetime
        return datetime.now().strftime("%H:%M:%S")
    
    def process_result_simple(self, won: bool) -> Optional[BetResult]:
        """Simplified result processing for compatibility"""
        if not self.active_bet:
            return None
        
        stake, target = self.active_bet
        profit = stake if won else -stake
        
        bet_result = BetResult(
            stake=stake,
            target=target,
            actual_result=target if won else (ResultType.ODD if target == ResultType.EVEN else ResultType.EVEN),
            won=won,
            profit=profit,
            timestamp=self._get_timestamp()
        )
        
        self.bet_history.append(bet_result)
        self.total_profit += profit
        
        # Handle stake adjustments
        if won:
            self.stake_controller.handle_win()
            print(f"🎉 BET WON! +{stake} {self.stake_controller.currency}")
        else:
            self.stake_controller.handle_loss()
            print(f"😞 BET LOST! -{stake} {self.stake_controller.currency}")
        
        # Clear active bet
        self.active_bet = None
        
        return bet_result
    
    def get_active_bet_info(self) -> Optional[Dict[str, Any]]:
        """Get detailed information about the current active bet"""
        if self.active_bet is None:
            return None
        
        stake, target = self.active_bet
        return {
            'stake': stake,
            'target': target.value if hasattr(target, 'value') else str(target),
            'currency': self.stake_controller.currency,
            'potential_profit': stake,
            'risk_level': self.stake_controller.get_risk_level()
        }
    
    def place_bet_simple(self, stake: int, target: str) -> bool:
        """Simplified bet placement for compatibility"""
        try:
            # Convert string target to ResultType if needed
            if isinstance(target, str):
                target_lower = target.lower()
                if target_lower in ['red', 'black', 'odd', 'even']:
                    target = ResultType(target_lower)
                else:
                    print(f"❌ Unknown bet target: {target}")
                    return False
            
            return self.place_bet(target)
        except Exception as e:
            print(f"❌ Error in place_bet_simple: {e}")
            return False
    
    def simulate_game_result(self) -> ResultType:
        """Simulate a random game result for testing"""
        return ResultType.ODD if random.random() < 0.5 else ResultType.EVEN
