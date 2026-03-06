"""
Result Collector Module
Monitors and stores game results history
"""

from typing import List, Optional
from enum import Enum
import time
import random
from datetime import datetime

class ResultType(Enum):
    ODD = "odd"
    EVEN = "even"

class GameResult:
    def __init__(self, result_type: ResultType, value: int, timestamp: datetime = None):
        self.result_type = result_type
        self.value = value
        self.timestamp = timestamp or datetime.now()
    
    def __str__(self):
        return f"{self.result_type.value}({self.value})"

class ResultCollector:
    def __init__(self, max_history: int = 100):
        self.results_history: List[GameResult] = []
        self.max_history = max_history
    
    def add_result(self, result_type: ResultType, value: int = None) -> None:
        """Add a new game result to history"""
        if value is None:
            # Generate random value for demonstration
            value = random.randint(1, 100)
        
        result = GameResult(result_type, value)
        self.results_history.append(result)
        
        # Maintain history length
        if len(self.results_history) > self.max_history:
            self.results_history.pop(0)
        
        print(f"[{result.timestamp.strftime('%H:%M:%S')}] New result: {result}")
    
    def get_last_results(self, count: int) -> List[GameResult]:
        """Get the last N results"""
        return self.results_history[-count:] if len(self.results_history) >= count else self.results_history
    
    def get_last_two_results(self) -> List[GameResult]:
        """Get the last two results for pattern detection"""
        return self.get_last_results(2)
    
    def clear_history(self) -> None:
        """Clear all results history"""
        self.results_history.clear()
        print("Results history cleared")
    
    def get_history_summary(self) -> str:
        """Get a summary of recent results"""
        if not self.results_history:
            return "No results yet"
        
        recent = self.results_history[-10:]
        pattern = " → ".join([r.result_type.value for r in recent])
        return f"Recent pattern: {pattern}"
    
    def simulate_result(self) -> ResultType:
        """Simulate a random result for testing"""
        # 50/50 chance for odd/even
        return ResultType.ODD if random.random() < 0.5 else ResultType.EVEN
