"""
Advanced Pattern Detector Module
Implements sophisticated pattern recognition for better betting decisions
"""

from typing import Optional, List, Dict, Tuple
from collections import Counter, deque
from ..utils.result_collector import ResultCollector, ResultType, GameResult

class AdvancedPatternDetector:
    def __init__(self, result_collector: ResultCollector):
        self.result_collector = result_collector
        self.history = deque(maxlen=50)  # Keep last 50 results for analysis
        self.color_streaks = {'red': 0, 'black': 0, 'green': 0}
        self.last_colors = deque(maxlen=20)
        
        # Advanced pattern rules
        self.pattern_rules = {
            # Streak patterns
            'triple_streak': self.check_triple_streak,
            'double_streak': self.check_double_streak,
            'alternating': self.check_alternating_pattern,
            
            # Gap patterns
            'gap_two': self.check_gap_two,
            'gap_three': self.check_gap_three,
            
            # Frequency patterns
            'hot_cold': self.check_hot_cold_numbers,
            'color_balance': self.check_color_balance,
            
            # Advanced patterns
            'zigzag': self.check_zigzag_pattern,
            'cluster': self.check_cluster_pattern,
            'delayed': self.check_delayed_pattern
        }
        
        # Confidence weights for each pattern
        self.pattern_weights = {
            'triple_streak': 0.9,
            'double_streak': 0.7,
            'alternating': 0.6,
            'gap_two': 0.5,
            'gap_three': 0.8,
            'hot_cold': 0.4,
            'color_balance': 0.6,
            'zigzag': 0.7,
            'cluster': 0.5,
            'delayed': 0.8
        }
    
    def analyze_patterns(self) -> Dict:
        """Analyze all patterns and return betting decision"""
        recent_results = self.result_collector.get_recent_results(20)
        if len(recent_results) < 5:
            return {'should_bet': False, 'confidence': 0, 'reason': 'Insufficient data'}
        
        pattern_scores = {}
        
        # Check each pattern type
        for pattern_name, check_func in self.pattern_rules.items():
            try:
                result = check_func(recent_results)
                if result['valid']:
                    confidence = result['confidence'] * self.pattern_weights[pattern_name]
                    pattern_scores[pattern_name] = {
                        'target': result['target'],
                        'confidence': confidence,
                        'reason': result['reason']
                    }
            except Exception as e:
                print(f"Error in pattern {pattern_name}: {e}")
                continue
        
        # Find best pattern
        if not pattern_scores:
            return {'should_bet': False, 'confidence': 0, 'reason': 'No strong patterns detected'}
        
        best_pattern = max(pattern_scores.items(), key=lambda x: x[1]['confidence'])
        pattern_name, pattern_data = best_pattern
        
        # Only bet if confidence is high enough
        if pattern_data['confidence'] < 0.6:
            return {'should_bet': False, 'confidence': pattern_data['confidence'], 
                   'reason': 'Low confidence patterns'}
        
        return {
            'should_bet': True,
            'target': pattern_data['target'],
            'confidence': pattern_data['confidence'],
            'pattern': pattern_name,
            'reason': pattern_data['reason']
        }
    
    def check_triple_streak(self, results: List[GameResult]) -> Dict:
        """Check for 3 consecutive same colors"""
        if len(results) < 3:
            return {'valid': False}
        
        last_three = results[-3:]
        colors = [self.get_color(r) for r in last_three]
        
        if colors[0] == colors[1] == colors[2] and colors[0] != 'green':
            # Bet opposite after 3 streaks
            opposite = 'black' if colors[0] == 'red' else 'red'
            return {
                'valid': True,
                'target': opposite,
                'confidence': 0.85,
                'reason': f'Three {colors[0]} streak detected'
            }
        
        return {'valid': False}
    
    def check_double_streak(self, results: List[GameResult]) -> Dict:
        """Check for 2 consecutive same colors"""
        if len(results) < 2:
            return {'valid': False}
        
        last_two = results[-2:]
        colors = [self.get_color(r) for r in last_two]
        
        if colors[0] == colors[1] and colors[0] != 'green':
            # Bet opposite after 2 streaks (less aggressive)
            opposite = 'black' if colors[0] == 'red' else 'red'
            return {
                'valid': True,
                'target': opposite,
                'confidence': 0.6,
                'reason': f'Two {colors[0]} streak detected'
            }
        
        return {'valid': False}
    
    def check_alternating_pattern(self, results: List[GameResult]) -> Dict:
        """Check for alternating pattern"""
        if len(results) < 4:
            return {'valid': False}
        
        last_four = results[-4:]
        colors = [self.get_color(r) for r in last_four]
        
        # Check if alternating (red-black-red-black or black-red-black-red)
        if (colors[0] == colors[2] and colors[1] == colors[3] and 
            colors[0] != colors[1] and colors[0] != 'green' and colors[1] != 'green'):
            # Continue the alternation
            return {
                'valid': True,
                'target': colors[0],
                'confidence': 0.7,
                'reason': 'Alternating pattern detected'
            }
        
        return {'valid': False}
    
    def check_gap_two(self, results: List[GameResult]) -> Dict:
        """Check for gap of 2 between same colors"""
        if len(results) < 3:
            return {'valid': False}
        
        last_three = results[-3:]
        colors = [self.get_color(r) for r in last_three]
        
        if colors[0] == colors[2] and colors[0] != 'green' and colors[1] != colors[0]:
            return {
                'valid': True,
                'target': colors[0],
                'confidence': 0.5,
                'reason': f'Gap pattern: {colors[0]} _ {colors[0]}'
            }
        
        return {'valid': False}
    
    def check_gap_three(self, results: List[GameResult]) -> Dict:
        """Check for gap of 3 between same colors"""
        if len(results) < 4:
            return {'valid': False}
        
        last_four = results[-4:]
        colors = [self.get_color(r) for r in last_four]
        
        if (colors[0] == colors[3] and colors[0] != 'green' and 
            colors[1] != colors[0] and colors[2] != colors[0]):
            return {
                'valid': True,
                'target': colors[0],
                'confidence': 0.8,
                'reason': f'Gap pattern: {colors[0]} ___ {colors[0]}'
            }
        
        return {'valid': False}
    
    def check_hot_cold_numbers(self, results: List[GameResult]) -> Dict:
        """Check hot and cold numbers"""
        if len(results) < 10:
            return {'valid': False}
        
        # Count frequency of numbers in last 10 results
        numbers = [r.number for r in results[-10:] if r.number is not None]
        if len(numbers) < 5:
            return {'valid': False}
        
        # Check if any color is dominating
        colors = [self.get_color_by_number(n) for n in numbers]
        color_count = Counter(colors)
        
        # Remove green from analysis
        if 'green' in color_count:
            del color_count['green']
        
        if not color_count:
            return {'valid': False}
        
        # If one color appears 70%+ of time, bet the other
        total = sum(color_count.values())
        for color, count in color_count.items():
            if count / total >= 0.7:
                opposite = 'black' if color == 'red' else 'red'
                return {
                    'valid': True,
                    'target': opposite,
                    'confidence': 0.6,
                    'reason': f'{color.capitalize()} dominance detected ({count}/{total})'
                }
        
        return {'valid': False}
    
    def check_color_balance(self, results: List[GameResult]) -> Dict:
        """Check for color imbalance"""
        if len(results) < 15:
            return {'valid': False}
        
        # Count colors in last 15 results
        colors = [self.get_color(r) for r in results[-15:]]
        color_count = Counter(colors)
        
        # Remove green
        if 'green' in color_count:
            del color_count['green']
        
        if not color_count or len(color_count) < 2:
            return {'valid': False}
        
        # Check for significant imbalance
        max_color = max(color_count.items(), key=lambda x: x[1])
        min_color = min(color_count.items(), key=lambda x: x[1])
        
        if max_color[1] >= min_color[1] * 3:
            # Bet the minority color
            return {
                'valid': True,
                'target': min_color[0],
                'confidence': 0.6,
                'reason': f'Color imbalance: {min_color[0]} is minority'
            }
        
        return {'valid': False}
    
    def check_zigzag_pattern(self, results: List[GameResult]) -> Dict:
        """Check for zigzag patterns"""
        if len(results) < 6:
            return {'valid': False}
        
        last_six = results[-6:]
        colors = [self.get_color(r) for r in last_six]
        
        # Pattern like: red-black-red-black-red-black
        if (colors[0] == colors[2] == colors[4] and 
            colors[1] == colors[3] == colors[5] and 
            colors[0] != colors[1] and 
            colors[0] != 'green' and colors[1] != 'green'):
            return {
                'valid': True,
                'target': colors[1],
                'confidence': 0.7,
                'reason': 'Zigzag pattern detected'
            }
        
        return {'valid': False}
    
    def check_cluster_pattern(self, results: List[GameResult]) -> Dict:
        """Check for clustering patterns"""
        if len(results) < 8:
            return {'valid': False}
        
        last_eight = results[-8:]
        colors = [self.get_color(r) for r in last_eight]
        
        # Look for clusters like: red-red-black-black-red-red
        for i in range(len(colors) - 4):
            if (colors[i] == colors[i+1] and 
                colors[i+2] == colors[i+3] and 
                colors[i] == colors[i+4] and 
                colors[i] != 'green'):
                return {
                    'valid': True,
                    'target': colors[i],
                    'confidence': 0.5,
                    'reason': 'Cluster pattern detected'
                }
        
        return {'valid': False}
    
    def check_delayed_pattern(self, results: List[GameResult]) -> Dict:
        """Check for delayed patterns (gap of 4+)"""
        if len(results) < 5:
            return {'valid': False}
        
        last_five = results[-5:]
        colors = [self.get_color(r) for r in last_five]
        
        # Check if first and last are same with gap in between
        if (colors[0] == colors[4] and colors[0] != 'green' and
            all(c != colors[0] for c in colors[1:4])):
            return {
                'valid': True,
                'target': colors[0],
                'confidence': 0.8,
                'reason': f'Delayed pattern: {colors[0]} ____ {colors[0]}'
            }
        
        return {'valid': False}
    
    def get_color(self, result: GameResult) -> str:
        """Get color from result"""
        if result.number is None:
            return self.get_color_from_type(result.result_type)
        return self.get_color_by_number(result.number)
    
    def get_color_by_number(self, number: int) -> str:
        """Get color by roulette number"""
        if number == 0:
            return 'green'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def get_color_from_type(self, result_type: ResultType) -> str:
        """Get color from result type"""
        if result_type == ResultType.ZERO:
            return 'green'
        elif result_type == ResultType.RED:
            return 'red'
        elif result_type == ResultType.BLACK:
            return 'black'
        elif result_type == ResultType.ODD:
            return 'red'  # Simplified
        elif result_type == ResultType.EVEN:
            return 'black'  # Simplified
        else:
            return 'unknown'
    
    def get_betting_decision(self) -> Tuple[bool, Optional[str], float, str]:
        """
        Returns tuple of (should_bet, target, confidence, reason)
        """
        analysis = self.analyze_patterns()
        
        if analysis['should_bet']:
            return (True, analysis['target'], analysis['confidence'], analysis['reason'])
        else:
            return (False, None, 0, analysis['reason'])
    
    def get_pattern_summary(self) -> Dict:
        """Get summary of detected patterns"""
        recent_results = self.result_collector.get_recent_results(20)
        
        summary = {
            'total_patterns': 0,
            'active_patterns': [],
            'best_pattern': None,
            'confidence': 0
        }
        
        pattern_scores = {}
        
        for pattern_name, check_func in self.pattern_rules.items():
            try:
                result = check_func(recent_results)
                if result['valid']:
                    confidence = result['confidence'] * self.pattern_weights[pattern_name]
                    pattern_scores[pattern_name] = {
                        'target': result['target'],
                        'confidence': confidence,
                        'reason': result['reason']
                    }
                    summary['active_patterns'].append({
                        'name': pattern_name,
                        'target': result['target'],
                        'confidence': confidence,
                        'reason': result['reason']
                    })
            except:
                continue
        
        summary['total_patterns'] = len(summary['active_patterns'])
        
        if pattern_scores:
            best = max(pattern_scores.items(), key=lambda x: x[1]['confidence'])
            summary['best_pattern'] = best[0]
            summary['confidence'] = best[1]['confidence']
        
        return summary
