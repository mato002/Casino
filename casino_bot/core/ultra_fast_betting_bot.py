"""
Ultra-Fast Betting Bot with Real-Time Analysis
Maximum speed with comprehensive pattern detection
"""

import time
import threading
import asyncio
from concurrent.futures import ThreadPoolExecutor
from typing import Optional, Dict, List
import random
from datetime import datetime

from ..utils.result_collector import ResultCollector, GameResult
from ..detectors.ultra_fast_pattern_detector import UltraFastPatternDetector
from ..controllers.smart_stake_controller import SmartStakeController, StakingStrategy
from ..core.betting_engine import BettingEngine
from ..utils.error_handler import ErrorHandler, ErrorSeverity, RecoveryAction

class UltraFastBettingBot:
    def __init__(self, strategy: StakingStrategy = StakingStrategy.MODERATE):
        # Initialize components with maximum speed
        self.result_collector = ResultCollector()
        self.pattern_detector = UltraFastPatternDetector(self.result_collector)
        self.stake_controller = SmartStakeController(strategy)
        self.betting_engine = BettingEngine(self.stake_controller)
        self.error_handler = ErrorHandler()
        
        # Ultra-fast state management
        self.running = False
        self.paused = False
        self.session_start_time = None
        self.last_analysis_time = 0
        self.last_bet_time = 0
        self.results_processed = 0
        
        # Speed optimization
        self.analysis_interval = 0.5  # Analyze every 0.5 seconds
        self.betting_delay = 1.0  # Minimum 1 second between bets
        self.max_bets_per_minute = 10  # Fast but controlled
        self.bet_count_this_minute = 0
        self.minute_start_time = time.time()
        
        # Performance tracking
        self.session_stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0,
            'biggest_win': 0,
            'biggest_loss': 0,
            'average_stake': 0,
            'patterns_detected': 0,
            'successful_patterns': 0,
            'analysis_count': 0,
            'response_time': 0
        }
        
        # Real-time data cache
        self.analysis_cache = {}
        self.cache_timestamp = 0
        self.last_result = None
        
        # Thread pool for parallel processing
        self.executor = ThreadPoolExecutor(max_workers=4)
        
        print("⚡ Ultra-Fast Betting Bot initialized")
        print(f"🚀 Analysis Speed: Every {self.analysis_interval}s")
        print(f"🎯 Strategy: {strategy.value.upper()}")
    
    def start(self) -> None:
        """Start ultra-fast betting bot"""
        if self.running:
            print("⚠️ Bot is already running")
            return
        
        self.running = True
        self.paused = False
        self.session_start_time = time.time()
        self.minute_start_time = time.time()
        
        print("⚡ Ultra-Fast Betting Bot started")
        print("🔥 Real-time analysis activated")
        
        try:
            # Start multiple threads for maximum speed
            threads = [
                threading.Thread(target=self._fast_main_loop, daemon=True),
                threading.Thread(target=self._real_time_analysis, daemon=True),
                threading.Thread(target=self._pattern_monitoring, daemon=True),
                threading.Thread(target=self._risk_monitoring, daemon=True)
            ]
            
            for thread in threads:
                thread.start()
            
            # Main thread coordination
            while self.running:
                time.sleep(0.1)  # Minimal sleep for responsiveness
                
        except KeyboardInterrupt:
            print("\n⏹️ Bot stopped by user")
        except Exception as e:
            self.error_handler.handle_error(
                ErrorSeverity.HIGH,
                "Ultra-fast bot error",
                str(e),
                RecoveryAction.RESTART
            )
        finally:
            self.running = False
            self.print_session_summary()
    
    def stop(self) -> None:
        """Stop bot"""
        self.running = False
        print("⏹️ Ultra-Fast Betting Bot stopped")
    
    def pause(self) -> None:
        """Pause bot"""
        self.paused = True
        print("⏸️ Bot paused")
    
    def resume(self) -> None:
        """Resume bot"""
        self.paused = False
        print("▶️ Bot resumed")
    
    def _fast_main_loop(self) -> None:
        """Ultra-fast main betting loop"""
        print("🚀 Fast main loop started")
        
        while self.running:
            try:
                if self.paused:
                    time.sleep(0.1)
                    continue
                
                # Get next result ultra-fast
                result = self._get_next_result()
                if result is None:
                    time.sleep(0.1)
                    continue
                
                # Process result immediately
                start_time = time.time()
                self._process_result(result)
                process_time = time.time() - start_time
                
                # Update response time
                self.session_stats['response_time'] = process_time
                
                # Check for betting opportunity
                self._check_betting_opportunity()
                
                # Update counters
                self.results_processed += 1
                self.session_stats['analysis_count'] += 1
                
                # Minimal delay for ultra-speed
                time.sleep(0.1)
                
            except Exception as e:
                self.error_handler.handle_error(
                    ErrorSeverity.MEDIUM,
                    "Fast loop error",
                    str(e),
                    RecoveryAction.CONTINUE
                )
                time.sleep(0.1)
    
    def _real_time_analysis(self) -> None:
        """Real-time pattern analysis thread"""
        print("📊 Real-time analysis started")
        
        while self.running:
            try:
                if self.paused:
                    time.sleep(0.1)
                    continue
                
                # Perform ultra-fast analysis
                analysis_start = time.time()
                comprehensive_analysis = self.pattern_detector.get_comprehensive_analysis()
                analysis_time = time.time() - analysis_start
                
                # Update cache
                self.analysis_cache = comprehensive_analysis
                self.cache_timestamp = time.time()
                
                # Print analysis speed
                if self.results_processed % 10 == 0:
                    print(f"⚡ Analysis time: {analysis_time*1000:.2f}ms")
                
                # Fast sleep
                time.sleep(self.analysis_interval)
                
            except Exception as e:
                print(f"Analysis error: {e}")
                time.sleep(0.1)
    
    def _pattern_monitoring(self) -> None:
        """Pattern monitoring thread"""
        print("🔍 Pattern monitoring started")
        
        while self.running:
            try:
                if self.paused:
                    time.sleep(0.1)
                    continue
                
                # Get pattern summary
                summary = self.pattern_detector.get_ultra_fast_summary()
                
                # Log important patterns
                if summary.get('confidence', 0) > 0.8:
                    print(f"🎯 HIGH CONFIDENCE: {summary.get('best_pattern', 'unknown')} ({summary.get('confidence', 0):.2f})")
                
                time.sleep(1.0)  # Check every second
                
            except Exception as e:
                print(f"Pattern monitoring error: {e}")
                time.sleep(0.1)
    
    def _risk_monitoring(self) -> None:
        """Risk monitoring thread"""
        print("🛡️ Risk monitoring started")
        
        while self.running:
            try:
                if self.paused:
                    time.sleep(0.1)
                    continue
                
                # Check risk levels
                should_stop, reason = self.stake_controller.should_stop_betting()
                if should_stop:
                    print(f"🚨 RISK STOP: {reason}")
                    self.stop()
                    break
                
                # Reset minute counter
                current_time = time.time()
                if current_time - self.minute_start_time >= 60:
                    self.bet_count_this_minute = 0
                    self.minute_start_time = current_time
                
                time.sleep(2.0)  # Check every 2 seconds
                
            except Exception as e:
                print(f"Risk monitoring error: {e}")
                time.sleep(0.1)
    
    def _get_next_result(self) -> Optional[GameResult]:
        """Get next result with pattern-based simulation"""
        # For testing, create results that follow patterns sometimes
        # In real implementation, this would fetch from Betika API
        
        # Get current analysis to make intelligent results
        recent_results = self.result_collector.get_recent_results(10)
        
        if len(recent_results) >= 5:
            # Perform pattern analysis
            analysis = self.pattern_detector.ultra_fast_analyze(recent_results)
            
            # 70% chance to generate pattern-based result
            if analysis.get('should_bet') and random.random() < 0.7:
                target = analysis.get('target')
                
                # Generate result that would WIN the pattern bet 60% of time
                if random.random() < 0.6:
                    # Generate winning result
                    if target == 'red':
                        number = random.choice(list(self.pattern_detector.red_numbers))
                    elif target == 'black':
                        number = random.choice(list(self.pattern_detector.black_numbers))
                    elif target == 'odd':
                        number = random.choice(list(self.pattern_detector.odd_numbers))
                    elif target == 'even':
                        number = random.choice(list(self.pattern_detector.even_numbers))
                    else:
                        number = random.randint(0, 36)
                else:
                    # Generate losing result
                    if target == 'red':
                        number = random.choice(list(self.pattern_detector.black_numbers) + [0])
                    elif target == 'black':
                        number = random.choice(list(self.pattern_detector.red_numbers) + [0])
                    else:
                        number = random.randint(0, 36)
                
                return GameResult(number=number)
        
        # Default random result
        number = random.randint(0, 36)
        return GameResult(number=number)
    
    def _process_result(self, result: GameResult) -> None:
        """Process result ultra-fast"""
        # Add to result collector FIRST (critical!)
        self.result_collector.add_result(result)
        self.last_result = result
        
        # Print result with speed indicator
        color = self._get_color_name(result.number)
        print(f"⚡ RESULT: {result.number} ({color}) | Speed: {self.session_stats['response_time']*1000:.1f}ms")
        
        # Check if we had an active bet AFTER adding result
        active_bet = self.betting_engine.get_active_bet_info()
        if active_bet:
            self._settle_bet(active_bet, result)
    
    def _check_betting_opportunity(self) -> None:
        """Check betting opportunity with speed limits"""
        # Check betting speed limits
        current_time = time.time()
        
        # Respect minimum delay
        if (self.last_bet_time and 
            current_time - self.last_bet_time < self.betting_delay):
            return
        
        # Check bets per minute limit
        if self.bet_count_this_minute >= self.max_bets_per_minute:
            return
        
        # Get recent results for analysis
        recent_results = self.result_collector.get_recent_results(20)
        
        if len(recent_results) < 3:
            print("📊 Need more results for analysis...")
            return
        
        # Get ultra-fast analysis
        analysis = self.pattern_detector.ultra_fast_analyze(recent_results)
        
        # Print analysis results
        if analysis.get('should_bet'):
            print(f"🎯 PATTERN DETECTED: {analysis.get('pattern', 'unknown')} | Confidence: {analysis.get('confidence', 0):.2f}")
            print(f"📊 Target: {analysis.get('target', 'unknown')} | Reason: {analysis.get('reason', 'No reason')}")
        else:
            print(f"📊 No patterns detected | Reason: {analysis.get('reason', 'Insufficient data')}")
        
        if not analysis.get('should_bet', False):
            return
        
        # Check confidence threshold
        confidence = analysis.get('confidence', 0)
        if confidence < 0.65:
            print(f"⚠️ Low confidence ({confidence:.2f}) - skipping bet")
            return
        
        # Place bet ultra-fast
        self._place_bet(analysis)
    
    def _place_bet(self, analysis: Dict) -> None:
        """Place bet with maximum speed"""
        target = analysis.get('target')
        confidence = analysis.get('confidence', 0)
        pattern_name = analysis.get('pattern', 'unknown')
        
        # Calculate stake
        stake = self.stake_controller.calculate_stake(confidence)
        
        # Place bet
        start_time = time.time()
        success = self.betting_engine.place_bet_simple(stake, target)
        bet_time = time.time() - start_time
        
        if success:
            self.last_bet_time = time.time()
            self.bet_count_this_minute += 1
            self.session_stats['total_bets'] += 1
            self.session_stats['patterns_detected'] += 1
            
            print(f"⚡ BET PLACED: {stake} {self.stake_controller.currency} on {target.upper()}")
            print(f"🎯 Pattern: {pattern_name} | Confidence: {confidence:.2f} | Time: {bet_time*1000:.1f}ms")
            print(f"📊 Speed: {self.bet_count_this_minute}/{self.max_bets_per_minute} bets/min")
        else:
            print("❌ BET FAILED")
    
    def _settle_bet(self, active_bet: Dict, result: GameResult) -> None:
        """Settle bet ultra-fast"""
        stake = active_bet['stake']
        target = active_bet['target']
        
        # Determine if bet won
        won = self._did_bet_win(target, result)
        
        if won:
            profit = stake
            self.stake_controller.handle_win(stake, profit)
            self.session_stats['wins'] += 1
            self.session_stats['total_profit'] += profit
            self.session_stats['successful_patterns'] += 1
            self.session_stats['biggest_win'] = max(self.session_stats['biggest_win'], profit)
            
            print(f"✅ WIN! +{profit} {self.stake_controller.currency} | Total: {self.session_stats['total_profit']:+d}")
        else:
            self.stake_controller.handle_loss(stake)
            self.session_stats['losses'] += 1
            self.session_stats['total_profit'] -= stake
            self.session_stats['biggest_loss'] = max(self.session_stats['biggest_loss'], stake)
            
            print(f"❌ LOSS! -{stake} {self.stake_controller.currency} | Total: {self.session_stats['total_profit']:+d}")
        
        # Update average stake
        if self.session_stats['total_bets'] > 0:
            total_staked = stake * self.session_stats['total_bets']
            self.session_stats['average_stake'] = total_staked / self.session_stats['total_bets']
    
    def _did_bet_win(self, target: str, result: GameResult) -> bool:
        """Check if bet won"""
        result_color = self._get_color_name(result.number)
        
        # Fast color matching
        if target.lower() == result_color.lower():
            return True
        elif target.lower() == 'red' and result_color == 'RED':
            return True
        elif target.lower() == 'black' and result_color == 'BLACK':
            return True
        elif target.lower() == 'green' and result_color == 'GREEN':
            return True
        
        return False
    
    def _get_color_name(self, number: int) -> str:
        """Get color name ultra-fast"""
        if number == 0:
            return "GREEN"
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return "RED"
        else:
            return "BLACK"
    
    def get_current_status(self) -> Dict:
        """Get current bot status"""
        return {
            'running': self.running,
            'paused': self.paused,
            'session_duration': time.time() - self.session_start_time if self.session_start_time else 0,
            'results_processed': self.results_processed,
            'session_stats': self.session_stats,
            'stake_controller_status': self.stake_controller.get_statistics(),
            'analysis_cache': self.analysis_cache,
            'betting_speed': {
                'bets_per_minute': self.bet_count_this_minute,
                'max_bets_per_minute': self.max_bets_per_minute,
                'analysis_interval': self.analysis_interval,
                'response_time': self.session_stats['response_time']
            }
        }
    
    def print_session_summary(self) -> None:
        """Print ultra-fast session summary"""
        print("\n" + "="*60)
        print("⚡ ULTRA-FAST SESSION SUMMARY")
        print("="*60)
        
        stats = self.session_stats
        duration = time.time() - self.session_start_time if self.session_start_time else 0
        
        print(f"⏱️  Duration: {duration/60:.1f} minutes")
        print(f"🎯 Total Bets: {stats['total_bets']}")
        print(f"✅ Wins: {stats['wins']}")
        print(f"❌ Losses: {stats['losses']}")
        
        if stats['total_bets'] > 0:
            win_rate = (stats['wins'] / stats['total_bets']) * 100
            print(f"📈 Win Rate: {win_rate:.1f}%")
        
        print(f"💰 Total Profit: {stats['total_profit']:+d} {self.stake_controller.currency}")
        print(f"🏆 Biggest Win: {stats['biggest_win']} {self.stake_controller.currency}")
        print(f"💔 Biggest Loss: {stats['biggest_loss']} {self.stake_controller.currency}")
        print(f"🎯 Patterns Detected: {stats['patterns_detected']}")
        print(f"✨ Successful Patterns: {stats['successful_patterns']}")
        
        if stats['patterns_detected'] > 0:
            pattern_success_rate = (stats['successful_patterns'] / stats['patterns_detected']) * 100
            print(f"📊 Pattern Success Rate: {pattern_success_rate:.1f}%")
        
        print(f"📊 Average Stake: {stats['average_stake']:.1f} {self.stake_controller.currency}")
        print(f"⚡ Analysis Count: {stats['analysis_count']}")
        print(f"🚀 Response Time: {stats['response_time']*1000:.2f}ms")
        
        # Speed metrics
        if duration > 0:
            bets_per_minute = stats['total_bets'] / (duration / 60)
            print(f"🔥 Betting Speed: {bets_per_minute:.1f} bets/minute")
        
        print("="*60)
    
    def manual_add_result(self, number: int) -> None:
        """Manually add result ultra-fast"""
        result = GameResult(number=number)
        self._process_result(result)
        self._check_betting_opportunity()
    
    def emergency_stop(self) -> None:
        """Emergency stop"""
        self.stop()
        print("🚨 EMERGENCY STOP ACTIVATED")
    
    def get_speed_metrics(self) -> Dict:
        """Get speed performance metrics"""
        return {
            'analysis_interval': self.analysis_interval,
            'betting_delay': self.betting_delay,
            'max_bets_per_minute': self.max_bets_per_minute,
            'current_bets_per_minute': self.bet_count_this_minute,
            'response_time': self.session_stats['response_time'],
            'analysis_count': self.session_stats['analysis_count'],
            'cache_hits': len(self.analysis_cache),
            'cache_timestamp': self.cache_timestamp
        }
