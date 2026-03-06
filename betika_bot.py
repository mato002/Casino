"""
Betika Casino Bot - Specialized for Betika games
"""

import time
import sys
from datetime import datetime
from typing import Optional

from casino_bot.config import MONITORING_INTERVAL, MAX_HISTORY_LENGTH
from casino_bot.betika_integration import (
    BetikaGameType, BetikaResultType, BetikaGameResult, 
    BetikaPatternDetector
)
from casino_bot.core.betting_engine import BettingEngine
from casino_bot.controllers.stake_controller import StakeController

class BetikaBot:
    def __init__(self, game_type: BetikaGameType = BetikaGameType.AVIATOR):
        print(f"🎮 Initializing Betika {game_type.value.upper()} Bot...")
        
        self.game_type = game_type
        self.pattern_detector = BetikaPatternDetector(game_type)
        self.stake_controller = StakeController()
        self.betting_engine = BettingEngine(self.stake_controller)
        
        self.running = False
        self.start_time = None
        self.session_stats = {
            "total_bets": 0,
            "wins": 0,
            "losses": 0,
            "total_profit": 0
        }
        
        print("✅ Betika Bot initialized successfully!")
        print("=" * 60)
    
    def start(self) -> None:
        """Start the automated betting bot"""
        print(f"🚀 Starting Betika {self.game_type.value.upper()} Bot...")
        self.running = True
        self.start_time = datetime.now()
        
        try:
            self._main_loop()
        except KeyboardInterrupt:
            print("\n⏹️  Bot stopped by user")
        except Exception as e:
            print(f"\n❌ Bot encountered an error: {e}")
        finally:
            self._shutdown()
    
    def stop(self) -> None:
        """Stop the betting bot"""
        print("⏹️  Stopping bot...")
        self.running = False
    
    def _main_loop(self) -> None:
        """Main bot loop"""
        print(f"🔄 Bot is now monitoring {self.game_type.value} patterns...")
        print("=" * 60)
        
        while self.running:
            try:
                # Get new result (simulated for now, replace with actual Betika API)
                new_result = self._get_new_result()
                
                if new_result:
                    # Process the new result
                    self._process_result(new_result)
                    
                    # Check for betting opportunities
                    self._check_betting_opportunity()
                    
                    # Display current status
                    self._display_status()
                
                # Wait before next check
                time.sleep(MONITORING_INTERVAL)
                
            except Exception as e:
                print(f"⚠️  Error in main loop: {e}")
                time.sleep(MONITORING_INTERVAL)
    
    def _get_new_result(self) -> Optional[BetikaGameResult]:
        """
        Get new game result from Betika
        For demo purposes, this simulates results
        In production, replace with actual Betika API integration
        """
        return self.pattern_detector.simulate_result()
    
    def _process_result(self, result: BetikaGameResult) -> None:
        """Process a new game result"""
        self.pattern_detector.add_result(result)
        print(f"📊 New result: {result}")
        
        # Process any active bet
        if self.betting_engine.has_active_bet():
            # Convert Betika result to simple win/loss for betting engine
            won = self._check_bet_won(result)
            bet_result = self.betting_engine.process_result_simple(won)
            
            if bet_result:
                self.session_stats["total_bets"] += 1
                if won:
                    self.session_stats["wins"] += 1
                    self.session_stats["total_profit"] += bet_result.profit
                else:
                    self.session_stats["losses"] += 1
                    self.session_stats["total_profit"] += bet_result.profit
    
    def _check_bet_won(self, result: BetikaGameResult) -> bool:
        """Check if the current bet won based on the result"""
        # This is a simplified check - you'd implement actual game logic here
        active_bet_info = self.betting_engine.get_active_bet_info()
        if not active_bet_info:
            return False
        
        # For Aviator: bet wins if multiplier exceeds target
        if self.game_type == BetikaGameType.AVIATOR and result.multiplier:
            # Simple logic: bet on "high" and win if multiplier > 2x
            return result.multiplier > 2.0
        
        # For other games, implement specific logic
        return random.random() < 0.5  # Placeholder
    
    def _check_betting_opportunity(self) -> None:
        """Check if there's a betting opportunity"""
        should_bet, bet_target = self.pattern_detector.get_betting_decision()
        
        if should_bet and not self.betting_engine.has_active_bet():
            stake = self.stake_controller.get_current_stake()
            success = self.betting_engine.place_bet_simple(stake, bet_target.value)
            if success:
                print(f"🎲 PLACING BET: {stake} KSh on {bet_target.value}")
    
    def _display_status(self) -> None:
        """Display current bot status"""
        print("\n" + "=" * 60)
        print(f"🤖 Betika {self.game_type.value.upper()} Bot Status")
        
        if self.start_time:
            runtime = datetime.now() - self.start_time
            print(f"⏱️  Runtime: {str(runtime).split('.')[0]}")
        
        print(f"📊 Session Stats: {self.session_stats['total_bets']} bets, "
              f"{self.session_stats['wins']} wins, {self.session_stats['losses']} losses")
        print(f"💰 Total P/L: {self.session_stats['total_profit']:+d} KSh")
        print(f"💰 {self.stake_controller.get_stake_status()}")
        
        if self.betting_engine.has_active_bet():
            print(f"🎲 {self.betting_engine.get_active_bet_info()}")
        
        # Show recent results
        recent_results = self.pattern_detector.result_history[-5:]
        if recent_results:
            print("📈 Recent results:")
            for result in recent_results:
                print(f"   • {result}")
        
        print("=" * 60)
    
    def _shutdown(self) -> None:
        """Clean shutdown procedures"""
        print("\n" + "=" * 60)
        print("📊 Final Session Summary:")
        print(f"Total bets: {self.session_stats['total_bets']}")
        print(f"Wins: {self.session_stats['wins']}")
        print(f"Losses: {self.session_stats['losses']}")
        print(f"Total P/L: {self.session_stats['total_profit']:+d} KSh")
        print("=" * 60)
        print("👋 Betika Bot shutdown complete")
    
    def add_manual_result(self, result_type: BetikaResultType, multiplier: Optional[float] = None, number: Optional[int] = None) -> None:
        """Manually add a result for testing"""
        result = BetikaGameResult(self.game_type, result_type, number, multiplier)
        self._process_result(result)
        print(f"📝 Manual result added: {result}")
        self._display_status()

