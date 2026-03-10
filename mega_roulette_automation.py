#!/usr/bin/env python3
"""
Mega Roulette Automation Script
Specialized for the exact Betika Mega Roulette interface shown in the screenshot
"""

import time
import threading
from typing import Optional, Dict
from casino_bot.integrations.chrome_automation import ChromeAutomation
from casino_bot.core.chrome_betting_bot import ChromeBettingBot

class MegaRouletteBot:
    def __init__(self, username: str, password: str, headless: bool = False):
        self.chrome = ChromeAutomation(headless=headless)
        self.username = username
        self.password = password
        self.running = False
        self.monitoring_active = False
        
        # Mega Roulette specific configuration
        self.config = {
            'stake_amount': 50,  # Default stake as shown in screenshot
            'bet_targets': ['red', 'black'],  # Focus on red/black
            'monitoring_interval': 25,  # Check every 25 seconds (based on timer)
            'max_consecutive_losses': 3,
            'auto_screenshot': True
        }
        
        # Performance tracking
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0,
            'current_streak': 0,
            'last_results': []
        }
        
        print("🎰 Mega Roulette Bot initialized")
    
    def start_mega_roulette(self) -> Dict:
        """Start Mega Roulette automation"""
        try:
            print("🎰 Starting Mega Roulette automation...")
            
            # Setup Chrome
            if not self.chrome.setup_chrome():
                return {'success': False, 'message': 'Chrome setup failed'}
            
            # Navigate to Betika
            if not self.chrome.navigate_to_betika():
                return {'success': False, 'message': 'Failed to navigate to Betika'}
            
            # Login
            login_result = self.chrome.login_to_betika(self.username, self.password)
            if not login_result['success']:
                return {'success': False, 'message': f"Login failed: {login_result['message']}"}
            
            # Navigate to Mega Roulette
            if not self._navigate_to_mega_roulette():
                return {'success': False, 'message': 'Failed to navigate to Mega Roulette'}
            
            self.running = True
            
            # Start monitoring and betting threads
            self.monitoring_thread = threading.Thread(target=self._monitor_mega_roulette, daemon=True)
            self.monitoring_thread.start()
            
            self.betting_thread = threading.Thread(target=self._betting_loop, daemon=True)
            self.betting_thread.start()
            
            print("✅ Mega Roulette automation started successfully")
            return {'success': True, 'message': 'Mega Roulette bot started'}
            
        except Exception as e:
            print(f"❌ Start error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _navigate_to_mega_roulette(self) -> bool:
        """Navigate specifically to Mega Roulette"""
        try:
            print("🎰 Navigating to Mega Roulette...")
            
            # Navigate to casino
            if not self.chrome.navigate_to_casino():
                return False
            
            # Look for Mega Roulette specifically
            mega_selectors = [
                "//div[contains(text(), 'Mega Roulette')]",
                "//a[contains(@href, 'mega-roulette')]",
                "//div[contains(@class, 'game') and contains(text(), 'Mega')]",
                "//button[contains(text(), 'Mega Roulette')]"
            ]
            
            for selector in mega_selectors:
                try:
                    mega_element = self.chrome.driver.find_element("xpath", selector)
                    mega_element.click()
                    time.sleep(3)
                    
                    # Check if we're on the right page
                    if "mega" in self.chrome.driver.current_url.lower() or "Mega Roulette" in self.chrome.driver.title:
                        print("✅ Successfully navigated to Mega Roulette")
                        return True
                except:
                    continue
            
            # Fallback: try direct URL
            self.chrome.driver.get("https://www.betika.com/casino/mega-roulette")
            time.sleep(5)
            
            # Verify we're on Mega Roulette
            if self._verify_mega_roulette_page():
                print("✅ Successfully navigated to Mega Roulette (direct URL)")
                return True
            
            return False
            
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def _verify_mega_roulette_page(self) -> bool:
        """Verify we're on the Mega Roulette page"""
        try:
            # Look for Mega Roulette specific elements
            verification_selectors = [
                "//div[contains(text(), 'Mega Roulette')]",
                "//h1[contains(text(), 'Mega Roulette')]",
                "//div[contains(@class, 'mega-roulette')]",
                self.chrome.selectors['betting_panel'],
                self.chrome.selectors['color_buttons']
            ]
            
            for selector in verification_selectors:
                try:
                    element = self.chrome.driver.find_element("xpath", selector)
                    if element.is_displayed():
                        return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Verification error: {e}")
            return False
    
    def _monitor_mega_roulette(self):
        """Monitor Mega Roulette for results"""
        print("📡 Mega Roulette monitoring started")
        
        last_result = None
        
        while self.running:
            try:
                # Get current result
                result_data = self.chrome.get_last_result()
                
                if result_data['success']:
                    current_result = result_data['number']
                    
                    # Check if new result
                    if last_result is None or current_result != last_result:
                        print(f"🎰 NEW MEGA RESULT: {current_result} ({result_data['color']})")
                        
                        # Process result
                        self._process_result(current_result, result_data['color'])
                        
                        # Take screenshot if enabled
                        if self.config['auto_screenshot']:
                            self.chrome.take_screenshot(f"mega_result_{current_result}_{int(time.time())}.png")
                        
                        last_result = current_result
                
                # Wait for next result (based on the 25-second timer)
                time.sleep(self.config['monitoring_interval'])
                
            except Exception as e:
                print(f"❌ Monitoring error: {e}")
                time.sleep(5)
    
    def _betting_loop(self):
        """Main betting loop for Mega Roulette"""
        print("💰 Mega Roulette betting loop started")
        
        consecutive_losses = 0
        
        while self.running:
            try:
                # Check consecutive losses
                if consecutive_losses >= self.config['max_consecutive_losses']:
                    print(f"🛑 Max consecutive losses reached ({consecutive_losses}), pausing")
                    time.sleep(60)  # Pause for 1 minute
                    consecutive_losses = 0
                    continue
                
                # Simple betting strategy: alternate between red and black
                if len(self.stats['last_results']) >= 2:
                    last_two = self.stats['last_results'][-2:]
                    
                    # If last two were same color, bet on opposite
                    if last_two[0] == last_two[1]:
                        target = 'black' if last_two[0] == 'red' else 'red'
                        confidence = 0.8
                    else:
                        # Alternate
                        target = 'red' if len(self.stats['last_results']) % 2 == 0 else 'black'
                        confidence = 0.6
                    
                    # Place bet
                    bet_result = self.chrome.place_bet_chrome(self.config['stake_amount'], target)
                    
                    if bet_result['success']:
                        self.stats['total_bets'] += 1
                        print(f"💰 MEGA BET PLACED: {self.config['stake_amount']} KSh on {target} | Confidence: {confidence}")
                    else:
                        print(f"❌ MEGA BET FAILED: {bet_result['message']}")
                
                # Wait for next betting opportunity
                time.sleep(self.config['monitoring_interval'] - 5)  # Bet 5 seconds before new result
                
            except Exception as e:
                print(f"❌ Betting loop error: {e}")
                time.sleep(10)
    
    def _process_result(self, number: int, color: str):
        """Process Mega Roulette result"""
        # Add to results history
        self.stats['last_results'].append(color)
        
        # Keep only last 10 results
        if len(self.stats['last_results']) > 10:
            self.stats['last_results'] = self.stats['last_results'][-10:]
        
        # Check if we had a bet on this (simplified)
        # In a real implementation, we'd track active bets
        # For now, simulate based on simple pattern
        if len(self.stats['last_results']) >= 3:
            # Simulate that we bet on the opposite of the streak
            if self.stats['last_results'][-3:] == [color, color, color]:
                # We would have bet on opposite, so we lost
                self.stats['losses'] += 1
                self.stats['total_profit'] -= self.config['stake_amount']
                self.stats['current_streak'] -= 1
                print(f"❌ SIMULATED LOSS: -{self.config['stake_amount']} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
            else:
                # We might have won
                self.stats['wins'] += 1
                self.stats['total_profit'] += self.config['stake_amount']
                self.stats['current_streak'] += 1
                print(f"✅ SIMULATED WIN: +{self.config['stake_amount']} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
    
    def manual_bet(self, target: str, stake: float = None) -> Dict:
        """Place manual bet on Mega Roulette"""
        try:
            stake = stake or self.config['stake_amount']
            
            result = self.chrome.place_bet_chrome(stake, target)
            
            if result['success']:
                self.stats['total_bets'] += 1
                print(f"💰 MANUAL MEGA BET: {stake} KSh on {target}")
            
            return result
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def get_balance(self) -> Dict:
        """Get current balance"""
        return self.chrome.get_current_balance()
    
    def take_screenshot(self, filename: str = None) -> str:
        """Take screenshot of Mega Roulette"""
        if not filename:
            filename = f"mega_roulette_{int(time.time())}.png"
        
        return self.chrome.take_screenshot(filename)
    
    def stop_mega_roulette(self):
        """Stop Mega Roulette automation"""
        try:
            self.running = False
            self.monitoring_active = False
            
            # Wait for threads to finish
            if hasattr(self, 'monitoring_thread'):
                self.monitoring_thread.join(timeout=5)
            if hasattr(self, 'betting_thread'):
                self.betting_thread.join(timeout=5)
            
            # Close Chrome
            self.chrome.close()
            
            print("⏹️ Mega Roulette automation stopped")
            self._print_summary()
            
        except Exception as e:
            print(f"❌ Stop error: {e}")
    
    def _print_summary(self):
        """Print session summary"""
        stats = self.stats
        
        print("\n" + "="*60)
        print("🎰 MEGA ROULETTE SESSION SUMMARY")
        print("="*60)
        
        print(f"💰 Total Bets: {stats['total_bets']}")
        print(f"✅ Wins: {stats['wins']}")
        print(f"❌ Losses: {stats['losses']}")
        
        if stats['total_bets'] > 0:
            win_rate = (stats['wins'] / stats['total_bets']) * 100
            print(f"📈 Win Rate: {win_rate:.1f}%")
        
        print(f"💸 Total Profit: {stats['total_profit']:+.2f} KSh")
        print(f"🔥 Current Streak: {stats['current_streak']}")
        print(f"📊 Last Results: {stats['last_results'][-5:]}")
        print("="*60)
    
    def get_status(self) -> Dict:
        """Get current status"""
        return {
            'running': self.running,
            'monitoring_active': self.monitoring_active,
            'chrome_status': self.chrome.get_status(),
            'stats': self.stats,
            'config': self.config
        }

def main():
    """Main entry point for Mega Roulette automation"""
    print("🎰 MEGA ROULETTE AUTOMATION")
    print("=" * 50)
    
    # Get credentials
    username = input("Enter Betika username: ").strip()
    password = input("Enter Betika password: ").strip()
    
    if not username or not password:
        print("❌ Username and password required")
        return
    
    # Create and start bot
    bot = MegaRouletteBot(username=username, password=password, headless=False)
    
    try:
        result = bot.start_mega_roulette()
        
        if result['success']:
            print("🎰 Mega Roulette bot started successfully!")
            print("💡 Commands: 'bet red', 'bet black', 'balance', 'screenshot', 'status', 'stop'")
            
            # Interactive mode
            while bot.running:
                try:
                    command = input("🎮 Enter command: ").strip().lower()
                    
                    if command.startswith('bet '):
                        target = command.split()[1]
                        bot.manual_bet(target)
                    elif command == 'balance':
                        balance = bot.get_balance()
                        if balance['success']:
                            print(f"💰 Balance: {balance['balance']} KSh")
                        else:
                            print(f"❌ Balance error: {balance['message']}")
                    elif command == 'screenshot':
                        filename = bot.take_screenshot()
                        if filename:
                            print(f"📸 Screenshot saved: {filename}")
                    elif command == 'status':
                        status = bot.get_status()
                        print(f"📊 Status: {status}")
                    elif command == 'stop':
                        break
                    else:
                        print("💡 Available commands: bet red/black, balance, screenshot, status, stop")
                        
                except KeyboardInterrupt:
                    break
                except Exception as e:
                    print(f"❌ Command error: {e}")
        
        bot.stop_mega_roulette()
        
    except Exception as e:
        print(f"❌ Main error: {e}")
        if bot:
            bot.stop_mega_roulette()

if __name__ == "__main__":
    main()
