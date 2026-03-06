"""
Betika Bot with Real Game Monitoring
Connects to actual Betika games for real-time betting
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
from casino_bot.betika_real_monitor import BetikaRealMonitor
from casino_bot.core.betting_automation import BetikaBettingAutomation
from casino_bot.core.account_manager import BetikaAccountManager
from casino_bot.core.account_state_manager import AccountStateManager, BetStatus

class RealBetikaBot:
    """Betika Bot that monitors real games and places actual bets"""
    
    def __init__(self, game_type: BetikaGameType = BetikaGameType.ROULETTE, use_browser: bool = True):
        print(f"🎮 Initializing Real Betika {game_type.value.upper()} Bot...")
        
        self.game_type = game_type
        self.pattern_detector = BetikaPatternDetector(game_type)
        self.stake_controller = StakeController()
        self.betting_engine = BettingEngine(self.stake_controller)
        
        # Real monitoring setup
        self.monitor = BetikaRealMonitor(game_type)
        self.use_browser = use_browser
        
        # NEW: Account and betting automation
        self.driver = None
        self.account_manager: Optional[BetikaAccountManager] = None
        self.betting_automation: Optional[BetikaBettingAutomation] = None
        self.state_manager = AccountStateManager()
        
        self.running = False
        self.start_time = None
        self.current_session_id: Optional[str] = None
        
        # Enhanced session stats
        self.session_stats = {
            "total_bets": 0,
            "wins": 0,
            "losses": 0,
            "total_profit": 0,
            "real_results": 0,
            "account_balance": None,
            "login_status": False
        }
        
        print("✅ Real Betika Bot initialized successfully!")
        print("=" * 60)
    
    def start(self, phone: str = None, password: str = None, auto_bet: bool = True, skip_login: bool = True) -> None:
        """Start the real betting bot with optional account login"""
        print(f"🚀 Starting Real Betika {self.game_type.value.upper()} Bot...")
        self.running = True
        self.start_time = datetime.now()
        
        try:
            # Step 1: Setup browser (skip login if requested)
            if skip_login:
                print("🌐 Setting up browser (manual login mode)...")
                if not self._setup_browser_only():
                    print("❌ Failed to setup browser. Exiting.")
                    return
            else:
                # Step 1: Setup browser and login
                if not self._setup_and_login(phone, password):
                    print("❌ Failed to setup browser or login. Exiting.")
                    return
            
            # Step 2: Start betting session
            self._start_betting_session()
            
            # Step 3: Start real monitoring
            print("🔍 Starting real game monitoring...")
            success = self.monitor.start_monitoring(self._handle_real_result)
            
            if not success:
                print("❌ Failed to start monitoring. Falling back to simulation mode.")
                self._fallback_to_simulation()
            
        except KeyboardInterrupt:
            print("\n⏹️  Bot stopped by user")
        except Exception as e:
            print(f"\n❌ Bot encountered an error: {e}")
            self._fallback_to_simulation()
        finally:
            self._shutdown()
    
    def _setup_browser_only(self) -> bool:
        """Setup browser without login (manual login mode)"""
        try:
            print("🌐 Setting up browser for manual login...")
            
            # Setup browser using monitor's setup
            if not self.monitor.setup_browser(headless=False):
                print("❌ Failed to setup browser")
                return False
            
            self.driver = self.monitor.driver
            
            # Initialize betting automation (without account manager)
            self.betting_automation = BetikaBettingAutomation(self.driver, self.game_type)
            
            print("✅ Browser setup successful!")
            print("👤 Please login manually and navigate to your desired game...")
            print("⏳ Waiting 10 seconds for you to navigate...")
            time.sleep(10)
            
            # Check current URL to detect game
            current_url = self.driver.current_url.lower()
            print(f"🌐 Current URL: {current_url}")
            
            # Auto-detect game type from URL
            if 'aviator' in current_url:
                self.game_type = BetikaGameType.AVIATOR
                print("🎯 Detected: Aviator game")
            elif 'mega_roulette' in current_url or 'megaroulette' in current_url:
                self.game_type = BetikaGameType.MEGA_ROULETTE
                print("🎯 Detected: Mega Roulette game")
            elif 'roulette' in current_url:
                self.game_type = BetikaGameType.ROULETTE
                print("🎯 Detected: Roulette game")
            elif 'crash' in current_url:
                self.game_type = BetikaGameType.CRASH
                print("🎯 Detected: Crash game")
            else:
                print(f"⚠️ Could not auto-detect game from URL, using: {self.game_type.value}")
            
            # Update betting automation with detected game type
            self.betting_automation = BetikaBettingAutomation(self.driver, self.game_type)
            
            # Set login status to True for manual mode
            self.session_stats["login_status"] = True
            
            return True
                
        except Exception as e:
            print(f"❌ Error during browser setup: {e}")
            return False
    
    def _setup_and_login(self, phone: str = None, password: str = None) -> bool:
        """Setup browser and login to Betika"""
        try:
            print("🌐 Setting up browser...")
            
            # Setup browser using monitor's setup
            if not self.monitor.setup_browser(headless=False):
                print("❌ Failed to setup browser")
                return False
            
            self.driver = self.monitor.driver
            
            # Initialize account and betting automation
            self.account_manager = BetikaAccountManager(self.driver)
            self.betting_automation = BetikaBettingAutomation(self.driver, self.game_type)
            
            # Set credentials if provided
            if phone and password:
                self.account_manager.set_credentials(phone, password)
            
            # Attempt login
            print("🔐 Logging into Betika...")
            if self.account_manager.login(phone, password):
                self.session_stats["login_status"] = True
                print("✅ Successfully logged in!")
                
                # Get account balance
                balance = self.betting_automation.get_account_balance()
                self.session_stats["account_balance"] = balance
                
                return True
            else:
                print("❌ Login failed. Please check your credentials.")
                return False
                
        except Exception as e:
            print(f"❌ Error during setup/login: {e}")
            return False
    
    def _start_betting_session(self) -> None:
        """Start a new betting session"""
        try:
            initial_balance = self.session_stats.get("account_balance")
            self.current_session_id = self.state_manager.start_new_session(
                game_type=self.game_type.value,
                initial_balance=initial_balance
            )
            print(f"🎮 Started betting session: {self.current_session_id}")
        except Exception as e:
            print(f"⚠️ Error starting betting session: {e}")
    
    def _handle_real_result(self, result: BetikaGameResult) -> None:
        """Handle a real game result with actual betting"""
        if not self.running:
            return
        
        print(f"📊 REAL RESULT: {result}")
        self.session_stats["real_results"] += 1
        
        # Process the result
        self._process_result(result)
        
        # Check for betting opportunities
        self._check_betting_opportunity()
        
        # Update account balance periodically
        if self.session_stats["real_results"] % 10 == 0:
            balance = self.betting_automation.get_account_balance()
            if balance:
                self.session_stats["account_balance"] = balance
        
        # Display current status
        self._display_status()
    
    def _fallback_to_simulation(self) -> None:
        """Fallback to simulation mode if real monitoring fails"""
        print("🎮 Running in simulation mode...")
        
        while self.running:
            try:
                # Get simulated result
                new_result = self.pattern_detector.simulate_result()
                
                if new_result:
                    print(f"📊 SIMULATED RESULT: {new_result}")
                    self._process_result(new_result)
                    self._check_betting_opportunity()
                    self._display_status()
                
                time.sleep(MONITORING_INTERVAL)
                
            except Exception as e:
                print(f"⚠️  Error in simulation loop: {e}")
                time.sleep(MONITORING_INTERVAL)
    
    def _process_result(self, result: BetikaGameResult) -> None:
        """Process a game result and check real bet outcomes"""
        self.pattern_detector.add_result(result)
        
        # Process any active bet (both simulated and real)
        if self.betting_engine.has_active_bet():
            won = self._check_bet_won(result)
            bet_result = self.betting_engine.process_result_simple(won)
            
            if bet_result:
                self.session_stats["total_bets"] += 1
                if won:
                    self.session_stats["wins"] += 1
                    self.session_stats["total_profit"] += bet_result.profit
                    print(f"✅ BET WON! Profit: +{bet_result.profit} KSh")
                else:
                    self.session_stats["losses"] += 1
                    self.session_stats["total_profit"] += bet_result.profit
                    print(f"❌ BET LOST! Loss: {bet_result.profit} KSh")
        
        # Check real bet results from automation
        self._check_real_bet_results(result)
    
    def _check_real_bet_results(self, result: BetikaGameResult) -> None:
        """Check results of real bets placed through automation"""
        try:
            if not self.betting_automation:
                return
            
            # Get current bet info
            current_bet = self.betting_automation.get_current_bet_info()
            if not current_bet:
                return
            
            # Check if this bet was won based on the result
            won = self._check_bet_won(result)
            
            # Update bet status in session manager
            if won:
                self.state_manager.update_bet_result(
                    current_bet.bet_id, 
                    BetStatus.WON, 
                    profit=current_bet.stake,  # Assuming 1:1 payout
                    actual_result=str(result)
                )
                print(f"✅ REAL BET WON: {current_bet.stake} KSh profit!")
            else:
                self.state_manager.update_bet_result(
                    current_bet.bet_id, 
                    BetStatus.LOST, 
                    profit=-current_bet.stake,
                    actual_result=str(result)
                )
                print(f"❌ REAL BET LOST: {current_bet.stake} KSh")
            
            # Clear the current bet
            self.betting_automation.clear_current_bet()
            
        except Exception as e:
            print(f"⚠️ Error checking real bet results: {e}")
    
    def _check_bet_won(self, result: BetikaGameResult) -> bool:
        """Check if the current bet won based on the result"""
        active_bet_info = self.betting_engine.get_active_bet_info()
        if not active_bet_info:
            return False
        
        # For Roulette or Mega Roulette
        if self.game_type in [BetikaGameType.ROULETTE, BetikaGameType.MEGA_ROULETTE] and result.number is not None:
            bet_target = active_bet_info.get('target', '').lower()
            
            if bet_target == 'red':
                return result.number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]
            elif bet_target == 'black':
                return result.number in [2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35]
            elif bet_target == 'odd':
                return result.number % 2 == 1
            elif bet_target == 'even':
                return result.number % 2 == 0 and result.number != 0
            elif bet_target == 'low':
                return 1 <= result.number <= 18
            elif bet_target == 'high':
                return 19 <= result.number <= 36
        
        # For Aviator
        elif self.game_type == BetikaGameType.AVIATOR and result.multiplier:
            bet_target = active_bet_info.get('target', '').lower()
            if 'high' in bet_target:
                return result.multiplier > 3.0
            elif 'low' in bet_target:
                return result.multiplier < 2.0
        
        return False
    
    def _check_betting_opportunity(self) -> None:
        """Check if there's a betting opportunity and place real bet"""
        should_bet, bet_target = self.pattern_detector.get_betting_decision()
        
        if should_bet and not self.betting_engine.has_active_bet():
            stake = self.stake_controller.get_current_stake()
            
            print(f"🎲 BETTING OPPORTUNITY: {stake} KSh on {bet_target.value}")
            
            # Place REAL bet using automation
            if self.betting_automation and self.session_stats["login_status"]:
                success = self._place_real_bet(stake, bet_target.value)
                if success:
                    # Update betting engine for tracking
                    self.betting_engine.place_bet_simple(stake, bet_target.value)
                    print(f"✅ REAL BET PLACED: {stake} KSh on {bet_target.value}")
                else:
                    print(f"❌ FAILED TO PLACE REAL BET: {bet_target.value}")
            else:
                # Fallback to simulation bet
                success = self.betting_engine.place_bet_simple(stake, bet_target.value)
                if success:
                    print(f"🎲 SIMULATION BET: {stake} KSh on {bet_target.value}")
    
    def _place_real_bet(self, stake: int, target: str) -> bool:
        """Place a real bet using automation"""
        try:
            if not self.betting_automation:
                return False
            
            # Place the bet
            success = self.betting_automation.place_bet(stake, target)
            
            if success:
                # Get the bet placement info
                bet_placement = self.betting_automation.get_current_bet_info()
                if bet_placement:
                    # Add to session tracking
                    self.state_manager.add_bet_to_session(bet_placement, BetStatus.PENDING)
                    
                    # Update session stats
                    self.session_stats["total_bets"] += 1
                    
                    return True
            
            return False
            
        except Exception as e:
            print(f"❌ Error placing real bet: {e}")
            return False
    
    def _display_status(self) -> None:
        """Display current bot status with account info"""
        print("\n" + "=" * 60)
        print(f"🤖 Real Betika {self.game_type.value.upper()} Bot Status")
        
        if self.start_time:
            runtime = datetime.now() - self.start_time
            print(f"⏱️  Runtime: {str(runtime).split('.')[0]}")
        
        print(f"📊 Real Results: {self.session_stats['real_results']}")
        print(f"📊 Session Stats: {self.session_stats['total_bets']} bets, "
              f"{self.session_stats['wins']} wins, {self.session_stats['losses']} losses")
        print(f"💰 Total P/L: {self.session_stats['total_profit']:+d} KSh")
        
        # Account status
        if self.session_stats["login_status"]:
            print(f"� Account Status: Logged In")
            if self.session_stats["account_balance"]:
                print(f"💳 Account Balance: {self.session_stats['account_balance']:.2f} KSh")
        else:
            print(f"🔐 Account Status: Not Logged In")
        
        print(f"�💰 {self.stake_controller.get_stake_status()}")
        
        if self.betting_engine.has_active_bet():
            print(f"🎲 {self.betting_engine.get_active_bet_info()}")
        
        # Current session info
        if self.current_session_id:
            session_info = self.state_manager.get_current_session_info()
            if session_info:
                print(f"🎮 Session: {session_info['session_id'][:12]}... | "
                      f"Profit: {session_info['net_profit']:+.2f} KSh | "
                      f"Win Rate: {session_info['win_rate']:.1f}%")
        
        # Show recent results
        recent_results = self.pattern_detector.result_history[-5:]
        if recent_results:
            print("📈 Recent results:")
            for result in recent_results:
                print(f"   • {result}")
        
        print("=" * 60)
    
    def _shutdown(self) -> None:
        """Clean shutdown procedures with session saving"""
        print("\n" + "=" * 60)
        print("📊 Final Session Summary:")
        print(f"Real Results Monitored: {self.session_stats['real_results']}")
        print(f"Total bets: {self.session_stats['total_bets']}")
        print(f"Wins: {self.session_stats['wins']}")
        print(f"Losses: {self.session_stats['losses']}")
        print(f"Total P/L: {self.session_stats['total_profit']:+d} KSh")
        
        # End betting session
        if self.current_session_id:
            final_balance = self.session_stats.get("account_balance")
            completed_session = self.state_manager.end_current_session(final_balance)
            if completed_session:
                print(f"Session {completed_session.session_id[:12]}... completed")
                print(f"Session Duration: {(completed_session.end_time - completed_session.start_time)/60:.1f} minutes")
                print(f"Session Net Profit: {completed_session.net_profit:+.2f} KSh")
        
        # Save all data
        self.state_manager.save_all_data()
        
        print("=" * 60)
        print("👋 Real Betika Bot shutdown complete")
        
        # Stop monitoring
        if self.monitor:
            self.monitor.stop_monitoring()
        
        # Logout if logged in
        if self.account_manager and self.session_stats["login_status"]:
            try:
                self.account_manager.logout()
                print("🔐 Logged out successfully")
            except Exception as e:
                print(f"⚠️ Error during logout: {e}")

def main():
    """Main entry point"""
    print("🎲 Real Betika Casino Bot")
    print("=" * 60)
    print("Available games: aviator, crash, roulette, mega_roulette")
    print("Strategy: Pattern-based betting with Martingale staking")
    print("Mode: REAL BETIKA MONITORING")
    print("=" * 60)
    
    # Parse command line arguments
    game_type = BetikaGameType.ROULETTE  # Default
    use_browser = True  # Default to browser monitoring
    
    if len(sys.argv) > 1:
        if sys.argv[1] in ["aviator", "crash", "roulette", "mega_roulette"]:
            game_type = BetikaGameType(sys.argv[1])
        if len(sys.argv) > 2 and sys.argv[2] == "api":
            use_browser = False
    
    bot = RealBetikaBot(game_type, use_browser)
    
    print(f"🎮 Starting real monitoring for {game_type.value}...")
    print("👤 MANUAL LOGIN MODE - Please login and navigate to game manually")
    print("🎯 The bot will detect whatever game you're on")
    print("=" * 60)
    
    # Start in manual login mode (skip credentials)
    bot.start(skip_login=True)

if __name__ == "__main__":
    main()
