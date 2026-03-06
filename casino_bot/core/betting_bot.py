"""
Main Betting Bot Orchestrator
Automated betting system with pattern detection and Martingale staking
"""

import time
import sys
from datetime import datetime
from typing import Optional

from ..config import MONITORING_INTERVAL, MAX_HISTORY_LENGTH
from ..utils.result_collector import ResultCollector, ResultType
from ..detectors.pattern_detector import PatternDetector
from .betting_engine import BettingEngine
from ..controllers.stake_controller import StakeController
from .session_manager import SessionManager, SessionState

class BettingBot:
    def __init__(self):
        print("🤖 Initializing Automated Betting Bot...")
        
        # Initialize core components
        self.result_collector = ResultCollector(max_history=MAX_HISTORY_LENGTH)
        self.pattern_detector = PatternDetector(self.result_collector)
        self.stake_controller = StakeController()
        self.betting_engine = BettingEngine(self.stake_controller)
        self.session_manager = SessionManager(
            self.result_collector,
            self.pattern_detector,
            self.betting_engine,
            self.stake_controller
        )
        
        self.running = False
        self.start_time = None
        
        print("✅ Betting Bot initialized successfully!")
        print("=" * 60)
    
    def start(self) -> None:
        """Start the automated betting bot"""
        print("🚀 Starting Automated Betting Bot...")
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
        print("🔄 Bot is now monitoring for patterns...")
        print("=" * 60)
        
        while self.running:
            try:
                # Simulate getting a new result (replace with actual API call)
                new_result = self._get_new_result()
                
                if new_result:
                    # Process the new result
                    self.session_manager.process_new_result(new_result)
                    
                    # Display current status
                    self._display_status()
                
                # Wait before next check
                time.sleep(MONITORING_INTERVAL)
                
            except Exception as e:
                print(f"⚠️  Error in main loop: {e}")
                time.sleep(MONITORING_INTERVAL)
    
    def _get_new_result(self) -> Optional[ResultType]:
        """
        Get new game result from external source
        For demo purposes, this simulates random results
        In production, replace with actual API integration
        """
        # Simulate random result for demonstration
        import random
        return ResultType.ODD if random.random() < 0.5 else ResultType.EVEN
    
    def _display_status(self) -> None:
        """Display current bot status"""
        print("\n" + "=" * 60)
        print(self.session_manager.get_session_status())
        print("=" * 60)
    
    def _shutdown(self) -> None:
        """Clean shutdown procedures"""
        print("\n" + "=" * 60)
        print("📊 Final Session Summary:")
        print(self.session_manager.get_session_status())
        print("=" * 60)
        print("👋 Betting Bot shutdown complete")
    
    def get_manual_status(self) -> str:
        """Get current status for manual checking"""
        return self.session_manager.get_session_status()
    
    def add_manual_result(self, result_type: ResultType) -> None:
        """Manually add a result for testing"""
        self.session_manager.process_new_result(result_type)
        print(f"📝 Manual result added: {result_type.value}")
        self._display_status()

def main():
    """Main entry point"""
    print("🎲 Automated Pattern Betting Bot")
    print("=" * 60)
    print("Strategy: Pattern Detection + Martingale Staking")
    print("Rules: 2 odds → bet even | 2 evens → bet odd")
    print("Starting stake: 10 KSh")
    print("=" * 60)
    
    bot = BettingBot()
    
    # Check for command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "--demo":
            print("🎮 Running in demo mode with simulated results...")
            bot.start()
        elif sys.argv[1] == "--manual":
            print("🎮 Running in manual mode...")
            run_manual_mode(bot)
        else:
            print("Usage: python betting_bot.py [--demo|--manual]")
    else:
        print("🎮 Running in demo mode with simulated results...")
        bot.start()

def run_manual_mode(bot: BettingBot) -> None:
    """Run bot in manual mode for testing"""
    print("\n📝 Manual Mode - Enter results manually")
    print("Commands: 'odd', 'even', 'status', 'quit'")
    print("-" * 40)
    
    while True:
        try:
            user_input = input("\nEnter result (odd/even/status/quit): ").strip().lower()
            
            if user_input == "quit":
                break
            elif user_input == "status":
                print("\n" + bot.get_manual_status())
            elif user_input == "odd":
                bot.add_manual_result(ResultType.ODD)
            elif user_input == "even":
                bot.add_manual_result(ResultType.EVEN)
            else:
                print("❌ Invalid input. Use: odd, even, status, or quit")
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n👋 Manual mode ended")

if __name__ == "__main__":
    main()
