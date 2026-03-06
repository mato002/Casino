"""
Main entry point for casino_bot package execution
"""

import sys
from .core.betting_bot import BettingBot
from .utils.result_collector import ResultType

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
            print("Usage: python -m casino_bot [--demo|--manual]")
    else:
        print("🎮 Running in demo mode with simulated results...")
        bot.start()

if __name__ == "__main__":
    main()
