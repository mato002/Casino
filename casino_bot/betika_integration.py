"""
Betika Casino Integration Module
Support for various Betika casino games
"""

from enum import Enum
from typing import Optional, Dict, Any
import time
import random

class BetikaGameType(Enum):
    AVIATOR = "aviator"
    CRASH = "crash"
    ROULETTE = "roulette"
    MEGA_ROULETTE = "mega_roulette"
    BLACKJACK = "blackjack"
    BACCARAT = "baccarat"

class BetikaResultType(Enum):
    # For Aviator/Crash games
    CRASH_UNDER_2X = "crash_under_2x"
    CRASH_2X_TO_5X = "crash_2x_to_5x"
    CRASH_5X_TO_10X = "crash_5x_to_10x"
    CRASH_OVER_10X = "crash_over_10x"
    
    # For Roulette - Detailed
    RED = "red"
    BLACK = "black"
    ODD = "odd"
    EVEN = "even"
    LOW = "low"  # 1-18
    HIGH = "high"  # 19-36
    DOZEN_1 = "dozen_1"  # 1-12
    DOZEN_2 = "dozen_2"  # 13-24
    DOZEN_3 = "dozen_3"  # 25-36
    COLUMN_1 = "column_1"  # 1,4,7,10,13,16,19,22,25,28,31,34
    COLUMN_2 = "column_2"  # 2,5,8,11,14,17,20,23,26,29,32,35
    COLUMN_3 = "column_3"  # 3,6,9,12,15,18,21,24,27,30,33,36
    
    # Specific numbers for hot/cold tracking
    ZERO = "zero"  # 0

class BetikaGameResult:
    def __init__(self, game_type: BetikaGameType, result_type: BetikaResultType, 
                 number: Optional[int] = None, multiplier: Optional[float] = None, 
                 timestamp: Optional[str] = None):
        self.game_type = game_type
        self.result_type = result_type
        self.number = number  # Actual roulette number (0-36)
        self.multiplier = multiplier
        self.timestamp = timestamp or time.strftime("%H:%M:%S")
    
    def __str__(self):
        if self.number is not None:
            return f"{self.game_type.value}: {self.number} ({self.result_type.value})"
        elif self.multiplier:
            return f"{self.game_type.value}: {self.result_type.value} ({self.multiplier}x)"
        return f"{self.game_type.value}: {self.result_type.value}"

