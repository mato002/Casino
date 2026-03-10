#!/usr/bin/env python3
"""
Auto Login Navigate Bot - Handles login and navigation automatically
"""

import time
import threading
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class AutoLoginNavigateBot:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Configuration
        self.username = None
        self.password = None
        self.target_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Bot settings
        self.stake_amount = 50
        self.bet_interval = 15
        
        # Status tracking
        self.status = {
            'login_attempts': 0,
            'navigation_success': False,
            'game_detected': False,
            'betting_ready': False,
            'current_phase': 'initializing',
            'errors': []
        }
        
        # Statistics
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0.0,
            'start_time': None
        }
        
        print("🤖 AUTO LOGIN NAVIGATE BOT")
        print("🔐 Handles login and navigation automatically")
        print("🎯 Navigates to your exact URL")
    
    def setup_chrome(self):
        """Setup Chrome with anti-detection"""
        try:
            print("🔧 Setting up Chrome browser...")
            
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-web-security')
            options.add_argument('--allow-running-insecure-content')
            options.add_argument('--disable-plugins-discovery')
            options.add_argument('--disable-extensions')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Anti-detection scripts
            stealth_scripts = [
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})",
                "Object.defineProperty(navigator, 'plugins', {get: () => []})",
                "Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})",
                "window.navigator.chrome = {runtime: {}}",
                "Object.defineProperty(navigator, 'permissions', {get: () => []})"
            ]
            
            for script in stealth_scripts:
                try:
                    self.driver.execute_script(script)
                except:
                    pass
            
            print("✅ Chrome setup complete with anti-detection")
            return True
            
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def get_credentials(self):
        """Get login credentials"""
        print("🔐 GETTING LOGIN CREDENTIALS")
        print("=" * 50)
        
        # Try to load saved credentials
        try:
            import json
            with open("betika_credentials.json", "r") as f:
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
        print("\n📝 ENTER CREDENTIALS:")
        self.username = input("👤 Betika Username: ").strip()
        self.password = input("🔑 Betika Password: ").strip()
        
        # Offer to save credentials
        save_credentials = input("\n💾 Save credentials for future use? (y/n): ").strip().lower()
        if save_credentials == 'y':
            try:
                import json
                with open("betika_credentials.json", "w") as f:
                    json.dump({"username": self.username, "password": self.password}, f, indent=2)
                print("✅ Credentials saved successfully")
            except Exception as e:
                print(f"❌ Error saving credentials: {e}")
        
        return True
    
    def auto_login(self):
        """Automatic login process"""
        try:
            print("🔐 STARTING AUTO LOGIN PROCESS")
            self.status['current_phase'] = 'logging_in'
            self.status['login_attempts'] += 1
            
            # Step 1: Navigate to login page
            print("📍 Step 1: Navigating to login page...")
            login_urls = [
                "https://www.betika.com/en-ke/login",
                "https://www.betika.com/login"
            ]
            
            for url in login_urls:
                try:
                    print(f"🌐 Trying login URL: {url}")
                    self.driver.get(url)
                    time.sleep(3)
                    
                    # Check if we're on login page
                    if self.is_on_login_page():
                        print("✅ Successfully reached login page")
                        break
                except:
                    continue
            else:
                print("❌ Could not reach login page")
                return False
            
            # Step 2: Fill login form
            print("📍 Step 2: Filling login form...")
            if not self.fill_login_form():
                print("❌ Could not fill login form")
                return False
            
            # Step 3: Submit login
            print("📍 Step 3: Submitting login...")
            if not self.submit_login():
                print("❌ Could not submit login")
                return False
            
            # Step 4: Wait for login to complete
            print("📍 Step 4: Waiting for login completion...")
            if not self.wait_for_login_completion():
                print("❌ Login completion failed")
                return False
            
            print("✅ AUTO LOGIN COMPLETED SUCCESSFULLY")
            self.logged_in = True
            return True
            
        except Exception as e:
            print(f"❌ Auto login error: {e}")
            self.status['errors'].append(f"Login error: {e}")
            return False
    
    def is_on_login_page(self):
        """Check if we're on login page"""
        try:
            # Look for login indicators
            login_indicators = [
                "//input[@type='password']",
                "//input[@name='password']",
                "//input[contains(@placeholder, 'password')]",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'Sign In')]",
                "//form[contains(@class, 'login')]"
            ]
            
            for indicator in login_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Login page check error: {e}")
            return False
    
    def fill_login_form(self):
        """Fill the login form"""
        try:
            # Username field selectors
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
                            print(f"   ✅ Found username field: {selector}")
                            element.clear()
                            element.send_keys(self.username)
                            print(f"   ✅ Username filled: {self.username}")
                            username_filled = True
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Password field selectors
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
                            print(f"   ✅ Found password field: {selector}")
                            element.clear()
                            element.send_keys(self.password)
                            print(f"   ✅ Password filled")
                            password_filled = True
                            time.sleep(1)
                            break
                except:
                    continue
            
            return username_filled and password_filled
            
        except Exception as e:
            print(f"❌ Fill form error: {e}")
            return False
    
    def submit_login(self):
        """Submit the login form"""
        try:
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
            
            for selector in submit_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"   ✅ Found submit button: {selector}")
                            element.click()
                            print("   ✅ Login form submitted")
                            time.sleep(2)
                            return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Submit login error: {e}")
            return False
    
    def wait_for_login_completion(self):
        """Wait for login to complete"""
        try:
            print("⏳ Waiting for login to complete (max 30 seconds)...")
            
            for i in range(30):  # Wait max 30 seconds
                time.sleep(1)
                
                # Check if login successful
                if self.is_logged_in():
                    print(f"✅ Login completed in {i+1} seconds")
                    return True
                
                # Check for error messages
                if self.has_login_error():
                    print("❌ Login error detected")
                    return False
            
            print("⏱️ Login completion timeout")
            return False
            
        except Exception as e:
            print(f"❌ Login wait error: {e}")
            return False
    
    def is_logged_in(self):
        """Check if successfully logged in"""
        try:
            # Look for login success indicators
            success_indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]",
                "//div[contains(@class, 'user-profile')]",
                "//span[contains(@class, 'username')]",
                "//button[contains(text(), 'Logout')]",
                "//a[contains(text(), 'Logout')]"
            ]
            
            for indicator in success_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            # URL check
            current_url = self.driver.current_url.lower()
            if 'login' not in current_url:
                return True
            
            return False
            
        except Exception as e:
            print(f"❌ Login check error: {e}")
            return False
    
    def has_login_error(self):
        """Check for login error messages"""
        try:
            error_selectors = [
                "//div[contains(@class, 'error')]",
                "//div[contains(@class, 'alert')]",
                "//div[contains(text(), 'error')]",
                "//div[contains(text(), 'invalid')]",
                "//div[contains(text(), 'failed')]"
            ]
            
            for selector in error_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            error_text = element.text.strip()
                            print(f"❌ Login error: {error_text}")
                            return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Error check error: {e}")
            return False
    
    def auto_navigate_to_game(self):
        """Navigate to target game"""
        try:
            print("🎯 STARTING AUTO NAVIGATION TO GAME")
            self.status['current_phase'] = 'navigating'
            
            # Step 1: Navigate to target URL
            print("📍 Step 1: Navigating to target URL...")
            print(f"🌐 Target URL: {self.target_url}")
            
            self.driver.get(self.target_url)
            time.sleep(10)
            
            # Step 2: Verify navigation
            print("📍 Step 2: Verifying navigation...")
            current_url = self.driver.current_url
            
            if self.target_url in current_url:
                print("✅ Successfully navigated to target URL")
                self.status['navigation_success'] = True
            else:
                print("⚠️ May have been redirected")
                print(f"🌐 Current URL: {current_url}")
            
            # Step 3: Check if game is detected
            print("📍 Step 3: Checking game detection...")
            if self.detect_game():
                print("✅ Game detected successfully")
                self.status['game_detected'] = True
            else:
                print("⚠️ Game not clearly detected")
            
            # Step 4: Check betting interface
            print("📍 Step 4: Checking betting interface...")
            if self.check_betting_interface():
                print("✅ Betting interface ready")
                self.status['betting_ready'] = True
            else:
                print("⚠️ Betting interface not ready")
            
            return self.status['navigation_success'] and self.status['game_detected']
            
        except Exception as e:
            print(f"❌ Auto navigation error: {e}")
            self.status['errors'].append(f"Navigation error: {e}")
            return False
    
    def detect_game(self):
        """Detect if game is loaded"""
        try:
            page_text = self.driver.page_source.lower()
            
            # Game indicators
            game_indicators = [
                'mega roulette',
                'roulette3000',
                'roulette',
                'bet',
                'place bet',
                'stake',
                'red',
                'black',
                'green'
            ]
            
            indicators_found = []
            for indicator in game_indicators:
                if indicator in page_text:
                    indicators_found.append(indicator)
            
            print(f"📊 Game indicators found: {indicators_found}")
            
            return len(indicators_found) >= 3  # At least 3 indicators
            
        except Exception as e:
            print(f"❌ Game detection error: {e}")
            return False
    
    def check_betting_interface(self):
        """Check if betting interface is ready"""
        try:
            # Check for RED button
            red_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'Red')]",
                "//button[contains(@class, 'red')]"
            ]
            
            red_found = False
            for selector in red_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        red_found = True
                        break
                except:
                    continue
            
            # Check for BLACK button
            black_selectors = [
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'Black')]",
                "//button[contains(@class, 'black')]"
            ]
            
            black_found = False
            for selector in black_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        black_found = True
                        break
                except:
                    continue
            
            # Check for stake input
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]"
            ]
            
            stake_found = False
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        stake_found = True
                        break
                except:
                    continue
            
            # Check for place bet button
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]"
            ]
            
            place_found = False
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        place_found = True
                        break
                except:
                    continue
            
            print(f"📊 Betting interface check:")
            print(f"   RED button: {'✅' if red_found else '❌'}")
            print(f"   BLACK button: {'✅' if black_found else '❌'}")
            print(f"   Stake input: {'✅' if stake_found else '❌'}")
            print(f"   Place bet button: {'✅' if place_found else '❌'}")
            
            return red_found and black_found and stake_found and place_found
            
        except Exception as e:
            print(f"❌ Betting interface check error: {e}")
            return False
    
    def start_automated_betting(self):
        """Start automated betting"""
        try:
            print("🎰 STARTING AUTOMATED BETTING")
            self.status['current_phase'] = 'betting'
            
            # Start betting loop
            bet_count = 0
            
            while self.running and bet_count < 5:  # Test 5 bets
                try:
                    # Determine bet target
                    target = 'red' if bet_count % 2 == 0 else 'black'
                    
                    print(f"🎯 BET #{bet_count + 1}: {target} | Stake: {self.stake_amount} KSh")
                    
                    # Place bet
                    success = self.place_bet(target, self.stake_amount)
                    
                    if success:
                        self.stats['total_bets'] += 1
                        print(f"✅ BET PLACED: {self.stake_amount} KSh on {target}")
                        bet_count += 1
                    else:
                        print(f"❌ BET FAILED: {target}")
                    
                    time.sleep(self.bet_interval)
                    
                except Exception as e:
                    print(f"❌ Betting error: {e}")
                    time.sleep(5)
            
            print(f"🎰 AUTOMATED BETTING COMPLETE: {bet_count} bets placed")
            
        except Exception as e:
            print(f"❌ Automated betting error: {e}")
    
    def place_bet(self, target, stake):
        """Place a bet"""
        try:
            # Click target button
            if target.lower() == 'red':
                button_selectors = [
                    "//button[contains(text(), 'RED')]",
                    "//button[contains(text(), 'Red')]",
                    "//button[contains(@class, 'red')]"
                ]
            elif target.lower() == 'black':
                button_selectors = [
                    "//button[contains(text(), 'BLACK')]",
                    "//button[contains(text(), 'Black')]",
                    "//button[contains(@class, 'black')]"
                ]
            else:
                return False
            
            button_clicked = False
            for selector in button_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"   ✅ Clicking {target} button")
                            element.click()
                            button_clicked = True
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not button_clicked:
                print(f"   ❌ Could not click {target} button")
                return False
            
            # Set stake
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]"
            ]
            
            stake_set = False
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(str(stake))
                            print(f"   ✅ Stake set to {stake}")
                            stake_set = True
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Place bet
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]"
            ]
            
            bet_placed = False
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"   ✅ Clicking place bet button")
                            element.click()
                            bet_placed = True
                            time.sleep(2)
                            break
                except:
                    continue
            
            return bet_placed
            
        except Exception as e:
            print(f"   ❌ Bet placement error: {e}")
            return False
    
    def print_status(self):
        """Print current status"""
        print("\n📊 CURRENT STATUS:")
        print("=" * 50)
        print(f"🤖 Running: {'Yes' if self.running else 'No'}")
        print(f"🔐 Logged In: {'Yes' if self.logged_in else 'No'}")
        print(f"📍 Current Phase: {self.status['current_phase']}")
        print(f"🌐 Current URL: {self.driver.current_url if self.driver else 'N/A'}")
        
        print(f"\n📈 LOGIN STATUS:")
        print(f"   Login Attempts: {self.status['login_attempts']}")
        print(f"   Navigation Success: {'Yes' if self.status['navigation_success'] else 'No'}")
        print(f"   Game Detected: {'Yes' if self.status['game_detected'] else 'No'}")
        print(f"   Betting Ready: {'Yes' if self.status['betting_ready'] else 'No'}")
        
        print(f"\n🎯 STATISTICS:")
        print(f"   Total Bets: {self.stats['total_bets']}")
        print(f"   Wins: {self.stats['wins']}")
        print(f"   Losses: {self.stats['losses']}")
        print(f"   Total Profit: {self.stats['total_profit']:+.2f} KSh")
        
        if self.stats['start_time']:
            runtime = time.time() - self.stats['start_time']
            print(f"   Runtime: {int(runtime/60)}m {int(runtime%60)}s")
        
        if self.status['errors']:
            print(f"\n❌ ERRORS:")
            for i, error in enumerate(self.status['errors']):
                print(f"   {i+1}. {error}")
        
        print("=" * 50)
    
    def command_interface(self):
        """Command interface"""
        while self.running:
            try:
                command = input("🎮 Command (status, bet red/black, stop): ").strip().lower()
                
                if command == 'status':
                    self.print_status()
                
                elif command.startswith('bet '):
                    target = command.split()[1]
                    if target in ['red', 'black']:
                        success = self.place_bet(target, self.stake_amount)
                        if success:
                            self.stats['total_bets'] += 1
                            print(f"✅ MANUAL BET: {self.stake_amount} KSh on {target}")
                        else:
                            print(f"❌ MANUAL BET FAILED: {target}")
                    else:
                        print("❌ Use 'bet red' or 'bet black'")
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: status, bet red/black, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_bot(self):
        """Start the auto login navigate bot"""
        try:
            print("🚀 STARTING AUTO LOGIN NAVIGATE BOT")
            print("=" * 60)
            
            # Get credentials
            if not self.get_credentials():
                return False
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            self.running = True
            self.stats['start_time'] = time.time()
            
            # Auto login
            if not self.auto_login():
                print("❌ Auto login failed")
                return False
            
            # Auto navigate to game
            if not self.auto_navigate_to_game():
                print("❌ Auto navigation failed")
                return False
            
            # Start automated betting
            self.start_automated_betting()
            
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
            
            print("\n🏹️ AUTO LOGIN NAVIGATE BOT STOPPED")
            print("=" * 60)
            print(f"⏱️ Total Runtime: {int(runtime/60)}m {int(runtime%60)}s")
            print(f"🔐 Login Attempts: {self.status['login_attempts']}")
            print(f"📍 Navigation Success: {'Yes' if self.status['navigation_success'] else 'No'}")
            print(f"🎮 Game Detected: {'Yes' if self.status['game_detected'] else 'No'}")
            print(f"💰 Betting Ready: {'Yes' if self.status['betting_ready'] else 'No'}")
            print(f"🎯 Total Bets: {self.stats['total_bets']}")
            print(f"✅ Wins: {self.stats['wins']}")
            print(f"❌ Losses: {self.stats['losses']}")
            print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
            print("=" * 60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🤖 AUTO LOGIN NAVIGATE BOT")
    print("🔐 Handles login and navigation automatically")
    print("🎯 Navigates to your exact URL")
    print("💰 Places bets automatically")
    print("📈 Clear status reporting")
    print("=" * 60)
    
    bot = AutoLoginNavigateBot()
    bot.start_bot()

if __name__ == "__main__":
    main()
