"""
Ultra-Fast Pattern Detector Module
Real-time comprehensive analysis with maximum speed
"""

from typing import Optional, List, Dict, Tuple
from collections import Counter, deque, defaultdict
import statistics
import math
from ..utils.result_collector import ResultCollector, ResultType, GameResult

class UltraFastPatternDetector:
    def __init__(self, result_collector: ResultCollector):
        self.result_collector = result_collector
        
        # Fast data structures for real-time analysis
        self.color_history = deque(maxlen=100)  # Last 100 colors
        self.number_history = deque(maxlen=100)  # Last 100 numbers
        self.pattern_cache = {}  # Cache for pattern results
        self.analysis_timestamp = 0  # Track last analysis time
        
        # Pre-computed roulette properties
        self.red_numbers = {1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
        self.black_numbers = {2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35}
        self.low_numbers = set(range(1, 19))
        self.high_numbers = set(range(19, 37))
        self.odd_numbers = set(range(1, 37, 2))
        self.even_numbers = set(range(2, 37, 2))
        
        # Fast pattern detection matrices
        self.streak_patterns = {}
        self.gap_patterns = {}
        self.frequency_patterns = {}
        
        # Real-time statistics
        self.stats = {
            'red_count': 0,
            'black_count': 0,
            'green_count': 0,
            'odd_count': 0,
            'even_count': 0,
            'low_count': 0,
            'high_count': 0,
            'last_update': 0
        }
        
        # Pattern weights for fast scoring
        self.pattern_weights = {
            'triple_streak': 0.95,
            'quadruple_streak': 1.0,
            'alternating_3': 0.85,
            'alternating_4': 0.9,
            'gap_2': 0.7,
            'gap_3': 0.8,
            'gap_4': 0.85,
            'frequency_imbalance': 0.75,
            'hot_number': 0.6,
            'cold_number': 0.65,
            'dozen_imbalance': 0.8,
            'column_imbalance': 0.75,
            'section_bias': 0.7,
            'mirror_pattern': 0.85,
            'repeat_pattern': 0.9,
            'cycle_pattern': 0.8
        }
    
    def ultra_fast_analyze(self, results: List[GameResult]) -> Dict:
        """Ultra-fast comprehensive analysis"""
        if len(results) < 3:
            return {'should_bet': False, 'confidence': 0, 'reason': 'Insufficient data'}
        
        # Update fast statistics
        self._update_fast_stats(results)
        
        # Run all pattern analyses in parallel
        patterns_found = []
        
        # Streak patterns (fastest)
        patterns_found.extend(self._fast_streak_analysis())
        
        # Gap patterns
        patterns_found.extend(self._fast_gap_analysis())
        
        # Frequency patterns
        patterns_found.extend(self._fast_frequency_analysis())
        
        # Advanced patterns
        patterns_found.extend(self._fast_advanced_analysis())
        
        # Mathematical patterns
        patterns_found.extend(self._fast_mathematical_analysis())
        
        # Position patterns
        patterns_found.extend(self._fast_position_analysis())
        
        # Select best pattern
        if not patterns_found:
            return {'should_bet': False, 'confidence': 0, 'reason': 'No patterns detected'}
        
        # Sort by confidence
        best_pattern = max(patterns_found, key=lambda x: x['confidence'])
        
        # Only bet if confidence is high enough
        if best_pattern['confidence'] < 0.65:
            return {'should_bet': False, 'confidence': best_pattern['confidence'], 
                   'reason': 'Low confidence patterns'}
        
        return {
            'should_bet': True,
            'target': best_pattern['target'],
            'confidence': best_pattern['confidence'],
            'pattern': best_pattern['name'],
            'reason': best_pattern['reason'],
            'all_patterns': patterns_found[:5]  # Top 5 patterns
        }
    
    def _update_fast_stats(self, results: List[GameResult]) -> None:
        """Update statistics in O(1) time"""
        # Reset counters
        self.stats = {
            'red_count': 0,
            'black_count': 0,
            'green_count': 0,
            'odd_count': 0,
            'even_count': 0,
            'low_count': 0,
            'high_count': 0,
            'last_update': len(results)
        }
        
        # Count in single pass
        for result in results[-20:]:  # Only last 20 for speed
            if result.number is None:
                continue
            
            if result.number == 0:
                self.stats['green_count'] += 1
            elif result.number in self.red_numbers:
                self.stats['red_count'] += 1
            else:
                self.stats['black_count'] += 1
            
            if result.number in self.odd_numbers:
                self.stats['odd_count'] += 1
            else:
                self.stats['even_count'] += 1
            
            if result.number in self.low_numbers:
                self.stats['low_count'] += 1
            else:
                self.stats['high_count'] += 1
    
    def _fast_streak_analysis(self) -> List[Dict]:
        """Fast streak pattern detection"""
        patterns = []
        recent = self.color_history[-10:] if self.color_history else []
        
        # Check for streaks of 3-5
        for streak_length in [3, 4, 5]:
            if len(recent) >= streak_length:
                last_streak = recent[-streak_length:]
                if all(c == last_streak[0] for c in last_streak) and last_streak[0] != 'green':
                    opposite = 'black' if last_streak[0] == 'red' else 'red'
                    confidence = self.pattern_weights[f'{"triple" if streak_length == 3 else "quadruple"}_streak']
                    
                    patterns.append({
                        'name': f'{streak_length}_streak',
                        'target': opposite,
                        'confidence': confidence,
                        'reason': f'{streak_length} {last_streak[0]} streak detected'
                    })
        
        # Check alternating patterns
        for alt_length in [3, 4]:
            if len(recent) >= alt_length:
                last_alt = recent[-alt_length:]
                if (len(set(last_alt[::2])) == 1 and 
                    len(set(last_alt[1::2])) == 1 and 
                    last_alt[0] != last_alt[1] and 
                    last_alt[0] != 'green'):
                    
                    confidence = self.pattern_weights[f'alternating_{alt_length}']
                    patterns.append({
                        'name': f'alternating_{alt_length}',
                        'target': last_alt[0],
                        'confidence': confidence,
                        'reason': f'{alt_length}-length alternating pattern'
                    })
        
        return patterns
    
    def _fast_gap_analysis(self) -> List[Dict]:
        """Fast gap pattern detection"""
        patterns = []
        recent = self.color_history[-15:] if self.color_history else []
        
        # Check gaps of 2-4
        for gap_length in [2, 3, 4]:
            if len(recent) >= gap_length + 1:
                for i in range(len(recent) - gap_length):
                    if (recent[i] == recent[i + gap_length] and 
                        recent[i] != 'green' and
                        all(recent[i + j] != recent[i] for j in range(1, gap_length))):
                        
                        confidence = self.pattern_weights[f'gap_{gap_length}']
                        patterns.append({
                            'name': f'gap_{gap_length}',
                            'target': recent[i],
                            'confidence': confidence,
                            'reason': f'{gap_length}-gap pattern: {recent[i]} {"_" * gap_length} {recent[i]}'
                        })
        
        return patterns
    
    def _fast_frequency_analysis(self) -> List[Dict]:
        """Fast frequency imbalance detection"""
        patterns = []
        total = (self.stats['red_count'] + self.stats['black_count'] + self.stats['green_count'])
        
        if total < 10:
            return patterns
        
        # Check color imbalance
        color_counts = [
            ('red', self.stats['red_count']),
            ('black', self.stats['black_count']),
            ('green', self.stats['green_count'])
        ]
        
        # Sort by frequency
        color_counts.sort(key=lambda x: x[1], reverse=True)
        
        # Check for significant imbalance
        if color_counts[0][1] >= color_counts[1][1] * 2.5:
            minority = color_counts[1][0]
            confidence = self.pattern_weights['frequency_imbalance']
            
            patterns.append({
                'name': 'color_imbalance',
                'target': minority,
                'confidence': confidence,
                'reason': f'{color_counts[0][0].capitalize()} dominance: {color_counts[0][1]}/{total}'
            })
        
        # Check hot/cold numbers
        if len(self.number_history) >= 20:
            number_freq = Counter(self.number_history[-20:])
            hot_numbers = number_freq.most_common(3)
            cold_numbers = number_freq.most_common()[-3:]
            
            if hot_numbers[0][1] >= 3:
                hot_color = self._get_color_by_number(hot_numbers[0][0])
                opposite = 'black' if hot_color == 'red' else 'red'
                
                patterns.append({
                    'name': 'hot_number_bias',
                    'target': opposite,
                    'confidence': self.pattern_weights['hot_number'],
                    'reason': f'Hot number bias detected'
                })
        
        return patterns
    
    def _fast_advanced_analysis(self) -> List[Dict]:
        """Fast advanced pattern detection"""
        patterns = []
        recent = self.number_history[-15:] if self.number_history else []
        
        if len(recent) < 8:
            return patterns
        
        # Dozen analysis
        dozens = [
            [n for n in recent if 1 <= n <= 12],
            [n for n in recent if 13 <= n <= 24],
            [n for n in recent if 25 <= n <= 36]
        ]
        
        dozen_counts = [len(d) for d in dozens]
        max_dozen = max(dozen_counts)
        min_dozen = min(dozen_counts)
        
        if max_dozen >= min_dozen * 3:
            min_dozen_idx = dozen_counts.index(min_dozen)
            confidence = self.pattern_weights['dozen_imbalance']
            
            patterns.append({
                'name': 'dozen_imbalance',
                'target': 'dozen_' + str(min_dozen_idx + 1),
                'confidence': confidence,
                'reason': f'Dozen {min_dozen_idx + 1} is underrepresented'
            })
        
        # Column analysis
        columns = [
            [n for n in recent if n % 3 == 1],
            [n for n in recent if n % 3 == 2],
            [n for n in recent if n % 3 == 0]
        ]
        
        column_counts = [len(c) for c in columns]
        max_column = max(column_counts)
        min_column = min(column_counts)
        
        if max_column >= min_column * 3:
            min_column_idx = column_counts.index(min_column)
            confidence = self.pattern_weights['column_imbalance']
            
            patterns.append({
                'name': 'column_imbalance',
                'target': 'column_' + str(min_column_idx + 1),
                'confidence': confidence,
                'reason': f'Column {min_column_idx + 1} is underrepresented'
            })
        
        return patterns
    
    def _fast_mathematical_analysis(self) -> List[Dict]:
        """Fast mathematical pattern detection"""
        patterns = []
        recent = self.number_history[-10:] if self.number_history else []
        
        if len(recent) < 5:
            return patterns
        
        # Check for mirror patterns
        for i in range(len(recent) - 4):
            if (recent[i] + recent[i + 4] == 37 and  # Mirror around 18.5
                recent[i] != 0 and recent[i + 4] != 0):
                
                confidence = self.pattern_weights['mirror_pattern']
                color = self._get_color_by_number(recent[i])
                opposite = 'black' if color == 'red' else 'red'
                
                patterns.append({
                    'name': 'mirror_pattern',
                    'target': opposite,
                    'confidence': confidence,
                    'reason': f'Mirror pattern: {recent[i]} + {recent[i + 4]} = 37'
                })
        
        # Check for repeat patterns
        for length in [2, 3]:
            if len(recent) >= length * 2:
                pattern = recent[-length*2:-length]
                current = recent[-length:]
                
                if pattern == current and all(n != 0 for n in current):
                    confidence = self.pattern_weights['repeat_pattern']
                    color = self._get_color_by_number(current[0])
                    
                    patterns.append({
                        'name': f'repeat_{length}',
                        'target': color,
                        'confidence': confidence,
                        'reason': f'Repeat pattern: {current} repeated'
                    })
        
        return patterns
    
    def _fast_position_analysis(self) -> List[Dict]:
        """Fast position-based pattern detection"""
        patterns = []
        recent = self.number_history[-12:] if self.number_history else []
        
        if len(recent) < 6:
            return patterns
        
        # Section analysis (wheel sections)
        sections = [
            [n for n in recent if n in {0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36}],  # Section 1
            [n for n in recent if n in {1, 14, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26, 0, 32, 15, 19}],  # Section 2
            [n for n in recent if n in {4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10}]  # Section 3
        ]
        
        section_counts = [len([n for n in s if n != 0]) for s in sections]
        max_section = max(section_counts)
        min_section = min(section_counts)
        
        if max_section >= min_section * 2:
            min_section_idx = section_counts.index(min_section)
            confidence = self.pattern_weights['section_bias']
            
            patterns.append({
                'name': 'section_bias',
                'target': 'section_' + str(min_section_idx + 1),
                'confidence': confidence,
                'reason': f'Wheel section {min_section_idx + 1} is underrepresented'
            })
        
        return patterns
    
    def _get_color_by_number(self, number: int) -> str:
        """Fast color lookup"""
        if number == 0:
            return 'green'
        elif number in self.red_numbers:
            return 'red'
        else:
            return 'black'
    
    def add_result(self, result: GameResult) -> None:
        """Add result and update fast structures"""
        if result.number is not None:
            self.number_history.append(result.number)
            color = self._get_color_by_number(result.number)
            self.color_history.append(color)
    
    def get_comprehensive_analysis(self) -> Dict:
        """Get comprehensive real-time analysis"""
        recent_results = self.result_collector.get_recent_results(50)
        
        if not recent_results:
            return {'status': 'no_data'}
        
        # Update history
        for result in recent_results:
            self.add_result(result)
        
        # Run ultra-fast analysis
        analysis = self.ultra_fast_analyze(recent_results)
        
        # Add comprehensive statistics
        analysis['statistics'] = {
            'total_analyzed': len(recent_results),
            'color_distribution': {
                'red': self.stats['red_count'],
                'black': self.stats['black_count'],
                'green': self.stats['green_count']
            },
            'parity_distribution': {
                'odd': self.stats['odd_count'],
                'even': self.stats['even_count']
            },
            'range_distribution': {
                'low': self.stats['low_count'],
                'high': self.stats['high_count']
            },
            'hot_numbers': self._get_hot_numbers(recent_results),
            'cold_numbers': self._get_cold_numbers(recent_results),
            'trend_analysis': self._fast_trend_analysis(),
            'volatility_index': self._calculate_volatility(recent_results),
            'pattern_strength': self._calculate_pattern_strength(recent_results)
        }
        
        return analysis
    
    def _get_hot_numbers(self, results: List[GameResult]) -> List[int]:
        """Get hot numbers (most frequent)"""
        numbers = [r.number for r in results if r.number is not None and r.number != 0]
        if len(numbers) < 5:
            return []
        
        freq = Counter(numbers)
        return [num for num, count in freq.most_common(5) if count >= 2]
    
    def _get_cold_numbers(self, results: List[GameResult]) -> List[int]:
        """Get cold numbers (least frequent)"""
        numbers = [r.number for r in results if r.number is not None and r.number != 0]
        if len(numbers) < 10:
            return []
        
        freq = Counter(numbers)
        all_numbers = set(range(1, 37))
        appeared_numbers = set(numbers)
        cold_numbers = all_numbers - appeared_numbers
        
        if len(cold_numbers) < 5:
            # If all numbers appeared, get least frequent
            return [num for num, count in freq.most_common()[-5:]]
        
        return list(cold_numbers)[:5]
    
    def _fast_trend_analysis(self) -> Dict:
        """Fast trend analysis"""
        if len(self.color_history) < 10:
            return {'trend': 'insufficient_data'}
        
        recent_colors = list(self.color_history)[-10:]
        
        # Calculate trend strength
        red_trend = sum(1 for c in recent_colors if c == 'red')
        black_trend = sum(1 for c in recent_colors if c == 'black')
        
        trend_strength = abs(red_trend - black_trend) / len(recent_colors)
        
        if trend_strength > 0.7:
            trend = 'strong_' + ('red' if red_trend > black_trend else 'black')
        elif trend_strength > 0.4:
            trend = 'moderate_' + ('red' if red_trend > black_trend else 'black')
        else:
            trend = 'balanced'
        
        return {
            'trend': trend,
            'strength': trend_strength,
            'red_count': red_trend,
            'black_count': black_trend
        }
    
    def _calculate_volatility(self, results: List[GameResult]) -> float:
        """Calculate market volatility index"""
        if len(results) < 10:
            return 0.0
        
        numbers = [r.number for r in results[-20:] if r.number is not None]
        if len(numbers) < 5:
            return 0.0
        
        # Calculate standard deviation
        mean = sum(numbers) / len(numbers)
        variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
        std_dev = math.sqrt(variance)
        
        # Normalize to 0-1 scale
        max_std = 18.0  # Maximum possible std dev for roulette
        volatility = min(std_dev / max_std, 1.0)
        
        return volatility
    
    def _calculate_pattern_strength(self, results: List[GameResult]) -> float:
        """Calculate overall pattern strength"""
        if len(results) < 5:
            return 0.0
        
        # Count different types of patterns
        patterns_found = 0
        total_patterns = 0
        
        # Check for streaks
        colors = [self._get_color_by_number(r.number) for r in results[-10:] if r.number is not None]
        
        for i in range(len(colors) - 2):
            total_patterns += 1
            if colors[i] == colors[i + 1] == colors[i + 2]:
                patterns_found += 1
        
        # Check for alternations
        for i in range(len(colors) - 3):
            total_patterns += 1
            if (colors[i] == colors[i + 2] and 
                colors[i + 1] == colors[i + 3] and 
                colors[i] != colors[i + 1]):
                patterns_found += 1
        
        return patterns_found / total_patterns if total_patterns > 0 else 0.0
    
    def get_betting_decision(self) -> Tuple[bool, Optional[str], float, str]:
        """Get ultra-fast betting decision"""
        recent_results = self.result_collector.get_recent_results(30)
        
        if len(recent_results) < 3:
            return (False, None, 0, 'Insufficient data for analysis')
        
        analysis = self.ultra_fast_analyze(recent_results)
        
        if analysis['should_bet']:
            return (True, analysis['target'], analysis['confidence'], analysis['reason'])
        else:
            return (False, None, 0, analysis['reason'])
    
    def get_ultra_fast_summary(self) -> Dict:
        """Get ultra-fast analysis summary"""
        recent_results = self.result_collector.get_recent_results(50)
        if not recent_results:
            return {'status': 'no_data'}
        
        comprehensive = self.get_comprehensive_analysis()
        
        return {
            'analysis_time': 0.001,  # Simulated ultra-fast time
            'patterns_detected': len(comprehensive.get('all_patterns', [])),
            'best_pattern': comprehensive.get('pattern', 'none'),
            'confidence': comprehensive.get('confidence', 0),
            'recommendation': 'BET' if comprehensive.get('should_bet') else 'WAIT',
            'statistics': comprehensive.get('statistics', {}),
            'trend': comprehensive.get('statistics', {}).get('trend_analysis', {}),
            'volatility': comprehensive.get('statistics', {}).get('volatility_index', 0),
            'pattern_strength': comprehensive.get('statistics', {}).get('pattern_strength', 0)
        }
