"""
Improved Betting Bot with Advanced Pattern Detection and Smart Staking
"""

import time
import random
from typing import Optional, Dict, List
from ..utils.result_collector import ResultCollector, GameResult
from ..detectors.advanced_pattern_detector import AdvancedPatternDetector
from ..controllers.smart_stake_controller import SmartStakeController, StakingStrategy
from ..core.betting_engine import BettingEngine
from ..utils.error_handler import ErrorHandler, ErrorSeverity, RecoveryAction

class ImprovedBettingBot:
    def __init__(self, strategy: StakingStrategy = StakingStrategy.MODERATE):
        self.result_collector = ResultCollector()
        self.pattern_detector = AdvancedPatternDetector(self.result_collector)
        self.stake_controller = SmartStakeController(strategy)
        self.betting_engine = BettingEngine(self.stake_controller)
        self.error_handler = ErrorHandler()
        
        # Bot state
        self.running = False
        self.paused = False
        self.session_start_time = None
        self.last_bet_time = None
        self.results_processed = 0
        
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
            'successful_patterns': 0
        }
        
        # Risk management
        self.max_bets_per_hour = 20
        self.min_time_between_bets = 60  # seconds
        self.max_session_duration = 3600  # 1 hour
        self.confidence_threshold = 0.6  # Minimum confidence to bet
        
        print("🤖 Improved Betting Bot initialized")
        print(f"📊 Strategy: {strategy.value.upper()}")
        print(f"🎯 Confidence Threshold: {self.confidence_threshold}")
    
    def start(self) -> None:
        """Start the improved betting bot"""
        if self.running:
            print("⚠️ Bot is already running")
            return
        
        self.running = True
        self.paused = False
        self.session_start_time = time.time()
        
        print("🚀 Improved Betting Bot started")
        print("📡 Monitoring for patterns...")
        
        try:
            self.main_loop()
        except KeyboardInterrupt:
            print("\n⏹️ Bot stopped by user")
        except Exception as e:
            self.error_handler.handle_error(
                ErrorSeverity.HIGH,
                "Bot main loop error",
                str(e),
                RecoveryAction.RESTART
            )
        finally:
            self.running = False
            self.print_session_summary()
    
    def stop(self) -> None:
        """Stop the bot"""
        self.running = False
        print("⏹️ Improved Betting Bot stopped")
    
    def pause(self) -> None:
        """Pause the bot"""
        self.paused = True
        print("⏸️ Bot paused")
    
    def resume(self) -> None:
        """Resume the bot"""
        self.paused = False
        print("▶️ Bot resumed")
    
    def main_loop(self) -> None:
        """Main betting loop with improved logic"""
        while self.running:
            try:
                # Check session limits
                if self._should_stop_session():
                    print("🛑 Session limits reached, stopping bot")
                    break
                
                # Generate or get next result
                result = self._get_next_result()
                if result is None:
                    time.sleep(5)
                    continue
                
                # Process the result
                self._process_result(result)
                
                # Check for betting opportunity
                self._check_betting_opportunity()
                
                # Update statistics
                self.results_processed += 1
                
                # Wait before next iteration
                time.sleep(2)  # Check every 2 seconds
                
            except Exception as e:
                self.error_handler.handle_error(
                    ErrorSeverity.MEDIUM,
                    "Error in main loop",
                    str(e),
                    RecoveryAction.CONTINUE
                )
                time.sleep(5)
    
    def _get_next_result(self) -> Optional[GameResult]:
        """Get next result (simulated or from API)"""
        # Simulate random result for testing
        # In real implementation, this would fetch from Betika API
        number = random.randint(0, 36)
        return GameResult(number=number)
    
    def _process_result(self, result: GameResult) -> None:
        """Process a game result"""
        # Add to result collector
        self.result_collector.add_result(result)
        
        # Print result
        color = self._get_color_name(result.number)
        print(f"🎰 Result: {result.number} ({color})")
        
        # Check if we had an active bet
        active_bet = self.betting_engine.get_active_bet_info()
        if active_bet:
            self._settle_bet(active_bet, result)
    
    def _check_betting_opportunity(self) -> None:
        """Check if we should place a bet"""
        # Check if we're already at max stake with losses
        should_stop, reason = self.stake_controller.should_stop_betting()
        if should_stop:
            print(f"🛑 Risk management: {reason}")
            return
        
        # Get pattern analysis
        pattern_analysis = self.pattern_detector.analyze_patterns()
        
        if not pattern_analysis['should_bet']:
            print(f"🔍 No betting opportunity: {pattern_analysis['reason']}")
            return
        
        # Check confidence threshold
        confidence = pattern_analysis['confidence']
        if confidence < self.confidence_threshold:
            print(f"📊 Low confidence ({confidence:.2f}): {pattern_analysis['reason']}")
            return
        
        # Check time between bets
        current_time = time.time()
        if (self.last_bet_time and 
            current_time - self.last_bet_time < self.min_time_between_bets):
            print("⏰ Too soon since last bet, waiting...")
            return
        
        # Place the bet
        self._place_bet(pattern_analysis)
    
    def _place_bet(self, pattern_analysis: Dict) -> None:
        """Place a bet based on pattern analysis"""
        target = pattern_analysis['target']
        confidence = pattern_analysis['confidence']
        pattern_name = pattern_analysis.get('pattern', 'unknown')
        
        # Calculate stake
        stake = self.stake_controller.calculate_stake(confidence)
        
        # Place bet
        success = self.betting_engine.place_bet_simple(stake, target)
        
        if success:
            self.last_bet_time = time.time()
            self.session_stats['total_bets'] += 1
            self.session_stats['patterns_detected'] += 1
            
            print(f"🎯 BET PLACED: {stake} {self.stake_controller.currency} on {target.upper()}")
            print(f"📈 Pattern: {pattern_name} (Confidence: {confidence:.2f})")
            print(f"📊 Risk: {self.stake_controller.get_risk_assessment()['risk_level']}")
        else:
            print("❌ Failed to place bet")
    
    def _settle_bet(self, active_bet: Dict, result: GameResult) -> None:
        """Settle an active bet"""
        stake = active_bet['stake']
        target = active_bet['target']
        
        # Determine if bet won
        won = self._did_bet_win(target, result)
        
        if won:
            profit = stake  # Simple 1:1 payout for color bets
            self.stake_controller.handle_win(stake, profit)
            self.session_stats['wins'] += 1
            self.session_stats['total_profit'] += profit
            self.session_stats['successful_patterns'] += 1
            self.session_stats['biggest_win'] = max(self.session_stats['biggest_win'], profit)
            
            print(f"✅ BET WON! +{profit} {self.stake_controller.currency}")
        else:
            self.stake_controller.handle_loss(stake)
            self.session_stats['losses'] += 1
            self.session_stats['total_profit'] -= stake
            self.session_stats['biggest_loss'] = max(self.session_stats['biggest_loss'], stake)
            
            print(f"❌ BET LOST! -{stake} {self.stake_controller.currency}")
        
        # Update average stake
        if self.session_stats['total_bets'] > 0:
            total_staked = stake * self.session_stats['total_bets']
            self.session_stats['average_stake'] = total_staked / self.session_stats['total_bets']
    
    def _did_bet_win(self, target: str, result: GameResult) -> bool:
        """Check if a bet won"""
        result_color = self._get_color_name(result.number)
        
        # Simple color betting logic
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
        """Get color name for roulette number"""
        if number == 0:
            return "GREEN"
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return "RED"
        else:
            return "BLACK"
    
    def _should_stop_session(self) -> bool:
        """Check if session should stop"""
        if not self.session_start_time:
            return False
        
        session_duration = time.time() - self.session_start_time
        
        # Check session duration
        if session_duration >= self.max_session_duration:
            print("⏰ Maximum session duration reached")
            return True
        
        # Check risk management
        should_stop, reason = self.stake_controller.should_stop_betting()
        if should_stop:
            print(f"🛑 Risk management stop: {reason}")
            return True
        
        return False
    
    def get_current_status(self) -> Dict:
        """Get current bot status"""
        return {
            'running': self.running,
            'paused': self.paused,
            'session_duration': time.time() - self.session_start_time if self.session_start_time else 0,
            'results_processed': self.results_processed,
            'session_stats': self.session_stats,
            'stake_controller_status': self.stake_controller.get_statistics(),
            'pattern_summary': self.pattern_detector.get_pattern_summary(),
            'risk_assessment': self.stake_controller.get_risk_assessment()
        }
    
    def print_session_summary(self) -> None:
        """Print session summary"""
        print("\n" + "="*50)
        print("📊 SESSION SUMMARY")
        print("="*50)
        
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
        
        # Stake controller summary
        stake_stats = self.stake_controller.get_statistics()
        print(f"\n🎲 Strategy: {stake_stats['strategy'].upper()}")
        print(f"🔥 Max Consecutive Losses: {stake_stats['max_consecutive_losses']}")
        print(f"🏆 Max Consecutive Wins: {stake_stats['max_consecutive_wins']}")
        
        print("="*50)
    
    def change_strategy(self, new_strategy: StakingStrategy) -> None:
        """Change staking strategy"""
        self.stake_controller.change_strategy(new_strategy)
    
    def set_confidence_threshold(self, threshold: float) -> None:
        """Set minimum confidence threshold for betting"""
        self.confidence_threshold = max(0.1, min(1.0, threshold))
        print(f"🎯 Confidence threshold set to: {self.confidence_threshold}")
    
    def manual_add_result(self, number: int) -> None:
        """Manually add a result"""
        result = GameResult(number=number)
        self._process_result(result)
        self._check_betting_opportunity()
    
    def emergency_stop(self) -> None:
        """Emergency stop all betting"""
        self.stop()
        print("🚨 EMERGENCY STOP ACTIVATED")
        print("🛑 All betting operations halted")