def main():
    """Main entry point"""
    print("🎲 Betika Casino Bot")
    print("=" * 60)
    print("Available games: aviator, crash, roulette")
    print("Strategy: Pattern-based betting with Martingale staking")
    print("=" * 60)
    
    # Parse command line arguments
    game_type = BetikaGameType.AVIATOR  # Default
    mode = "demo"
    
    if len(sys.argv) > 1:
        if sys.argv[1] in ["aviator", "crash", "roulette"]:
            game_type = BetikaGameType(sys.argv[1])
        if len(sys.argv) > 2 and sys.argv[2] in ["demo", "manual"]:
            mode = sys.argv[2]
    
    bot = BetikaBot(game_type)
    
    if mode == "manual":
        run_manual_mode(bot)
    else:
        print(f"🎮 Running in demo mode with simulated {game_type.value} results...")
        bot.start()

def run_manual_mode(bot: BetikaBot) -> None:
    """Run bot in manual mode for testing"""
    print(f"\n📝 Manual Mode - Enter {bot.game_type.value} results manually")
    
    if bot.game_type == BetikaGameType.AVIATOR:
        print("Commands: 'low', 'medium', 'high', 'veryhigh', 'status', 'quit'")
        print("   low: crash < 2x, medium: 2x-5x, high: 5x-10x, veryhigh: >10x")
    elif bot.game_type == BetikaGameType.ROULETTE:
        print("Commands: 'red', 'black', 'odd', 'even', 'low', 'high'")
        print("         'dozen1', 'dozen2', 'dozen3', 'col1', 'col2', 'col3'")
        print("         'zero', 'status', 'quit'")
        print("         Or enter actual number (0-36)")
    else:
        print("Commands: 'red', 'black', 'odd', 'even', 'status', 'quit'")
    
    print("-" * 40)
    
    while True:
        try:
            user_input = input("\nEnter result: ").strip().lower()
            
            if user_input == "quit":
                break
            elif user_input == "status":
                bot._display_status()
            elif bot.game_type == BetikaGameType.AVIATOR:
                if user_input == "low":
                    bot.add_manual_result(BetikaResultType.CRASH_UNDER_2X, 1.5)
                elif user_input == "medium":
                    bot.add_manual_result(BetikaResultType.CRASH_2X_TO_5X, 3.0)
                elif user_input == "high":
                    bot.add_manual_result(BetikaResultType.CRASH_5X_TO_10X, 7.0)
                elif user_input == "veryhigh":
                    bot.add_manual_result(BetikaResultType.CRASH_OVER_10X, 15.0)
                else:
                    print("❌ Invalid input. Use: low, medium, high, veryhigh, status, or quit")
            elif bot.game_type == BetikaGameType.ROULETTE:
                # Handle number input
                if user_input.isdigit():
                    number = int(user_input)
                    if 0 <= number <= 36:
                        if number == 0:
                            result_type = BetikaResultType.ZERO
                        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
                            result_type = BetikaResultType.RED
                        else:
                            result_type = BetikaResultType.BLACK
                        bot.add_manual_result(result_type, number=number)
                    else:
                        print("❌ Number must be between 0 and 36")
                    continue
                
                # Handle command input
                result_map = {
                    "red": BetikaResultType.RED,
                    "black": BetikaResultType.BLACK,
                    "odd": BetikaResultType.ODD,
                    "even": BetikaResultType.EVEN,
                    "low": BetikaResultType.LOW,
                    "high": BetikaResultType.HIGH,
                    "dozen1": BetikaResultType.DOZEN_1,
                    "dozen2": BetikaResultType.DOZEN_2,
                    "dozen3": BetikaResultType.DOZEN_3,
                    "col1": BetikaResultType.COLUMN_1,
                    "col2": BetikaResultType.COLUMN_2,
                    "col3": BetikaResultType.COLUMN_3,
                    "zero": BetikaResultType.ZERO,
                }
                if user_input in result_map:
                    bot.add_manual_result(result_map[user_input])
                else:
                    print("❌ Invalid input. Use: red, black, odd, even, low, high, dozen1-3, col1-3, zero, 0-36, status, or quit")
            else:
                # Other games
                result_map = {
                    "red": BetikaResultType.RED,
                    "black": BetikaResultType.BLACK,
                    "odd": BetikaResultType.ODD,
                    "even": BetikaResultType.EVEN,
                    "low": BetikaResultType.LOW,
                    "high": BetikaResultType.HIGH
                }
                if user_input in result_map:
                    bot.add_manual_result(result_map[user_input])
                else:
                    print("❌ Invalid input. Use: red, black, odd, even, status, or quit")
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n👋 Manual mode ended")

if __name__ == "__main__":
    main()
