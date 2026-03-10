#!/usr/bin/env python3
"""
Auto Login Mega Roulette 3000 Bot
Uses saved credentials to login automatically
"""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class AutoLoginMega3000:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Game configuration
        self.game_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        self.stake = 50
        
        # Credentials
        self.credentials = None
        
        print("🤖 AUTO LOGIN MEGA ROULETTE 3000 BOT")
        print("🔐 Uses saved credentials for automatic login")
    
    def setup_chrome(self):
        """Setup Chrome with anti-detection"""
        try:
            options = Options()
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-web-security')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Anti-detection
            stealth_scripts = [
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})",
                "Object.defineProperty(navigator, 'plugins', {get: () => []})",
                "Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})",
                "window.chrome = {runtime: {}}"
            ]
            
            for script in stealth_scripts:
                try:
                    self.driver.execute_script(script)
                except:
                    pass
            
            print("✅ Chrome setup complete")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def load_saved_credentials(self):
        """Load saved credentials"""
        try:
            print("🔐 LOADING SAVED CREDENTIALS")
            
            with open("betika_credentials.json", "r") as f:
                self.credentials = json.load(f)
            
            print(f"✅ Loaded credentials for: {self.credentials.get('username', 'Unknown')}")
            return True
            
        except FileNotFoundError:
            print("❌ No saved credentials found")
            print("💡 Please run the bot once with manual login to save credentials")
            return False
        except Exception as e:
            print(f"❌ Error loading credentials: {e}")
            return False
    
    def automatic_login(self):
        """Automatic login using saved credentials"""
        try:
            print("🔐 STARTING AUTOMATIC LOGIN")
            
            if not self.credentials:
                print("❌ No credentials available")
                return False
            
            # Strategy 1: Direct login page
            print("📍 Strategy 1: Direct login page")
            login_urls = [
                "https://www.betika.com/en-ke/login",
                "https://www.betika.com/login"
            ]
            
            for url in login_urls:
                try:
                    print(f"🌐 Trying: {url}")
                    self.driver.get(url)
                    time.sleep(3)
                    
                    if self.attempt_login():
                        print("✅ Login successful via direct login")
                        return True
                except:
                    continue
            
            # Strategy 2: Homepage then login
            print("📍 Strategy 2: Homepage then login")
            self.driver.get("https://www.betika.com")
            time.sleep(5)
            
            # Look for login button
            login_selectors = [
                "//a[contains(text(), 'Login')]",
                "//button[contains(text(), 'Login')]",
                "//a[contains(@href, 'login')]"
            ]
            
            login_clicked = False
            for selector in login_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            login_clicked = True
                            print("✅ Login button clicked")
                            time.sleep(3)
                            break
                except:
                    continue
            
            if login_clicked and self.attempt_login():
                print("✅ Login successful via homepage")
                return True
            
            # Strategy 3: Direct game URL (might trigger login)
            print("📍 Strategy 3: Direct game URL")
            self.driver.get(self.game_url)
            time.sleep(5)
            
            # Check if already logged in
            if self.check_login_status():
                print("✅ Already logged in!")
                return True
            
            # Look for login prompt
            login_prompt_selectors = [
                "//button[contains(text(), 'Click to login')]",
                "//a[contains(text(), 'Click to login')]",
                "//button[contains(text(), 'Login')]"
            ]
            
            for selector in login_prompt_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            time.sleep(3)
                            
                            if self.attempt_login():
                                print("✅ Login successful via game page")
                                return True
                except:
                    continue
            
            print("❌ All login strategies failed")
            return False
            
        except Exception as e:
            print(f"❌ Automatic login error: {e}")
            return False
    
    def attempt_login(self):
        """Attempt to fill and submit login form"""
        try:
            print("🔑 Attempting login form submission...")
            
            # Find username input
            username_selectors = [
                "//input[@name='username']",
                "//input[@name='email']",
                "//input[@type='text']",
                "//input[contains(@placeholder, 'username')]",
                "//input[contains(@placeholder, 'email')]"
            ]
            
            username_filled = False
            for selector in username_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(self.credentials['username'])
                            username_filled = True
                            print(f"   ✅ Username filled: {self.credentials['username']}")
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Find password input
            password_selectors = [
                "//input[@name='password']",
                "//input[@type='password']",
                "//input[contains(@placeholder, 'password')]"
            ]
            
            password_filled = False
            for selector in password_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(self.credentials['password'])
                            password_filled = True
                            print("   ✅ Password filled")
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not username_filled or not password_filled:
                print("   ❌ Could not fill login form")
                return False
            
            # Find and click submit button
            submit_selectors = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'Sign In')]",
                "//input[@type='submit']",
                "//button[contains(@class, 'submit')]"
            ]
            
            submit_clicked = False
            for selector in submit_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            submit_clicked = True
                            print("   ✅ Submit button clicked")
                            time.sleep(2)
                            break
                except:
                    continue
            
            if not submit_clicked:
                print("   ❌ Could not submit login")
                return False
            
            # Wait for login completion
            print("⏳ Waiting for login completion...")
            time.sleep(5)
            
            # Verify login success
            if self.check_login_status():
                print("✅ Login verification successful!")
                self.logged_in = True
                return True
            else:
                print("❌ Login verification failed")
                return False
                
        except Exception as e:
            print(f"   ❌ Login attempt error: {e}")
            return False
    
    def check_login_status(self):
        """Check if logged in"""
        try:
            # Look for login success indicators
            success_indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]",
                "//button[contains(text(), 'Logout')]",
                "//a[contains(text(), 'Logout')]"
            ]
            
            for indicator in success_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            # Check URL
            current_url = self.driver.current_url.lower()
            if 'login' not in current_url:
                return True
            
            return False
            
        except Exception as e:
            return False
    
    def navigate_to_game(self):
        """Navigate to Mega Roulette 3000"""
        try:
            print("🎯 NAVIGATING TO MEGA ROULETTE 3000")
            
            self.driver.get(self.game_url)
            time.sleep(15)  # Wait for game to load
            
            print("📄 Current URL:", self.driver.current_url)
            print("📄 Page title:", self.driver.title)
            
            # Verify game loaded
            if self.verify_game_loaded():
                print("✅ Mega Roulette 3000 loaded successfully!")
                return True
            else:
                print("⚠️ Game may not be fully loaded")
                return False
                
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def verify_game_loaded(self):
        """Verify game is loaded"""
        try:
            page_text = self.driver.page_source.lower()
            
            indicators = [
                'mega roulette',
                'roulette3000',
                'pragmatic',
                'multiplier',
                'bet',
                'place bet'
            ]
            
            found = [ind for ind in indicators if ind in page_text]
            print(f"📊 Game indicators found: {found}")
            
            return len(found) >= 3
            
        except Exception as e:
            return False
    
    def test_betting_interface(self):
        """Test betting interface"""
        try:
            print("🔍 TESTING BETTING INTERFACE")
            
            # Test RED button
            red_found = self.test_button_exists("RED", [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'Red')]",
                "//button[contains(@class, 'red')]"
            ])
            
            # Test BLACK button
            black_found = self.test_button_exists("BLACK", [
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'Black')]",
                "//button[contains(@class, 'black')]"
            ])
            
            # Test stake input
            stake_found = self.test_input_exists("stake", [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]"
            ])
            
            # Test place bet button
            place_found = self.test_button_exists("Place Bet", [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]"
            ])
            
            # Test number buttons
            number_count = self.count_number_buttons()
            
            print(f"📊 BETTING INTERFACE RESULTS:")
            print(f"   RED button: {'✅' if red_found else '❌'}")
            print(f"   BLACK button: {'✅' if black_found else '❌'}")
            print(f"   Stake input: {'✅' if stake_found else '❌'}")
            print(f"   Place bet button: {'✅' if place_found else '❌'}")
            print(f"   Number buttons: {number_count}/37")
            
            # Test multiplier display
            multiplier_found = self.test_multiplier_display()
            print(f"   Multiplier display: {'✅' if multiplier_found else '❌'}")
            
            return red_found and black_found and stake_found and place_found
            
        except Exception as e:
            print(f"❌ Interface test error: {e}")
            return False
    
    def test_button_exists(self, name, selectors):
        """Test if button exists"""
        for selector in selectors:
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements and any(elem.is_displayed() for elem in elements):
                    print(f"   ✅ {name} button found")
                    return True
            except:
                continue
        print(f"   ❌ {name} button not found")
        return False
    
    def test_input_exists(self, name, selectors):
        """Test if input exists"""
        for selector in selectors:
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements and any(elem.is_displayed() for elem in elements):
                    print(f"   ✅ {name} input found")
                    return True
            except:
                continue
        print(f"   ❌ {name} input not found")
        return False
    
    def count_number_buttons(self):
        """Count number buttons"""
        count = 0
        for i in range(1, 37):
            selectors = [
                f"//button[contains(text(), '{i}')]",
                f"//button[contains(@class, 'number-{i}')]"
            ]
            
            for selector in selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        count += 1
                        break
                except:
                    continue
        
        return count
    
    def test_multiplier_display(self):
        """Test multiplier display"""
        selectors = [
            "//div[contains(@class, 'multiplier')]",
            "//div[contains(text(), 'x')]",
            "//span[contains(text(), 'x')]"
        ]
        
        for selector in selectors:
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        text = element.text.strip()
                        if 'x' in text and any(char.isdigit() for char in text):
                            print(f"   ✅ Multiplier display found: {text}")
                            return True
            except:
                continue
        
        print("   ❌ Multiplier display not found")
        return False
    
    def test_actual_betting(self):
        """Test actual betting"""
        try:
            print("💰 TESTING ACTUAL BETTING")
            
            # Test RED bet
            print("🎯 Testing RED bet...")
            red_success = self.place_color_bet('red', self.stake)
            
            if red_success:
                print("✅ RED bet test successful!")
                return True
            else:
                print("❌ RED bet test failed")
                return False
                
        except Exception as e:
            print(f"❌ Betting test error: {e}")
            return False
    
    def place_color_bet(self, color, stake):
        """Place color bet"""
        try:
            # Find color button
            if color.lower() == 'red':
                button_selectors = [
                    "//button[contains(text(), 'RED')]",
                    "//button[contains(text(), 'Red')]",
                    "//button[contains(@class, 'red')]"
                ]
            else:
                button_selectors = [
                    "//button[contains(text(), 'BLACK')]",
                    "//button[contains(text(), 'Black')]",
                    "//button[contains(@class, 'black')]"
                ]
            
            # Click button
            for selector in button_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print(f"   ✅ {color.upper()} button clicked")
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Set stake
            stake_success = self.set_stake_amount(stake)
            if not stake_success:
                print("   ❌ Could not set stake")
                return False
            
            # Place bet
            place_success = self.place_bets()
            return place_success
            
        except Exception as e:
            print(f"   ❌ Color bet error: {e}")
            return False
    
    def set_stake_amount(self, stake):
        """Set stake amount"""
        try:
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]"
            ]
            
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(str(stake))
                            print(f"   ✅ Stake set to {stake}")
                            time.sleep(1)
                            return True
                except:
                    continue
            
            print("   ❌ Could not find stake input")
            return False
            
        except Exception as e:
            return False
    
    def place_bets(self):
        """Place/confirm bets"""
        try:
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]"
            ]
            
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print("   ✅ Place bet button clicked")
                            time.sleep(2)
                            return True
                except:
                    continue
            
            print("   ❌ Could not find place bet button")
            return False
            
        except Exception as e:
            return False
    
    def command_interface(self):
        """Command interface"""
        while self.running:
            try:
                command = input("🎮 Command (test interface, test bet, status, stop): ").strip().lower()
                
                if command == 'test interface':
                    self.test_betting_interface()
                
                elif command == 'test bet':
                    self.test_actual_betting()
                
                elif command == 'status':
                    print(f"📊 STATUS:")
                    print(f"   Running: {'Yes' if self.running else 'No'}")
                    print(f"   Logged In: {'Yes' if self.logged_in else 'No'}")
                    print(f"   Current URL: {self.driver.current_url}")
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: test interface, test bet, status, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_auto_login_bot(self):
        """Start the auto login bot"""
        try:
            print("🚀 STARTING AUTO LOGIN MEGA ROULETTE 3000 BOT")
            print("=" * 60)
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            # Load saved credentials
            if not self.load_saved_credentials():
                return False
            
            # Automatic login
            if not self.automatic_login():
                print("❌ Automatic login failed")
                return False
            
            # Navigate to game
            if not self.navigate_to_game():
                print("❌ Navigation failed")
                return False
            
            # Test betting interface
            if not self.test_betting_interface():
                print("❌ Betting interface test failed")
                return False
            
            self.running = True
            
            # Command interface
            self.command_interface()
            
        except Exception as e:
            print(f"❌ Auto login bot start error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n🏹️ AUTO LOGIN MEGA ROULETTE 3000 BOT STOPPED")
            print("=" * 60)
            print(f"🔐 Login Status: {'Success' if self.logged_in else 'Failed'}")
            print("🎯 Thank you for using the auto login bot!")
            print("=" * 60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🤖 AUTO LOGIN MEGA ROULETTE 3000 BOT")
    print("🔐 Uses saved credentials for automatic login")
    print("🎯 Navigates directly to Mega Roulette 3000")
    print("💰 Tests betting interface and functionality")
    print("📊 Simple and effective approach")
    print("=" * 60)
    
    bot = AutoLoginMega3000()
    bot.start_auto_login_bot()

if __name__ == "__main__":
    main()
