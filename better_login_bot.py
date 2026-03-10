#!/usr/bin/env python3
"""
Better Login Bot - Handles account login more effectively
"""

import time
import threading
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BetterLoginBot:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Configuration
        self.username = None
        self.password = None
        self.exact_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Bot settings
        self.stake_amount = 50
        self.bet_interval = 15
        self.max_consecutive_losses = 3
        self.base_stake = 50
        self.max_stake = 200
        
        # Statistics
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0.0,
            'current_stake': 50,
            'win_streak': 0,
            'loss_streak': 0,
            'start_time': None,
            'login_attempts': 0
        }
        
        # Results tracking
        self.results_history = []
        
        print("🔐 BETTER LOGIN BOT")
        print("🎯 Handles account login effectively")
    
    def setup_chrome(self):
        """Setup Chrome with better anti-detection"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-web-security')
            options.add_argument('--allow-running-insecure-content')
            options.add_argument('--disable-features=VizDisplayCompositor')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Enhanced anti-detection
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            self.driver.execute_script("Object.defineProperty(navigator, 'plugins', {get: () => []})")
            self.driver.execute_script("Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})")
            self.driver.execute_script("window.navigator.chrome = {runtime: {}}")
            
            print("✅ Chrome setup with enhanced anti-detection")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def get_credentials(self):
        """Get login credentials from user"""
        print("🔐 CREDENTIALS REQUIRED")
        print("💡 You can enter credentials now or use saved ones")
        
        # Try to load saved credentials
        try:
            with open("betika_credentials.json", "r") as f:
                import json
                saved = json.load(f)
                print(f"💾 Found saved credentials for: {saved.get('username', 'Not found')}")
                
                use_saved = input("🔑 Use saved credentials? (y/n): ").strip().lower()
                if use_saved == 'y':
                    self.username = saved.get('username')
                    self.password = saved.get('password')
                    print(f"✅ Using saved credentials for {self.username}")
                    return True
        except:
            print("💾 No saved credentials found")
        
        # Get manual credentials
        self.username = input("👤 Enter Betika username: ").strip()
        self.password = input("🔑 Enter Betika password: ").strip()
        
        # Offer to save credentials
        save_credentials = input("💾 Save credentials for future use? (y/n): ").strip().lower()
        if save_credentials == 'y':
            try:
                import json
                with open("betika_credentials.json", "w") as f:
                    json.dump({"username": self.username, "password": self.password}, f, indent=2)
                print("✅ Credentials saved successfully")
            except Exception as e:
                print(f"❌ Error saving credentials: {e}")
        
        return True
    
    def smart_login(self):
        """Smart login with multiple strategies"""
        try:
            print("🔐 Starting smart login process...")
            self.stats['login_attempts'] += 1
            
            # Strategy 1: Direct navigation to login page
            print("📍 Strategy 1: Direct login page navigation")
            self.driver.get("https://www.betika.com/en-ke/login")
            time.sleep(3)
            
            # Try to find and fill login form
            login_success = self.attempt_login()
            
            if login_success:
                print("✅ Strategy 1 successful - logged in!")
                return True
            
            # Strategy 2: Navigate to homepage then login
            print("📍 Strategy 2: Homepage navigation")
            self.driver.get("https://www.betika.com")
            time.sleep(3)
            
            # Look for login button on homepage
            login_button_selectors = [
                "//a[contains(text(), 'Login')]",
                "//button[contains(text(), 'Login')]",
                "//a[contains(@href, 'login')]",
                "//div[contains(@class, 'login')]//a",
                "//span[contains(text(), 'Login')]/parent::a"
            ]
            
            login_button_found = False
            for selector in login_button_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"✅ Found login button: {selector}")
                            element.click()
                            time.sleep(3)
                            login_button_found = True
                            break
                except:
                    continue
            
            if not login_button_found:
                print("❌ Could not find login button on homepage")
                return False
            
            # Try login on login page
            login_success = self.attempt_login()
            
            if login_success:
                print("✅ Strategy 2 successful - logged in!")
                return True
            
            # Strategy 3: Try direct game URL (might trigger login)
            print("📍 Strategy 3: Direct game URL")
            self.driver.get(self.exact_url)
            time.sleep(5)
            
            # Check if already logged in
            if self.check_login_status():
                print("✅ Strategy 3 successful - already logged in!")
                return True
            
            # Look for login prompt on game page
            login_prompt_selectors = [
                "//button[contains(text(), 'Click to login')]",
                "//a[contains(text(), 'Click to login')]",
                "//button[contains(text(), 'Login')]",
                "//div[contains(@class, 'login-prompt')]"
            ]
            
            login_prompt_found = False
            for selector in login_prompt_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"✅ Found login prompt: {selector}")
                            element.click()
                            time.sleep(3)
                            login_prompt_found = True
                            break
                except:
                    continue
            
            if not login_prompt_found:
                print("❌ Could not find login prompt on game page")
                return False
            
            # Try login after clicking prompt
            login_success = self.attempt_login()
            
            if login_success:
                print("✅ Strategy 3 successful - logged in!")
                return True
            
            print("❌ All login strategies failed")
            return False
            
        except Exception as e:
            print(f"❌ Smart login error: {e}")
            return False
    
    def attempt_login(self):
        """Attempt to fill and submit login form"""
        try:
            print("🔑 Attempting login form...")
            
            # Wait for page to load
            time.sleep(2)
            
            # Username input selectors
            username_selectors = [
                "//input[@name='username']",
                "//input[@name='email']",
                "//input[@type='text']",
                "//input[contains(@placeholder, 'username')]",
                "//input[contains(@placeholder, 'email')]",
                "//input[@id='username']",
                "//input[@id='email']"
            ]
            
            username_filled = False
            for selector in username_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(self.username)
                            print(f"✅ Username filled with selector: {selector}")
                            username_filled = True
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Password input selectors
            password_selectors = [
                "//input[@name='password']",
                "//input[@type='password']",
                "//input[contains(@placeholder, 'password')]",
                "//input[@id='password']"
            ]
            
            password_filled = False
            for selector in password_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(self.password)
                            print(f"✅ Password filled with selector: {selector}")
                            password_filled = True
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not username_filled or not password_filled:
                print("❌ Could not fill login form")
                return False
            
            # Submit button selectors
            submit_selectors = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'Sign In')]",
                "//button[contains(text(), 'Log In')]",
                "//input[@type='submit']",
                "//button[contains(@class, 'submit')]",
                "//button[contains(@class, 'login')]"
            ]
            
            submit_clicked = False
            for selector in submit_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print(f"✅ Submit button clicked with selector: {selector}")
                            submit_clicked = True
                            time.sleep(3)
                            break
                except:
                    continue
            
            if not submit_clicked:
                print("❌ Could not submit login form")
                return False
            
            # Wait for login to complete
            print("⏳ Waiting for login to complete...")
            time.sleep(5)
            
            # Check if login successful
            if self.check_login_status():
                print("✅ Login successful!")
                return True
            else:
                print("❌ Login may have failed")
                return False
                
        except Exception as e:
            print(f"❌ Login attempt error: {e}")
            return False
    
    def check_login_status(self):
        """Check if logged in with multiple methods"""
        try:
            # Method 1: Check for logout indicators
            logout_indicators = [
                "//input[@type='password']",
                "//input[@name='password']",
                "//button[contains(text(), 'Login')]",
                "//a[contains(text(), 'Login')]",
                "//form[contains(@class, 'login')]"
            ]
            
            for indicator in logout_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return False  # Not logged in
                except:
                    continue
            
            # Method 2: Check for login indicators
            login_indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]",
                "//div[contains(@class, 'user-profile')]",
                "//span[contains(@class, 'username')]",
                "//div[contains(text(), 'KSh')]",
                "//button[contains(text(), 'Logout')]",
                "//a[contains(text(), 'Logout')]"
            ]
            
            for indicator in login_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True  # Logged in
                except:
                    continue
            
            # Method 3: URL check
            current_url = self.driver.current_url.lower()
            if 'login' not in current_url:
                return True
            
            return False
            
        except Exception as e:
            print(f"❌ Login status check error: {e}")
            return False
    
    def navigate_to_game(self):
        """Navigate to the game after successful login"""
        try:
            print(f"🎯 Navigating to Mega Roulette...")
            self.driver.get(self.exact_url)
            time.sleep(10)
            
            # Verify we're on the right page
            current_url = self.driver.current_url
            if self.exact_url in current_url:
                print("✅ Successfully navigated to Mega Roulette!")
                return True
            else:
                print("⚠️ May have been redirected")
                return False
                
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def get_current_result(self):
        """Get current result from game"""
        try:
            result_selectors = [
                "//div[contains(@class, 'winning-number')]",
                "//div[contains(@class, 'result-number')]",
                "//div[contains(@class, 'last-result')]",
                "//span[contains(@class, 'result')]",
                "//div[contains(text(), 'result')]"
            ]
            
            for selector in result_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            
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
            
            # Target button selectors
            if target.lower() == 'red':
                button_selectors = [
                    "//button[contains(text(), 'RED')]",
                    "//button[contains(text(), 'Red')]",
                    "//button[contains(@class, 'red')]",
                    "//div[contains(@class, 'red')]//button"
                ]
            elif target.lower() == 'black':
                button_selectors = [
                    "//button[contains(text(), 'BLACK')]",
                    "//button[contains(text(), 'Black')]",
                    "//button[contains(@class, 'black')]",
                    "//div[contains(@class, 'black')]//button"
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
                except:
                    continue
            
            if not button_clicked:
                print(f"   ❌ Could not find {target} button")
                return False
            
            # Stake input selectors
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[@id='stake']",
                "//input[contains(@placeholder, 'stake')]"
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
                except:
                    continue
            
            # Place bet button selectors
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]"
            ]
            
            bet_placed = False
            for i, selector in enumerate(place_selectors):
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"   ✅ Place bet button clicked with selector {i+1}")
                            element.click()
                            bet_placed = True
                            time.sleep(2)
                            break
                except:
                    continue
            
            if not bet_placed:
                print("   ❌ Could not place bet")
                return False
            
            print(f"✅ Bet placed successfully: {stake} KSh on {target}")
            return True
            
        except Exception as e:
            print(f"❌ Bet placement error: {e}")
            return False
    
    def smart_betting_loop(self):
        """Smart betting with profit tracking"""
        print("🧠 Smart betting loop started")
        
        consecutive_losses = 0
        
        while self.running:
            try:
                if not self.logged_in:
                    time.sleep(2)
                    continue
                
                # Check consecutive losses
                if consecutive_losses >= self.max_consecutive_losses:
                    print(f"🛑 Max consecutive losses ({consecutive_losses}) - pausing for 60 seconds")
                    time.sleep(60)
                    consecutive_losses = 0
                    continue
                
                # Simple betting strategy
                if len(self.results_history) == 0:
                    target = 'red'
                elif len(self.results_history) == 1:
                    target = 'black'
                else:
                    # Bet against streak
                    last_two = self.results_history[-2:]
                    if last_two[0] == last_two[1]:
                        target = 'black' if last_two[0] == 'red' else 'red'
                    else:
                        target = 'red' if len(self.results_history) % 2 == 0 else 'black'
                
                print(f"🎯 Next bet: {target} | Stake: {self.stats['current_stake']} KSh")
                
                # Place bet
                success = self.place_bet(target, self.stats['current_stake'])
                
                if success:
                    self.stats['total_bets'] += 1
                    print(f"✅ BET PLACED: {self.stats['current_stake']} KSh on {target}")
                    consecutive_losses = 0
                else:
                    print(f"❌ BET FAILED: {target}")
                    consecutive_losses += 1
                
                time.sleep(self.bet_interval)
                
            except Exception as e:
                print(f"❌ Betting loop error: {e}")
                time.sleep(5)
    
    def monitor_results(self):
        """Monitor game results and update statistics"""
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
                    print(f"🎯 NEW RESULT: {result} ({color})")
                    
                    # Add to history
                    self.results_history.append(color)
                    
                    # Update statistics
                    if len(self.results_history) >= 2:
                        # Check if we won or lost the last bet
                        last_bet_color = 'red' if len(self.results_history) % 2 == 1 else 'black'
                        
                        if color == last_bet_color:
                            # We won
                            self.stats['wins'] += 1
                            self.stats['total_profit'] += self.stats['current_stake']
                            self.stats['win_streak'] += 1
                            self.stats['loss_streak'] = 0
                            print(f"✅ WIN! +{self.stats['current_stake']} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                        else:
                            # We lost
                            self.stats['losses'] += 1
                            self.stats['total_profit'] -= self.stats['current_stake']
                            self.stats['loss_streak'] += 1
                            self.stats['win_streak'] = 0
                            print(f"❌ LOSS! -{self.stats['current_stake']} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                    
                    # Track profit limits
                    if self.stats['total_profit'] > self.stats.get('highest_profit', 0):
                        self.stats['highest_profit'] = self.stats['total_profit']
                    
                    if self.stats['total_profit'] < self.stats.get('lowest_profit', 0):
                        self.stats['lowest_profit'] = self.stats['total_profit']
                    
                    last_result = result
                    print(f"📊 Results: {self.results_history[-10:]}")
                
                time.sleep(25)  # Check every 25 seconds
                
            except Exception as e:
                print(f"❌ Monitor error: {e}")
                time.sleep(5)
    
    def command_interface(self):
        """Command interface"""
        while self.running:
            try:
                command = input("🎮 Command (status, bet red/black, stake [amount], results, stop): ").strip().lower()
                
                if command == 'status':
                    runtime = time.time() - self.stats['start_time'] if self.stats['start_time'] else 0
                    win_rate = (self.stats['wins'] / max(1, self.stats['total_bets'])) * 100 if self.stats['total_bets'] > 0 else 0
                    
                    print(f"📊 STATUS:")
                    print(f"   Logged In: {'✅' if self.logged_in else '❌'}")
                    print(f"   Total Bets: {self.stats['total_bets']}")
                    print(f"   Wins: {self.stats['wins']} | Losses: {self.stats['losses']}")
                    print(f"   Win Rate: {win_rate:.1f}%")
                    print(f"   Total Profit: {self.stats['total_profit']:+.2f} KSh")
                    print(f"   Current Stake: {self.stats['current_stake']} KSh")
                    print(f"   Win Streak: {self.stats['win_streak']} | Loss Streak: {self.stats['loss_streak']}")
                    print(f"   Highest Profit: {self.stats.get('highest_profit', 0):+.2f} KSh")
                    print(f"   Lowest Profit: {self.stats.get('lowest_profit', 0):+.2f} KSh")
                    print(f"   Login Attempts: {self.stats['login_attempts']}")
                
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
                
                elif command == 'results':
                    print(f"📊 Results History: {self.results_history[-20:]}")
                    print(f"📈 Total Results: {len(self.results_history)}")
                    
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: status, bet red/black, stake [amount], results, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_bot(self):
        """Start the better login bot"""
        try:
            print("🚀 Starting Better Login Bot...")
            
            # Get credentials
            if not self.get_credentials():
                return False
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            # Smart login
            if not self.smart_login():
                print("❌ Login failed - please check credentials")
                return False
            
            # Navigate to game
            if not self.navigate_to_game():
                print("❌ Navigation failed")
                return False
            
            # Start bot
            self.running = True
            self.logged_in = True
            self.stats['start_time'] = time.time()
            
            # Start threads
            monitor_thread = threading.Thread(target=self.monitor_results, daemon=True)
            monitor_thread.start()
            
            betting_thread = threading.Thread(target=self.smart_betting_loop, daemon=True)
            betting_thread.start()
            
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
            
            print("\n🏹️ BETTER LOGIN BOT STOPPED")
            print("="*60)
            print(f"⏱️ Total Runtime: {int(runtime/60)}m {int(runtime%60)}s")
            print(f"🔐 Login Attempts: {self.stats['login_attempts']}")
            print(f"💰 Total Bets: {self.stats['total_bets']}")
            print(f"✅ Wins: {self.stats['wins']}")
            print(f"❌ Losses: {self.stats['losses']}")
            
            if self.stats['total_bets'] > 0:
                win_rate = (self.stats['wins'] / self.stats['total_bets']) * 100
                print(f"📈 Win Rate: {win_rate:.1f}%")
            
            print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
            print(f"📈 Highest Profit: {self.stats.get('highest_profit', 0):+.2f} KSh")
            print(f"📉 Lowest Profit: {self.stats.get('lowest_profit', 0):+.2f} KSh")
            print(f"🎯 Final Stake: {self.stats['current_stake']} KSh")
            print(f"📊 Results: {self.results_history}")
            print("="*60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🔐 BETTER LOGIN BOT")
    print("🎯 Handles account login more effectively")
    print("💡 Multiple login strategies")
    print("📈 Advanced profit tracking")
    print("🧠 Smart betting with risk management")
    print("="*60)
    
    bot = BetterLoginBot()
    bot.start_bot()

if __name__ == "__main__":
    main()
