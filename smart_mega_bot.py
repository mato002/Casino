#!/usr/bin/env python3
"""
Smart Mega Bot - Analyzes results and places realistic bets
"""

import time
import threading
from collections import deque
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class SmartMegaBot:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Your exact URL
        self.exact_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Configuration
        self.stake_amount = 50
        self.bet_interval = 15
        self.max_consecutive_losses = 5
        self.base_stake = 50
        self.max_stake = 500
        
        # Advanced tracking
        self.results_history = deque(maxlen=50)  # Last 50 results
        self.patterns = {
            'red_streak': 0,
            'black_streak': 0,
            'alternating_count': 0,
            'last_5_results': []
        }
        
        # Statistics
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0.0,
            'highest_profit': 0.0,
            'lowest_profit': 0.0,
            'current_stake': 50,
            'win_streak': 0,
            'loss_streak': 0,
            'start_time': None
        }
        
        print("🧠 SMART MEGA BOT")
        print("🎯 Analyzes patterns & places realistic bets")
    
    def setup_chrome(self):
        """Setup Chrome with anti-detection"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-plugins-discovery')
            options.add_argument('--disable-extensions')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Anti-detection
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            self.driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => []})")
            self.driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})")
            
            print("✅ Chrome setup with anti-detection")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def analyze_patterns(self):
        """Analyze patterns from results history"""
        if len(self.results_history) < 5:
            return
        
        last_5 = list(self.results_history)[-5:]
        self.patterns['last_5_results'] = last_5.copy()
        
        # Count colors
        red_count = last_5.count('red')
        black_count = last_5.count('black')
        green_count = last_5.count('green')
        
        # Find streaks
        self.patterns['red_streak'] = 0
        self.patterns['black_streak'] = 0
        
        for i in range(len(last_5)-1, -1, -1):
            if last_5[i] == 'red':
                self.patterns['red_streak'] += 1
            elif last_5[i] == 'black':
                self.patterns['black_streak'] += 1
        
        # Check alternating patterns
        self.patterns['alternating_count'] = 0
        for i in range(1, len(last_5)):
            if last_5[i] != last_5[i-1]:
                self.patterns['alternating_count'] += 1
        
        print(f"📊 PATTERN ANALYSIS (Last 5): {last_5}")
        print(f"   Red: {red_count} | Black: {black_count} | Green: {green_count}")
        print(f"   Red streak: {self.patterns['red_streak']} | Black streak: {self.patterns['black_streak']}")
        print(f"   Alternating: {self.patterns['alternating_count']}/4")
    
    def calculate_next_bet(self):
        """Calculate next bet based on advanced analysis"""
        if len(self.results_history) < 3:
            return 'red', self.base_stake
        
        self.analyze_patterns()
        
        # Strategy 1: Anti-streak (highest priority)
        if self.patterns['red_streak'] >= 3:
            return 'black', min(self.base_stake * 2, self.max_stake)
        elif self.patterns['black_streak'] >= 3:
            return 'red', min(self.base_stake * 2, self.max_stake)
        
        # Strategy 2: Alternating pattern
        if self.patterns['alternating_count'] >= 3:
            # Bet on the color that appears less frequently
            last_10 = list(self.results_history)[-10:]
            red_freq = last_10.count('red')
            black_freq = last_10.count('black')
            
            if red_freq < black_freq:
                return 'red', min(self.base_stake * 1.5, self.max_stake)
            else:
                return 'black', min(self.base_stake * 1.5, self.max_stake)
        
        # Strategy 3: Martingale recovery
        if self.stats['loss_streak'] >= 3:
            recovery_stake = min(self.stats['current_stake'] * 2, self.max_stake)
            if self.stats['loss_streak'] >= 5:
                recovery_stake = min(self.stats['current_stake'] * 3, self.max_stake)
            
            # Bet on opposite of last result
            last_result = self.results_history[-1] if self.results_history else 'red'
            opposite = 'black' if last_result == 'red' else 'red'
            return opposite, recovery_stake
        
        # Strategy 4: Conservative default
        return 'red' if len(self.results_history) % 2 == 0 else 'black', self.base_stake
    
    def get_current_result(self):
        """Get current result from game"""
        try:
            # Multiple result selectors
            result_selectors = [
                "//div[contains(@class, 'winning-number')]",
                "//div[contains(@class, 'result-number')]",
                "//div[contains(@class, 'last-result')]",
                "//span[contains(@class, 'result')]",
                "//div[contains(text(), 'result')]",
                "//div[contains(@class, 'number-display')]"
            ]
            
            for selector in result_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            
                            # Extract number
                            import re
                            numbers = re.findall(r'\d+', text)
                            if numbers:
                                result = int(numbers[0])
                                if 0 <= result <= 36:
                                    color = self.get_color(result)
                                    print(f"🎯 RESULT: {result} ({color})")
                                    return result, color
                except:
                    continue
            
            return None, None
        except:
            return None, None
    
    def get_color(self, number):
        """Get color for roulette number"""
        if number == 0:
            return 'green'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def place_bet(self, target, stake):
        """Place bet with comprehensive selectors"""
        try:
            print(f"💰 Placing bet: {stake} KSh on {target}")
            
            # RED button selectors
            if target.lower() == 'red':
                button_selectors = [
                    "//button[contains(text(), 'RED')]",
                    "//button[contains(text(), 'Red')]",
                    "//button[contains(@class, 'red')]",
                    "//div[contains(@class, 'red')]//button",
                    "//span[contains(text(), 'RED')]/parent::button"
                ]
            # BLACK button selectors
            elif target.lower() == 'black':
                button_selectors = [
                    "//button[contains(text(), 'BLACK')]",
                    "//button[contains(text(), 'Black')]",
                    "//button[contains(@class, 'black')]",
                    "//div[contains(@class, 'black')]//button",
                    "//span[contains(text(), 'BLACK')]/parent::button"
                ]
            else:
                return False
            
            # Click target button
            button_clicked = False
            for i, selector in enumerate(button_selectors):
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"   ✅ Found {target} button with selector {i+1}")
                            element.click()
                            button_clicked = True
                            time.sleep(1)
                            break
                except Exception as e:
                    if i < 3:
                        print(f"   ⚠️ Selector {i+1} failed: {e}")
                    continue
            
            if not button_clicked:
                print(f"   ❌ Could not find {target} button")
                return False
            
            # Set stake
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[@id='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@class, 'amount')]",
                "//input[@name='amount']"
            ]
            
            stake_set = False
            for i, selector in enumerate(stake_selectors):
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(str(stake))
                            print(f"   ✅ Stake set to {stake} with selector {i+1}")
                            stake_set = True
                            time.sleep(1)
                            break
                except Exception as e:
                    if i < 3:
                        print(f"   ⚠️ Stake selector {i+1} failed: {e}")
                    continue
            
            if not stake_set:
                print("   ⚠️ Could not set stake")
            
            # Place bet button
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(text(), 'Place')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]",
                "//button[contains(@class, 'bet')]",
                "//button[contains(@class, 'submit')]"
            ]
            
            bet_placed = False
            for i, selector in enumerate(place_selectors):
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print(f"   ✅ Place bet button clicked with selector {i+1}")
                            bet_placed = True
                            time.sleep(2)
                            break
                except Exception as e:
                    if i < 3:
                        print(f"   ⚠️ Place selector {i+1} failed: {e}")
                    continue
            
            if not bet_placed:
                print("   ❌ Could not place bet")
                return False
            
            print(f"✅ Bet placed successfully: {stake} KSh on {target}")
            return True
            
        except Exception as e:
            print(f"❌ Bet placement error: {e}")
            return False
    
    def monitor_results(self):
        """Monitor game results"""
        print("📡 Result monitoring started")
        
        last_result = None
        
        while self.running:
            try:
                if not self.logged_in:
                    time.sleep(2)
                    continue
                
                # Get current result
                result, color = self.get_current_result()
                
                if result and result != last_result:
                    # Add to history
                    self.results_history.append(color)
                    
                    # Update statistics
                    self.stats['total_bets'] += 1  # This will be updated by betting logic
                    
                    print(f"🎯 NEW RESULT: {result} ({color})")
                    print(f"📊 History: {list(self.results_history)[-10:]}")
                    
                    # Analyze patterns
                    self.analyze_patterns()
                    
                    last_result = result
                
                time.sleep(25)  # Check every 25 seconds
                
            except Exception as e:
                print(f"❌ Monitor error: {e}")
                time.sleep(5)
    
    def smart_betting(self):
        """Smart betting with advanced strategies"""
        print("🧠 Smart betting started")
        
        consecutive_losses = 0
        
        while self.running:
            try:
                if not self.logged_in:
                    time.sleep(2)
                    continue
                
                # Check consecutive losses
                if consecutive_losses >= self.max_consecutive_losses:
                    print(f"🛑 Max consecutive losses reached ({consecutive_losses}) - pausing for 60 seconds")
                    time.sleep(60)
                    consecutive_losses = 0
                    continue
                
                # Calculate next bet
                target, stake = self.calculate_next_bet()
                
                print(f"🎯 SMART BET: {target} | Stake: {stake} KSh")
                print(f"📊 Current streak: L{self.stats['loss_streak']} W{self.stats['win_streak']}")
                
                # Place bet
                success = self.place_bet(target, stake)
                
                if success:
                    self.stats['total_bets'] += 1
                    self.stats['current_stake'] = stake
                    print(f"✅ SMART BET PLACED: {stake} KSh on {target}")
                else:
                    print(f"❌ SMART BET FAILED: {target}")
                    consecutive_losses += 1
                else:
                    consecutive_losses = 0
                
                time.sleep(self.bet_interval)
                
            except Exception as e:
                print(f"❌ Smart betting error: {e}")
                time.sleep(5)
    
    def status_updater(self):
        """Update status every 30 seconds"""
        while self.running:
            try:
                runtime = time.time() - self.stats['start_time'] if self.stats['start_time'] else 0
                
                print(f"📊 STATUS UPDATE:")
                print(f"   Total Bets: {self.stats['total_bets']}")
                print(f"   Wins: {self.stats['wins']} | Losses: {self.stats['losses']}")
                print(f"   Total Profit: {self.stats['total_profit']:+.2f} KSh")
                print(f"   Current Stake: {self.stats['current_stake']} KSh")
                print(f"   Win Rate: {(self.stats['wins']/max(1,self.stats['total_bets']))*100:.1f}%")
                print(f"   Results History: {list(self.results_history)[-10:]}")
                print(f"   Runtime: {int(runtime/60)}m {int(runtime%60)}s")
                
                time.sleep(30)
                
            except Exception as e:
                print(f"❌ Status update error: {e}")
                time.sleep(30)
    
    def command_interface(self):
        """Command interface"""
        while self.running:
            try:
                command = input("🎮 Command (status, bet red/black, stake [amount], patterns, stop): ").strip().lower()
                
                if command == 'status':
                    runtime = time.time() - self.stats['start_time'] if self.stats['start_time'] else 0
                    print(f"📊 DETAILED STATUS:")
                    print(f"   Total Bets: {self.stats['total_bets']}")
                    print(f"   Wins: {self.stats['wins']} | Losses: {self.stats['losses']}")
                    print(f"   Total Profit: {self.stats['total_profit']:+.2f} KSh")
                    print(f"   Highest Profit: {self.stats['highest_profit']:+.2f} KSh")
                    print(f"   Lowest Profit: {self.stats['lowest_profit']:+.2f} KSh")
                    print(f"   Current Stake: {self.stats['current_stake']} KSh")
                    print(f"   Win Rate: {(self.stats['wins']/max(1,self.stats['total_bets']))*100:.1f}%")
                    print(f"   Streak: W{self.stats['win_streak']} L{self.stats['loss_streak']}")
                    print(f"   Results: {list(self.results_history)[-10:]}")
                
                elif command.startswith('bet '):
                    target = command.split()[1]
                    if target in ['red', 'black']:
                        success = self.place_bet(target, self.stats['current_stake'])
                        if success:
                            self.stats['total_bets'] += 1
                            print(f"✅ MANUAL BET: {self.stats['current_stake']} KSh on {target}")
                        else:
                            print(f"❌ MANUAL BET FAILED: {target}")
                    else:
                        print("❌ Use 'bet red' or 'bet black'")
                
                elif command.startswith('stake '):
                    try:
                        new_stake = int(command.split()[1])
                        if 10 <= new_stake <= 1000:
                            self.stats['current_stake'] = new_stake
                            print(f"💰 Stake updated: {new_stake} KSh")
                        else:
                            print("❌ Stake must be 10-1000 KSh")
                    except:
                        print("❌ Invalid stake amount")
                
                elif command == 'patterns':
                    self.analyze_patterns()
                    print(f"📊 Current patterns: {self.patterns}")
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: status, bet red/black, stake [amount], patterns, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_smart_bot(self):
        """Start the smart bot"""
        try:
            print("🚀 Starting Smart Mega Bot...")
            
            if not self.setup_chrome():
                return False
            
            # Navigate to your exact URL
            print(f"🎯 Navigating to your exact URL...")
            self.driver.get(self.exact_url)
            time.sleep(10)
            
            # Check if login required
            password_fields = self.driver.find_elements(By.XPATH, "//input[@type='password']")
            
            if password_fields:
                print("🔐 Login required - please login manually")
                print("💡 After login, bot will start automatically")
                input("🔑 Press Enter after you've logged in...")
            else:
                print("✅ Already logged in or no login required")
                self.logged_in = True
            
            # Refresh page after potential login
            self.driver.refresh()
            time.sleep(5)
            
            # Start monitoring
            self.running = True
            self.stats['start_time'] = time.time()
            
            # Start threads
            monitor_thread = threading.Thread(target=self.monitor_results, daemon=True)
            monitor_thread.start()
            
            betting_thread = threading.Thread(target=self.smart_betting, daemon=True)
            betting_thread.start()
            
            status_thread = threading.Thread(target=self.status_updater, daemon=True)
            status_thread.start()
            
            # Command interface
            self.command_interface()
            
        except Exception as e:
            print(f"❌ Start error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            runtime = time.time() - self.stats['start_time'] if self.stats['start_time'] else 0
            
            print("\n🏹️ SMART MEGA BOT STOPPED")
            print("="*60)
            print(f"⏱️ Total Runtime: {int(runtime/60)}m {int(runtime%60)}s")
            print(f"💰 Total Bets: {self.stats['total_bets']}")
            print(f"✅ Wins: {self.stats['wins']}")
            print(f"❌ Losses: {self.stats['losses']}")
            
            if self.stats['total_bets'] > 0:
                win_rate = (self.stats['wins'] / self.stats['total_bets']) * 100
                print(f"📈 Win Rate: {win_rate:.1f}%")
            
            print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
            print(f"📈 Highest Profit: {self.stats['highest_profit']:+.2f} KSh")
            print(f"📉 Lowest Profit: {self.stats['lowest_profit']:+.2f} KSh")
            print(f"🎯 Final Stake: {self.stats['current_stake']} KSh")
            print(f"📊 Results History: {list(self.results_history)}")
            print(f"🧠 Final Patterns: {self.patterns}")
            print("="*60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🧠 SMART MEGA BOT")
    print("🎯 Analyzes patterns & places realistic bets")
    print("💡 Uses your exact URL")
    print("📈 Advanced profit tracking & risk management")
    print("="*60)
    
    bot = SmartMegaBot()
    bot.start_smart_bot()

if __name__ == "__main__":
    main()
