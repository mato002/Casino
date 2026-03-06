"""
Pattern Detector Module
Identifies betting triggers based on result patterns
"""

from typing import Optional, Tuple
from ..utils.result_collector import ResultCollector, ResultType, GameResult

class PatternDetector:
    def __init__(self, result_collector: ResultCollector):
        self.result_collector = result_collector
        self.trigger_rules = {
            (ResultType.ODD, ResultType.ODD): ResultType.EVEN,  # odd + odd → bet even
            (ResultType.EVEN, ResultType.EVEN): ResultType.ODD   # even + even → bet odd
        }
    
    def check_pattern(self) -> Optional[ResultType]:
        """
        Check if current results match any trigger pattern
        Returns the betting target if pattern found, None otherwise
        """
        last_two = self.result_collector.get_last_two_results()
        
        if len(last_two) < 2:
            return None
        
        pattern = (last_two[0].result_type, last_two[1].result_type)
        
        if pattern in self.trigger_rules:
            bet_target = self.trigger_rules[pattern]
            print(f"🎯 PATTERN DETECTED: {last_two[0].result_type.value} + {last_two[1].result_type.value} → Bet {bet_target.value}")
            return bet_target
        
        return None
    
    def get_current_pattern(self) -> str:
        """Get description of current pattern"""
        last_two = self.result_collector.get_last_two_results()
        
        if len(last_two) < 2:
            return "Insufficient results for pattern detection"
        
        pattern_str = f"{last_two[0].result_type.value} → {last_two[1].result_type.value}"
        
        if self.check_pattern():
            return f"🔥 {pattern_str} (TRIGGER ACTIVE)"
        else:
            return f"⏸️ {pattern_str} (No trigger)"
    
    def should_bet(self) -> bool:
        """Check if bot should place a bet based on current pattern"""
        return self.check_pattern() is not None
    
    def get_betting_decision(self) -> Tuple[bool, Optional[ResultType]]:
        """
        Returns tuple of (should_bet, bet_target)
        """
        bet_target = self.check_pattern()
        return (bet_target is not None, bet_target)