class BetikaPatternDetector:
    """Pattern detection specifically for Betika games"""
    
    def __init__(self, game_type: BetikaGameType):
        self.game_type = game_type
        self.result_history = []
        self.max_history = 50
        
        # Game-specific patterns
        if game_type == BetikaGameType.AVIATOR:
            self.patterns = {
                "low_crash_streak": self._check_low_crash_streak,
                "high_crash_due": self._check_high_crash_due,
                "alternating_pattern": self._check_alternating_pattern,
            }
        elif game_type in [BetikaGameType.ROULETTE, BetikaGameType.MEGA_ROULETTE]:
            self.patterns = {
                "red_black_streak": self._check_color_streak,
                "odd_even_streak": self._check_odd_even_streak,
                "dozen_pattern": self._check_dozen_pattern,
                "column_pattern": self._check_column_pattern,
                "hot_cold_numbers": self._check_hot_cold_numbers,
                "zero_frequency": self._check_zero_frequency,
                "sector_pattern": self._check_sector_pattern,
                "alternating_pattern": self._check_alternating_pattern,
            }
    
    def add_result(self, result: BetikaGameResult) -> None:
        """Add a new game result"""
        self.result_history.append(result)
        if len(self.result_history) > self.max_history:
            self.result_history.pop(0)
    
    def get_betting_decision(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Get betting decision based on current patterns"""
        for pattern_name, pattern_func in self.patterns.items():
            should_bet, target = pattern_func()
            if should_bet:
                print(f"🎯 {pattern_name.upper()} PATTERN DETECTED: Bet on {target.value}")
                return True, target
        
        return False, None
    
    def _check_low_crash_streak(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check for streak of low crashes (under 2x)"""
        if len(self.result_history) < 3:
            return False, None
        
        last_three = self.result_history[-3:]
        low_crashes = [r for r in last_three if r.result_type == BetikaResultType.CRASH_UNDER_2X]
        
        if len(low_crashes) >= 3:
            # After 3 low crashes, bet on higher multiplier
            return True, BetikaResultType.CRASH_5X_TO_10X
        
        return False, None
    
    def _check_high_crash_due(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check if high crash is due"""
        if len(self.result_history) < 5:
            return False, None
        
        last_five = self.result_history[-5:]
        high_crashes = [r for r in last_five if r.result_type in [
            BetikaResultType.CRASH_5X_TO_10X, BetikaResultType.CRASH_OVER_10X
        ]]
        
        if len(high_crashes) == 0:
            # No high crashes in last 5, time for high crash
            return True, BetikaResultType.CRASH_OVER_10X
        
        return False, None
    
    def _check_alternating_pattern(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check for alternating pattern"""
        if len(self.result_history) < 4:
            return False, None
        
        last_four = self.result_history[-4:]
        # Simple alternating check
        if (last_four[0].result_type == last_four[2].result_type and
            last_four[1].result_type == last_four[3].result_type):
            return True, last_four[0].result_type
        
        return False, None
    
    def _check_color_streak(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check for color streak in roulette"""
        if len(self.result_history) < 3:
            return False, None
        
        last_three = self.result_history[-3:]
        reds = [r for r in last_three if r.result_type == BetikaResultType.RED]
        blacks = [r for r in last_three if r.result_type == BetikaResultType.BLACK]
        
        if len(reds) >= 3:
            return True, BetikaResultType.BLACK
        elif len(blacks) >= 3:
            return True, BetikaResultType.RED
        
        return False, None
    
    def _check_odd_even_streak(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check for odd/even streak in roulette"""
        if len(self.result_history) < 3:
            return False, None
        
        last_three = self.result_history[-3:]
        odds = [r for r in last_three if r.result_type == BetikaResultType.ODD]
        evens = [r for r in last_three if r.result_type == BetikaResultType.EVEN]
        
        if len(odds) >= 3:
            return True, BetikaResultType.EVEN
        elif len(evens) >= 3:
            return True, BetikaResultType.ODD
        
        return False, None
    
    def _check_dozen_pattern(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check for dozen patterns (1-12, 13-24, 25-36)"""
        if len(self.result_history) < 6:
            return False, None
        
        last_six = self.result_history[-6:]
        dozens = [r.result_type for r in last_six if r.result_type in [
            BetikaResultType.DOZEN_1, BetikaResultType.DOZEN_2, BetikaResultType.DOZEN_3
        ]]
        
        if len(dozens) < 6:
            return False, None
        
        # Check if one dozen hasn't appeared in last 6 spins
        dozen_counts = {
            BetikaResultType.DOZEN_1: dozens.count(BetikaResultType.DOZEN_1),
            BetikaResultType.DOZEN_2: dozens.count(BetikaResultType.DOZEN_2),
            BetikaResultType.DOZEN_3: dozens.count(BetikaResultType.DOZEN_3),
        }
        
        for dozen, count in dozen_counts.items():
            if count == 0:
                return True, dozen  # Bet on missing dozen
        
        return False, None
    
    def _check_column_pattern(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check for column patterns"""
        if len(self.result_history) < 6:
            return False, None
        
        last_six = self.result_history[-6:]
        columns = [r.result_type for r in last_six if r.result_type in [
            BetikaResultType.COLUMN_1, BetikaResultType.COLUMN_2, BetikaResultType.COLUMN_3
        ]]
        
        if len(columns) < 6:
            return False, None
        
        # Check if one column hasn't appeared in last 6 spins
        column_counts = {
            BetikaResultType.COLUMN_1: columns.count(BetikaResultType.COLUMN_1),
            BetikaResultType.COLUMN_2: columns.count(BetikaResultType.COLUMN_2),
            BetikaResultType.COLUMN_3: columns.count(BetikaResultType.COLUMN_3),
        }
        
        for column, count in column_counts.items():
            if count == 0:
                return True, column  # Bet on missing column
        
        return False, None
    
    def _check_hot_cold_numbers(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check for hot (frequent) or cold (infrequent) numbers"""
        if len(self.result_history) < 20:
            return False, None
        
        last_twenty = self.result_history[-20:]
        number_frequency = {}
        
        for result in last_twenty:
            if result.number is not None:
                number_frequency[result.number] = number_frequency.get(result.number, 0) + 1
        
        # Find hot numbers (appeared 3+ times)
        hot_numbers = [num for num, count in number_frequency.items() if count >= 3]
        
        if hot_numbers:
            # Bet on the most frequent number's color
            hot_number = max(hot_numbers, key=lambda x: number_frequency[x])
            if hot_number == 0:
                return True, BetikaResultType.ZERO
            elif hot_number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
                return True, BetikaResultType.RED
            else:
                return True, BetikaResultType.BLACK
        
        return False, None
    
    def _check_zero_frequency(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check if zero is due (hasn't appeared in many spins)"""
        if len(self.result_history) < 25:
            return False, None
        
        last_twenty_five = self.result_history[-25:]
        zero_count = sum(1 for r in last_twenty_five if r.result_type == BetikaResultType.ZERO)
        
        if zero_count == 0:
            return True, BetikaResultType.ZERO
        
        return False, None
    
    def _check_sector_pattern(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check for sector patterns (groups of numbers on wheel)"""
        if len(self.result_history) < 5:
            return False, None
        
        last_five = self.result_history[-5:]
        sectors = []
        
        for result in last_five:
            if result.number is not None:
                if result.number in [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36]:
                    sectors.append("sector_1")
                elif result.number in [11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9]:
                    sectors.append("sector_2")
                else:
                    sectors.append("sector_3")
        
        if len(sectors) >= 5 and len(set(sectors)) == 2:
            # Two sectors only, bet on the missing sector
            all_sectors = {"sector_1", "sector_2", "sector_3"}
            missing_sector = all_sectors - set(sectors)
            if missing_sector:
                # Convert sector to color bet (simplified)
                return True, BetikaResultType.RED if random.random() < 0.5 else BetikaResultType.BLACK
        
        return False, None
    
    def _check_alternating_pattern(self) -> tuple[bool, Optional[BetikaResultType]]:
        """Check for strong alternating patterns"""
        if len(self.result_history) < 6:
            return False, None
        
        last_six = self.result_history[-6:]
        colors = [r.result_type for r in last_six if r.result_type in [BetikaResultType.RED, BetikaResultType.BLACK]]
        
        if len(colors) >= 6:
            # Check if perfectly alternating
            is_alternating = all(colors[i] != colors[i+1] for i in range(len(colors)-1))
            if is_alternating:
                # Bet that the pattern will break
                return True, colors[-1]  # Bet on last color to repeat
        
        return False, None
    
    def simulate_result(self) -> BetikaGameResult:
        """Simulate a result for testing"""
        if self.game_type == BetikaGameType.AVIATOR:
            # Simulate Aviator crash multiplier
            multiplier = random.uniform(1.0, 20.0)
            if multiplier < 2.0:
                result_type = BetikaResultType.CRASH_UNDER_2X
            elif multiplier < 5.0:
                result_type = BetikaResultType.CRASH_2X_TO_5X
            elif multiplier < 10.0:
                result_type = BetikaResultType.CRASH_5X_TO_10X
            else:
                result_type = BetikaResultType.CRASH_OVER_10X
            
            return BetikaGameResult(self.game_type, result_type, multiplier)
        
        elif self.game_type in [BetikaGameType.ROULETTE, BetikaGameType.MEGA_ROULETTE]:
            # Simulate realistic roulette result
            number = random.randint(0, 36)
            
            # Determine result type based on number
            if number == 0:
                result_type = BetikaResultType.ZERO
            else:
                # Color
                if number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
                    color = BetikaResultType.RED
                else:
                    color = BetikaResultType.BLACK
                
                # Odd/Even
                if number % 2 == 1:
                    odd_even = BetikaResultType.ODD
                else:
                    odd_even = BetikaResultType.EVEN
                
                # Low/High
                if 1 <= number <= 18:
                    low_high = BetikaResultType.LOW
                else:
                    low_high = BetikaResultType.HIGH
                
                # Dozen
                if 1 <= number <= 12:
                    dozen = BetikaResultType.DOZEN_1
                elif 13 <= number <= 24:
                    dozen = BetikaResultType.DOZEN_2
                else:
                    dozen = BetikaResultType.DOZEN_3
                
                # Column
                if number % 3 == 1:
                    column = BetikaResultType.COLUMN_1
                elif number % 3 == 2:
                    column = BetikaResultType.COLUMN_2
                else:
                    column = BetikaResultType.COLUMN_3
                
                # Use color as primary result type for simplicity
                result_type = color
            
            return BetikaGameResult(self.game_type, result_type, number)
        
        # Default simulation
        result_type = random.choice(list(BetikaResultType))
        return BetikaGameResult(self.game_type, result_type)
