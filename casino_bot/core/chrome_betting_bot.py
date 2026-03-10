"""
Chrome-Based Betting Bot with Real Browser Automation
Direct integration with Betika using Chrome WebDriver
"""

import time
import threading
import asyncio
from typing import Optional, Dict, List
from datetime import datetime
import random

from ..core.adaptive_pattern_detector import AdaptivePatternDetector
from ..core.enhanced_betting_engine import EnhancedBettingEngine
from ..controllers.smart_stake_controller import SmartStakeController, StakingStrategy
from ..integrations.chrome_automation import ChromeAutomation
from ..utils.result_collector import ResultCollector, GameResult

class ChromeBettingBot:
    def __init__(self, headless: bool = False, username: str = None, password: str = None):
        # Initialize components
        self.result_collector = ResultCollector()
        self.pattern_detector = AdaptivePatternDetector(self.result_collector)
        self.stake_controller = SmartStakeController(StakingStrategy.MODERATE)
        self.betting_engine = EnhancedBettingEngine(self.stake_controller)
        
        # Chrome automation
        self.chrome = ChromeAutomation(headless=headless)
        self.username = username
        self.password = password
        
        # Bot state
        self.running = False
        self.paused = False
        self.logged_in = False
        self.monitoring_active = False
        
        # Performance tracking
        self.chrome_metrics = {
            'total_bets_placed': 0,
            'successful_bets': 0,
            'failed_bets': 0,
            'total_profit': 0,
            'chrome_response_time': 0,
            'automation_errors': 0,
            'screenshots_taken': 0
        }
        
        # Configuration
        self.config = {
            'bet_interval': 30,  # Seconds between bets
            'stake_amount': 100,  # KSh
            'confidence_threshold': 0.7,
            'max_consecutive_losses': 5,
            'auto_screenshot': True,
            'human_like_behavior': True
        }
        
        # Thread management
        self.monitoring_thread = None
        self.betting_thread = None
        
        print("🌐 Chrome Betting Bot initialized")
    
    def start_chrome_bot(self) -> Dict:
        """Start Chrome-based betting bot"""
        try:
            print("🚀 Starting Chrome Betting Bot...")
            
            # Setup Chrome
            if not self.chrome.setup_chrome():
                return {'success': False, 'message': 'Chrome setup failed'}
            
            # Navigate to Betika
            if not self.chrome.navigate_to_betika():
                return {'success': False, 'message': 'Failed to navigate to Betika'}
            
            # Login if credentials provided
            if self.username and self.password:
                login_result = self.chrome.login_to_betika(self.username, self.password)
                if not login_result['success']:
                    return {'success': False, 'message': f"Login failed: {login_result['message']}"}
                self.logged_in = True
            
            # Navigate to casino
            if not self.chrome.navigate_to_casino():
                return {'success': False, 'message': 'Failed to navigate to casino'}
            
            # Find roulette games
            games = self.chrome.find_roulette_games()
            if not games:
                return {'success': False, 'message': 'No roulette games found'}
            
            # Open first game
            if not self.chrome.open_roulette_game(games[0]):
                return {'success': False, 'message': 'Failed to open roulette game'}
            
            self.running = True
            
            # Start monitoring thread
            self.monitoring_thread = threading.Thread(target=self._monitoring_loop, daemon=True)
            self.monitoring_thread.start()
            
            # Start betting thread
            self.betting_thread = threading.Thread(target=self._betting_loop, daemon=True)
            self.betting_thread.start()
            
            print("✅ Chrome Betting Bot started successfully")
            return {'success': True, 'message': 'Chrome bot started'}
            
        except Exception as e:
            print(f"❌ Start error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _monitoring_loop(self):
        """Main monitoring loop for results"""
        print("📡 Chrome monitoring started")
        
        last_result = None
        consecutive_errors = 0
        
        while self.running and self.logged_in:
            try:
                if self.paused:
                    time.sleep(1)
                    continue
                
                # Get current result
                start_time = time.time()
                result_data = self.chrome.get_last_result()
                response_time = time.time() - start_time
                
                self.chrome_metrics['chrome_response_time'] = response_time
                
                if result_data['success']:
                    current_result = result_data['number']
                    
                    # Check if new result
                    if last_result is None or current_result != last_result:
                        print(f"🎰 NEW RESULT: {current_result} ({result_data['color']}) | Response: {response_time*1000:.1f}ms")
                        
                        # Process result
                        self._process_chrome_result(current_result)
                        
                        # Take screenshot if enabled
                        if self.config['auto_screenshot']:
                            self.chrome.take_screenshot()
                            self.chrome_metrics['screenshots_taken'] += 1
                        
                        last_result = current_result
                        consecutive_errors = 0
                
                # Human-like delay
                if self.config['human_like_behavior']:
                    self.chrome.human_like_delay(2, 5)
                else:
                    time.sleep(self.config['bet_interval'])
                
            except Exception as e:
                consecutive_errors += 1
                self.chrome_metrics['automation_errors'] += 1
                print(f"❌ Monitoring error: {e}")
                
                if consecutive_errors > 5:
                    print("🚨 Too many consecutive errors, stopping monitoring")
                    break
                
                time.sleep(5)
    
    def _betting_loop(self):
        """Main betting loop"""
        print("💰 Chrome betting loop started")
        
        consecutive_losses = 0
        
        while self.running and self.logged_in:
            try:
                if self.paused:
                    time.sleep(1)
                    continue
                
                # Check consecutive losses
                if consecutive_losses >= self.config['max_consecutive_losses']:
                    print(f"🛑 Max consecutive losses reached ({consecutive_losses}), pausing betting")
                    time.sleep(60)  # Pause for 1 minute
                    consecutive_losses = 0
                    continue
                
                # Get betting analysis
                recent_results = self.result_collector.get_recent_results(20)
                
                if len(recent_results) >= 3:
                    analysis = self.pattern_detector.adaptive_analyze(recent_results)
                    
                    if analysis.get('should_bet'):
                        confidence = analysis.get('confidence', 0)
                        
                        if confidence >= self.config['confidence_threshold']:
                            # Place bet via Chrome
                            bet_result = self._place_chrome_bet(analysis)
                            
                            if bet_result['success']:
                                self.chrome_metrics['total_bets_placed'] += 1
                                print(f"💰 BET PLACED: {self.config['stake_amount']} KSh on {analysis['target']} | Confidence: {confidence:.2f}")
                            else:
                                self.chrome_metrics['failed_bets'] += 1
                                print(f"❌ BET FAILED: {bet_result['message']}")
                
                # Wait for next bet
                time.sleep(self.config['bet_interval'])
                
            except Exception as e:
                print(f"❌ Betting loop error: {e}")
                time.sleep(10)
    
    def _process_chrome_result(self, number: int):
        """Process result from Chrome automation"""
        # Add to result collector
        result = GameResult(number=number)
        self.result_collector.add_result(result)
        
        # Check if we had an active bet
        active_bets = self.betting_engine.active_bets
        
        for bet_id, bet in list(active_bets.items()):
            # Settle the bet
            settlement = self.betting_engine.settle_bet(bet_id, number)
            
            if settlement['success']:
                won = settlement['won']
                profit = settlement['profit']
                
                if won:
                    self.chrome_metrics['successful_bets'] += 1
                    self.chrome_metrics['total_profit'] += profit
                    print(f"✅ BET WON: +{profit} KSh | Total: {self.chrome_metrics['total_profit']:+.2f} KSh")
                else:
                    self.chrome_metrics['total_profit'] += profit
                    print(f"❌ BET LOST: {profit} KSh | Total: {self.chrome_metrics['total_profit']:+.2f} KSh")
    
    def _place_chrome_bet(self, analysis: Dict) -> Dict:
        """Place bet using Chrome automation"""
        try:
            target = analysis['target']
            stake = self.config['stake_amount']
            
            # Place bet via Chrome
            start_time = time.time()
            bet_result = self.chrome.place_bet_chrome(stake, target)
            placement_time = time.time() - start_time
            
            if bet_result['success']:
                # Create bet in engine
                engine_result = self.betting_engine.place_bet_advanced(
                    stake, target, analysis['confidence'], analysis['pattern']
                )
                
                print(f"⚡ Chrome bet placed in {placement_time*1000:.1f}ms")
                return {'success': True, 'placement_time': placement_time}
            else:
                return {'success': False, 'message': bet_result['message']}
                
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def manual_bet(self, target: str, stake: float = None) -> Dict:
        """Place manual bet via Chrome"""
        try:
            if not self.logged_in:
                return {'success': False, 'message': 'Not logged in'}
            
            stake = stake or self.config['stake_amount']
            
            result = self.chrome.place_bet_chrome(stake, target)
            
            if result['success']:
                self.chrome_metrics['total_bets_placed'] += 1
                print(f"💰 MANUAL BET: {stake} KSh on {target}")
            
            return result
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def get_chrome_balance(self) -> Dict:
        """Get balance via Chrome"""
        try:
            if not self.logged_in:
                return {'success': False, 'message': 'Not logged in'}
            
            return self.chrome.get_current_balance()
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def take_debug_screenshot(self) -> str:
        """Take screenshot for debugging"""
        try:
            filename = f"debug_{int(time.time())}.png"
            return self.chrome.take_screenshot(filename)
        except Exception as e:
            print(f"❌ Screenshot error: {e}")
            return None
    
    def get_page_info(self) -> Dict:
        """Get current page information"""
        try:
            if not self.chrome.driver:
                return {'success': False, 'message': 'Chrome not active'}
            
            return {
                'success': True,
                'url': self.chrome.driver.current_url,
                'title': self.chrome.driver.title,
                'source_length': len(self.chrome.driver.page_source)
            }
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def update_config(self, config: Dict):
        """Update bot configuration"""
        self.config.update(config)
        print(f"⚙️ Configuration updated: {config}")
    
    def pause_bot(self):
        """Pause bot operations"""
        self.paused = True
        print("⏸️ Chrome bot paused")
    
    def resume_bot(self):
        """Resume bot operations"""
        self.paused = False
        print("▶️ Chrome bot resumed")
    
    def stop_chrome_bot(self):
        """Stop Chrome betting bot"""
        try:
            self.running = False
            self.logged_in = False
            
            # Wait for threads to finish
            if self.monitoring_thread:
                self.monitoring_thread.join(timeout=5)
            if self.betting_thread:
                self.betting_thread.join(timeout=5)
            
            # Logout and close Chrome
            if self.chrome.logged_in:
                self.chrome.logout()
            
            self.chrome.close()
            
            print("⏹️ Chrome Betting Bot stopped")
            self._print_chrome_summary()
            
        except Exception as e:
            print(f"❌ Stop error: {e}")
    
    def _print_chrome_summary(self):
        """Print Chrome bot summary"""
        metrics = self.chrome_metrics
        
        print("\n" + "="*60)
        print("🌐 CHROME BETTING BOT SUMMARY")
        print("="*60)
        
        print(f"💰 Total Bets Placed: {metrics['total_bets_placed']}")
        print(f"✅ Successful Bets: {metrics['successful_bets']}")
        print(f"❌ Failed Bets: {metrics['failed_bets']}")
        print(f"💸 Total Profit: {metrics['total_profit']:+.2f} KSh")
        print(f"⚡ Chrome Response Time: {metrics['chrome_response_time']*1000:.1f}ms")
        print(f"🖼️ Screenshots Taken: {metrics['screenshots_taken']}")
        print(f"⚠️ Automation Errors: {metrics['automation_errors']}")
        
        if metrics['total_bets_placed'] > 0:
            success_rate = (metrics['successful_bets'] / metrics['total_bets_placed']) * 100
            print(f"📈 Success Rate: {success_rate:.1f}%")
        
        print("="*60)
    
    def get_chrome_status(self) -> Dict:
        """Get comprehensive Chrome bot status"""
        return {
            'running': self.running,
            'paused': self.paused,
            'logged_in': self.logged_in,
            'chrome_status': self.chrome.get_status(),
            'metrics': self.chrome_metrics,
            'config': self.config,
            'pattern_performance': self.pattern_detector.get_performance_summary(),
            'betting_engine': self.betting_engine.get_comprehensive_status()
        }

# Chrome Web Interface Integration
class ChromeWebInterface:
    def __init__(self):
        self.chrome_bot = None
        self.web_thread = None
    
    def start_chrome_web_mode(self, username: str = None, password: str = None, headless: bool = False):
        """Start Chrome bot in web mode"""
        try:
            self.chrome_bot = ChromeBettingBot(headless=headless, username=username, password=password)
            
            result = self.chrome_bot.start_chrome_bot()
            
            if result['success']:
                print("🌐 Chrome Web Interface started")
                return True
            else:
                print(f"❌ Chrome Web Interface failed: {result['message']}")
                return False
                
        except Exception as e:
            print(f"❌ Chrome Web Interface error: {e}")
            return False
    
    def stop_chrome_web_mode(self):
        """Stop Chrome web mode"""
        if self.chrome_bot:
            self.chrome_bot.stop_chrome_bot()
            self.chrome_bot = None
            print("🔒 Chrome Web Interface stopped")

# Example usage
def main():
    """Main entry point for Chrome betting bot"""
    print("🌐 CHROME BETIKA BOT")
    print("=" * 50)
    
    # Get credentials (would be from secure storage in production)
    username = input("Enter Betika username: ").strip()
    password = input("Enter Betika password: ").strip()
    
    if not username or not password:
        print("❌ Username and password required")
        return
    
    # Create and start bot
    bot = ChromeBettingBot(headless=False, username=username, password=password)
    
    try:
        result = bot.start_chrome_bot()
        
        if result['success']:
            print("🚀 Chrome bot started successfully!")
            print("💡 Commands: 'pause', 'resume', 'balance', 'screenshot', 'stop'")
            
            # Interactive mode
            while bot.running:
                try:
                    command = input("🎮 Enter command: ").strip().lower()
                    
                    if command == 'pause':
                        bot.pause_bot()
                    elif command == 'resume':
                        bot.resume_bot()
                    elif command == 'balance':
                        balance = bot.get_chrome_balance()
                        if balance['success']:
                            print(f"💰 Balance: {balance['balance']} KSh")
                        else:
                            print(f"❌ Balance error: {balance['message']}")
                    elif command == 'screenshot':
                        filename = bot.take_debug_screenshot()
                        if filename:
                            print(f"📸 Screenshot saved: {filename}")
                    elif command == 'status':
                        status = bot.get_chrome_status()
                        print(f"📊 Status: {status}")
                    elif command == 'stop':
                        break
                    else:
                        print("💡 Available commands: pause, resume, balance, screenshot, status, stop")
                        
                except KeyboardInterrupt:
                    break
                except Exception as e:
                    print(f"❌ Command error: {e}")
        
        bot.stop_chrome_bot()
        
    except Exception as e:
        print(f"❌ Main error: {e}")
        if bot:
            bot.stop_chrome_bot()

if __name__ == "__main__":
    main()
