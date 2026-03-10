#!/usr/bin/env python3
"""
Working Mega Roulette 3000 Bot
Based on the actual Betika login page structure
"""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class WorkingMega3000:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # URLs
        self.login_url = "https://www.betika.com/en-ke/login"
        self.game_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Settings
        self.stake = 50
        
        print("🎰 WORKING MEGA ROULETTE 3000 BOT")
        print("🎯 Based on actual Betika login page")
    
    def setup_chrome(self):
        """Setup Chrome"""
        try:
            options = Options()
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-web-security')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Anti-detection
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            print("✅ Chrome setup complete")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def login_to_betika(self):
        """Login to Betika using the actual login page"""
        try:
            print("🔐 LOGGING INTO BETIKA")
            
            # Load credentials
            try:
                with open("betika_credentials.json", "r") as f:
                    credentials = json.load(f)
                print(f"✅ Loaded credentials for: {credentials.get('username', 'Unknown')}")
            except:
                print("❌ No credentials found")
                return False
            
            # Go to login page
            print("🌐 Loading login page...")
            self.driver.get(self.login_url)
            time.sleep(3)
            
            # Check if we're on the right page
            current_url = self.driver.current_url
            print(f"📄 Current URL: {current_url}")
            
            # Fill username field (phone number)
            print("📝 Filling username...")
            username_selectors = [
                "//input[@name='username']",
                "//input[@id='username']",
                "//input[@type='text']",
                "//input[contains(@placeholder, 'phone')]",
                "//input[contains(@placeholder, 'username')]"
            ]
            
            username_filled = False
            for selector in username_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.clear()
                            element.send_keys(credentials['username'])
                            username_filled = True
                            print(f"✅ Username filled: {credentials['username']}")
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not username_filled:
                print("❌ Could not find username field")
                self.save_debug_page("login_username_error")
                return False
            
            # Fill password field
            print("🔑 Filling password...")
            password_selectors = [
                "//input[@name='password']",
                "//input[@id='password']",
                "//input[@type='password']",
                "//input[contains(@placeholder, 'password')]"
            ]
            
            password_filled = False
            for selector in password_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.clear()
                            element.send_keys(credentials['password'])
                            password_filled = True
                            print("✅ Password filled")
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not password_filled:
                print("❌ Could not find password field")
                self.save_debug_page("login_password_error")
                return False
            
            # Click login button
            print("🔘 Clicking login button...")
            login_selectors = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'LOG IN')]",
                "//button[contains(@class, 'login')]",
                "//button[contains(@class, 'submit')]"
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
            
            if not login_clicked:
                print("❌ Could not find login button")
                self.save_debug_page("login_button_error")
                return False
            
            # Wait for login to complete
            print("⏳ Waiting for login completion...")
            time.sleep(5)
            
            # Check if login successful
            if self.check_login_success():
                print("✅ Login successful!")
                self.logged_in = True
                return True
            else:
                print("❌ Login failed")
                self.save_debug_page("login_failed")
                return False
                
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False
    
    def check_login_success(self):
        """Check if login was successful"""
        try:
            # Look for success indicators
            success_indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]",
                "//button[contains(text(), 'Logout')]",
                "//div[contains(text(), 'My Account')]"
            ]
            
            for indicator in success_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            # Check URL - should not contain 'login'
            current_url = self.driver.current_url.lower()
            if 'login' not in current_url:
                return True
            
            return False
            
        except:
            return False
    
    def save_debug_page(self, filename):
        """Save page for debugging"""
        try:
            with open(f"{filename}.html", "w", encoding="utf-8") as f:
                f.write(self.driver.page_source)
            self.driver.save_screenshot(f"{filename}.png")
            print(f"💾 Debug saved: {filename}")
        except:
            pass
    
    def navigate_to_mega_roulette(self):
        """Navigate to Mega Roulette 3000"""
        try:
            print("🎯 NAVIGATING TO MEGA ROULETTE 3000")
            
            self.driver.get(self.game_url)
            time.sleep(15)  # Extended wait for game to load
            
            print("📄 Current URL:", self.driver.current_url)
            print("📄 Page title:", self.driver.title)
            
            # Check if game loaded
            if self.verify_game_loaded():
                print("✅ Game loaded successfully!")
                return True
            else:
                print("⚠️ Game may still be loading")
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
            print(f"📊 Game indicators: {found}")
            
            return len(found) >= 3
            
        except:
            return False
    
    def analyze_betting_interface(self):
        """Analyze the betting interface"""
        try:
            print("🔍 ANALYZING BETTING INTERFACE")
            
            # Check for iframes
            iframes = self.driver.find_elements(By.XPATH, "//iframe")
            if iframes:
                print(f"📺 Found {len(iframes)} iframe(s)")
                
                for i, iframe in enumerate(iframes):
                    try:
                        src = iframe.get_attribute('src')
                        print(f"   Iframe {i+1}: {src}")
                        
                        # Switch to iframe and check content
                        self.driver.switch_to.frame(iframe)
                        
                        # Look for betting elements in iframe
                        elements_found = self.check_betting_elements()
                        
                        if elements_found['total'] >= 2:
                            print(f"✅ Found {elements_found['total']} betting elements in iframe {i+1}")
                            self.driver.switch_to.default_content()
                            return True
                        
                        self.driver.switch_to.default_content()
                        
                    except Exception as e:
                        print(f"   Error with iframe {i+1}: {e}")
                        try:
                            self.driver.switch_to.default_content()
                        except:
                            pass
            
            # Check main content
            print("📍 Checking main content...")
            elements_found = self.check_betting_elements()
            
            print(f"📊 BETTING ELEMENTS FOUND:")
            print(f"   RED button: {'✅' if elements_found['red'] else '❌'}")
            print(f"   BLACK button: {'✅' if elements_found['black'] else '❌'}")
            print(f"   Stake input: {'✅' if elements_found['stake'] else '❌'}")
            print(f"   Place bet button: {'✅' if elements_found['place'] else '❌'}")
            print(f"   Number buttons: {elements_found['numbers']}")
            
            return elements_found['total'] >= 2
            
        except Exception as e:
            print(f"❌ Interface analysis error: {e}")
            return False
    
    def check_betting_elements(self):
        """Check for betting elements in current context"""
        try:
            elements = {
                'red': False,
                'black': False,
                'stake': False,
                'place': False,
                'numbers': 0,
                'total': 0
            }
            
            # RED button
            red_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'Red')]",
                "//button[contains(@class, 'red')]",
                "//div[contains(@class, 'red')]//button"
            ]
            
            for selector in red_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements['red'] = True
                        elements['total'] += 1
                        break
                except:
                    continue
            
            # BLACK button
            black_selectors = [
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'Black')]",
                "//button[contains(@class, 'black')]",
                "//div[contains(@class, 'black')]//button"
            ]
            
            for selector in black_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements['black'] = True
                        elements['total'] += 1
                        break
                except:
                    continue
            
            # Stake input
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@placeholder, 'amount')]"
            ]
            
            for selector in stake_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements['stake'] = True
                        elements['total'] += 1
                        break
                except:
                    continue
            
            # Place bet button
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]"
            ]
            
            for selector in place_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements['place'] = True
                        elements['total'] += 1
                        break
                except:
                    continue
            
            # Number buttons
            for i in range(1, 37):
                try:
                    elems = self.driver.find_elements(By.XPATH, f"//button[contains(text(), '{i}')]")
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements['numbers'] += 1
                except:
                    continue
            
            return elements
            
        except Exception as e:
            print(f"❌ Check betting elements error: {e}")
            return {'red': False, 'black': False, 'stake': False, 'place': False, 'numbers': 0, 'total': 0}
    
    def test_betting(self):
        """Test betting functionality"""
        try:
            print("💰 TESTING BETTING FUNCTIONALITY")
            
            # Try to place a RED bet
            success = self.place_red_bet()
            
            if success:
                print("✅ Betting test successful!")
                return True
            else:
                print("❌ Betting test failed")
                return False
                
        except Exception as e:
            print(f"❌ Betting test error: {e}")
            return False
    
    def place_red_bet(self):
        """Place a RED bet"""
        try:
            print("🎯 Placing RED bet...")
            
            # Find and click RED button
            red_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'Red')]",
                "//button[contains(@class, 'red')]",
                "//div[contains(@class, 'red')]//button"
            ]
            
            red_clicked = False
            for selector in red_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            red_clicked = True
                            print("   ✅ RED button clicked")
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not red_clicked:
                print("   ❌ Could not click RED button")
                return False
            
            # Set stake
            stake_set = self.set_stake(self.stake)
            if not stake_set:
                print("   ❌ Could not set stake")
                return False
            
            # Place bet
            bet_placed = self.confirm_bet()
            if not bet_placed:
                print("   ❌ Could not place bet")
                return False
            
            print("✅ RED bet placed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ RED bet error: {e}")
            return False
    
    def set_stake(self, stake):
        """Set stake amount"""
        try:
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@placeholder, 'amount')]"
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
            
        except:
            return False
    
    def confirm_bet(self):
        """Confirm/place the bet"""
        try:
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]"
            ]
            
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print("   ✅ Bet confirmed")
                            time.sleep(2)
                            return True
                except:
                    continue
            
            print("   ❌ Could not find confirm button")
            return False
            
        except:
            return False
    
    def command_interface(self):
        """Command interface"""
        while self.running:
            try:
                command = input("🎮 Command (login, game, analyze, test, status, stop): ").strip().lower()
                
                if command == 'login':
                    self.login_to_betika()
                
                elif command == 'game':
                    self.navigate_to_mega_roulette()
                
                elif command == 'analyze':
                    self.analyze_betting_interface()
                
                elif command == 'test':
                    self.test_betting()
                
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
                    print("💡 Commands: login, game, analyze, test, status, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_working_bot(self):
        """Start the working bot"""
        try:
            print("🚀 STARTING WORKING MEGA ROULETTE 3000 BOT")
            print("=" * 60)
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            self.running = True
            
            # Command interface
            self.command_interface()
            
        except Exception as e:
            print(f"❌ Working bot start error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n🏹️ WORKING MEGA ROULETTE 3000 BOT STOPPED")
            print("=" * 60)
            print(f"🔐 Login Status: {'Success' if self.logged_in else 'Failed'}")
            print("🎯 Working bot session completed!")
            print("=" * 60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🎰 WORKING MEGA ROULETTE 3000 BOT")
    print("🎯 Based on actual Betika login page")
    print("🔐 Handles the real login interface")
    print("💰 Tests actual betting functionality")
    print("📊 Comprehensive debugging")
    print("=" * 60)
    
    bot = WorkingMega3000()
    bot.start_working_bot()

if __name__ == "__main__":
    main()
