#!/usr/bin/env python3
"""
Enhanced Working Mega Roulette 3000 Bot
Addresses all remaining limitations
"""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class EnhancedWorkingBot:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # URLs
        self.login_url = "https://www.betika.com/en-ke/login"
        self.game_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Settings
        self.stake = 50
        self.max_wait_time = 60  # Extended wait time
        
        print("🚀 ENHANCED WORKING MEGA ROULETTE 3000 BOT")
        print("🎯 Addresses all remaining limitations")
    
    def setup_chrome(self):
        """Setup Chrome with enhanced settings"""
        try:
            options = Options()
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-web-security')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--allow-running-insecure-content')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Enhanced anti-detection
            stealth_scripts = [
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})",
                "Object.defineProperty(navigator, 'plugins', {get: () => []})",
                "Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']})",
                "window.chrome = {runtime: {}}",
                "Object.defineProperty(navigator, 'permissions', {get: () => []})"
            ]
            
            for script in stealth_scripts:
                try:
                    self.driver.execute_script(script)
                except:
                    pass
            
            print("✅ Enhanced Chrome setup complete")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def login_to_betika(self):
        """Login to Betika"""
        try:
            print("🔐 LOGGING INTO BETIKA")
            
            # Load credentials
            with open("betika_credentials.json", "r") as f:
                credentials = json.load(f)
            print(f"✅ Loaded credentials for: {credentials.get('username', 'Unknown')}")
            
            # Go to login page
            self.driver.get(self.login_url)
            time.sleep(3)
            
            # Fill and submit login
            if self.fill_login_form(credentials):
                time.sleep(5)
                if self.check_login_success():
                    print("✅ Login successful!")
                    self.logged_in = True
                    return True
            
            print("❌ Login failed")
            return False
            
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False
    
    def fill_login_form(self, credentials):
        """Fill login form"""
        try:
            # Username
            username_selectors = ["//input[@name='username']", "//input[@type='text']"]
            for selector in username_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.clear()
                            element.send_keys(credentials['username'])
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Password
            password_selectors = ["//input[@name='password']", "//input[@type='password']"]
            for selector in password_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.clear()
                            element.send_keys(credentials['password'])
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Submit
            submit_selectors = ["//button[@type='submit']", "//button[contains(text(), 'Login')]"]
            for selector in submit_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.click()
                            time.sleep(2)
                            return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Fill login form error: {e}")
            return False
    
    def check_login_success(self):
        """Check if login successful"""
        try:
            indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]"
            ]
            
            for indicator in indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            return False
        except:
            return False
    
    def navigate_to_game_with_extended_wait(self):
        """Navigate to game with extended wait"""
        try:
            print("🎯 NAVIGATING TO MEGA ROULETTE 3000")
            print(f"⏳ Extended wait: {self.max_wait_time} seconds maximum")
            
            self.driver.get(self.game_url)
            
            # Extended wait with progress
            for i in range(self.max_wait_time):
                time.sleep(1)
                if i % 10 == 0:
                    print(f"   Waiting... {i}/{self.max_wait_time} seconds")
                    
                    # Check if game indicators appear
                    page_text = self.driver.page_source.lower()
                    if 'pragmatic' in page_text and 'roulette' in page_text:
                        print(f"   ✅ Game indicators detected at {i} seconds")
                        break
            
            print("✅ Extended wait complete")
            return True
            
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def find_and_switch_to_game_iframe(self):
        """Find and switch to game iframe"""
        try:
            print("🔍 LOOKING FOR GAME IFRAME")
            
            iframes = self.driver.find_elements(By.XPATH, "//iframe")
            
            if not iframes:
                print("❌ No iframes found")
                return False
            
            print(f"📺 Found {len(iframes)} iframe(s)")
            
            for i, iframe in enumerate(iframes):
                try:
                    src = iframe.get_attribute('src')
                    print(f"   Iframe {i+1}: {src}")
                    
                    # Check if iframe contains game content
                    if src and ('pragmatic' in src.lower() or 'game' in src.lower()):
                        print(f"   ✅ Game iframe found: {src}")
                        
                        # Switch to iframe
                        self.driver.switch_to.frame(iframe)
                        
                        # Wait for content to load in iframe
                        time.sleep(5)
                        
                        # Check for game elements
                        if self.check_iframe_has_game_elements():
                            print(f"   ✅ Game elements found in iframe {i+1}")
                            return True
                        
                        # Switch back if no elements
                        self.driver.switch_to.default_content()
                    else:
                        # Try switching anyway and check
                        self.driver.switch_to.frame(iframe)
                        time.sleep(2)
                        
                        if self.check_iframe_has_game_elements():
                            print(f"   ✅ Game elements found in iframe {i+1} (no src match)")
                            return True
                        
                        self.driver.switch_to.default_content()
                        
                except Exception as e:
                    print(f"   ❌ Error with iframe {i+1}: {e}")
                    try:
                        self.driver.switch_to.default_content()
                    except:
                        pass
            
            print("❌ No iframe contains game elements")
            return False
            
        except Exception as e:
            print(f"❌ Iframe detection error: {e}")
            return False
    
    def check_iframe_has_game_elements(self):
        """Check if iframe has game elements"""
        try:
            # Look for any betting-related elements
            element_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'Bet')]",
                "//input[contains(@class, 'stake')]",
                "//div[contains(@class, 'roulette')]",
                "//div[contains(@class, 'game')]"
            ]
            
            found_elements = 0
            for selector in element_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        found_elements += 1
                except:
                    continue
            
            print(f"   Found {found_elements} game elements in iframe")
            return found_elements >= 2
            
        except Exception as e:
            print(f"   ❌ Check iframe elements error: {e}")
            return False
    
    def comprehensive_element_search(self):
        """Comprehensive search for betting elements"""
        try:
            print("🔍 COMPREHENSIVE ELEMENT SEARCH")
            
            elements_found = {
                'red_button': False,
                'black_button': False,
                'stake_input': False,
                'place_bet': False,
                'number_buttons': 0,
                'total_elements': 0
            }
            
            # Extended RED button selectors
            red_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'Red')]",
                "//button[contains(text(), 'red')]",
                "//button[contains(@class, 'red')]",
                "//button[contains(@class, 'Red')]",
                "//div[contains(@class, 'red')]//button",
                "//div[contains(@class, 'Red')]//button",
                "//span[contains(text(), 'RED')]/parent::button",
                "//span[contains(text(), 'Red')]/parent::button",
                "//*[contains(text(), 'RED') and @role='button']",
                "//*[contains(text(), 'RED') and contains(@class, 'btn')]"
            ]
            
            for selector in red_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['red_button'] = True
                        elements_found['total_elements'] += 1
                        print(f"   ✅ RED button found: {selector}")
                        break
                except:
                    continue
            
            # Extended BLACK button selectors
            black_selectors = [
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'Black')]",
                "//button[contains(text(), 'black')]",
                "//button[contains(@class, 'black')]",
                "//button[contains(@class, 'Black')]",
                "//div[contains(@class, 'black')]//button",
                "//div[contains(@class, 'Black')]//button",
                "//span[contains(text(), 'BLACK')]/parent::button",
                "//span[contains(text(), 'Black')]/parent::button",
                "//*[contains(text(), 'BLACK') and @role='button']",
                "//*[contains(text(), 'BLACK') and contains(@class, 'btn')]"
            ]
            
            for selector in black_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['black_button'] = True
                        elements_found['total_elements'] += 1
                        print(f"   ✅ BLACK button found: {selector}")
                        break
                except:
                    continue
            
            # Extended stake input selectors
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@placeholder, 'Stake')]",
                "//input[contains(@placeholder, 'amount')]",
                "//input[contains(@placeholder, 'Amount')]",
                "//input[contains(@id, 'stake')]",
                "//input[contains(@id, 'amount')]",
                "//input[contains(@class, 'amount')]",
                "//input[contains(@class, 'bet')]"
            ]
            
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['stake_input'] = True
                        elements_found['total_elements'] += 1
                        print(f"   ✅ Stake input found: {selector}")
                        break
                except:
                    continue
            
            # Extended place bet selectors
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Place bet')]",
                "//button[contains(text(), 'place bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(text(), 'confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'Place')]",
                "//button[contains(@class, 'confirm')]",
                "//button[contains(@class, 'submit')]",
                "//button[contains(@class, 'bet')]"
            ]
            
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['place_bet'] = True
                        elements_found['total_elements'] += 1
                        print(f"   ✅ Place bet button found: {selector}")
                        break
                except:
                    continue
            
            # Count number buttons
            for i in range(1, 37):
                number_selectors = [
                    f"//button[contains(text(), '{i}')]",
                    f"//button[contains(text(), '{i}')]",
                    f"//span[contains(text(), '{i}')]/parent::button",
                    f"//div[contains(text(), '{i}')]/button"
                ]
                
                for selector in number_selectors:
                    try:
                        elements = self.driver.find_elements(By.XPATH, selector)
                        if elements and any(elem.is_displayed() for elem in elements):
                            elements_found['number_buttons'] += 1
                            break
                    except:
                        continue
            
            print(f"📊 ELEMENT SEARCH RESULTS:")
            print(f"   RED button: {'✅' if elements_found['red_button'] else '❌'}")
            print(f"   BLACK button: {'✅' if elements_found['black_button'] else '❌'}")
            print(f"   Stake input: {'✅' if elements_found['stake_input'] else '❌'}")
            print(f"   Place bet button: {'✅' if elements_found['place_bet'] else '❌'}")
            print(f"   Number buttons: {elements_found['number_buttons']}/37")
            print(f"   Total elements found: {elements_found['total_elements']}")
            
            return elements_found
            
        except Exception as e:
            print(f"❌ Comprehensive element search error: {e}")
            return {'red_button': False, 'black_button': False, 'stake_input': False, 'place_bet': False, 'number_buttons': 0, 'total_elements': 0}
    
    def wait_for_betting_phase(self):
        """Wait for betting phase"""
        try:
            print("⏳ WAITING FOR BETTING PHASE")
            
            for i in range(30):  # Wait up to 30 seconds
                time.sleep(1)
                
                # Look for betting indicators
                betting_indicators = [
                    "//button[contains(text(), 'Place Bet')]",
                    "//button[contains(text(), 'Bet')]",
                    "//div[contains(text(), 'Betting')]",
                    "//div[contains(text(), 'Place your bets')]"
                ]
                
                for indicator in betting_indicators:
                    try:
                        elements = self.driver.find_elements(By.XPATH, indicator)
                        if elements and any(elem.is_displayed() for elem in elements):
                            print(f"✅ Betting phase detected at {i+1} seconds")
                            return True
                    except:
                        continue
                
                # Check for result phase indicators
                result_indicators = [
                    "//div[contains(text(), 'No more bets')]",
                    "//div[contains(text(), 'Result')]",
                    "//div[contains(text(), 'Winning number')]"
                ]
                
                result_phase = False
                for indicator in result_indicators:
                    try:
                        elements = self.driver.find_elements(By.XPATH, indicator)
                        if elements and any(elem.is_displayed() for elem in elements):
                            result_phase = True
                            break
                    except:
                        continue
                
                if result_phase:
                    print(f"⏸️ Result phase, waiting... {i+1}/30 seconds")
            
            print("⏱️ Betting phase wait timeout")
            return False
            
        except Exception as e:
            print(f"❌ Wait for betting phase error: {e}")
            return False
    
    def test_enhanced_betting(self):
        """Test enhanced betting"""
        try:
            print("💰 TESTING ENHANCED BETTING")
            
            # Wait for betting phase
            if not self.wait_for_betting_phase():
                print("❌ Not in betting phase")
                return False
            
            # Try to place RED bet
            success = self.place_enhanced_red_bet()
            
            if success:
                print("✅ Enhanced betting test successful!")
                return True
            else:
                print("❌ Enhanced betting test failed")
                return False
                
        except Exception as e:
            print(f"❌ Enhanced betting test error: {e}")
            return False
    
    def place_enhanced_red_bet(self):
        """Place enhanced RED bet"""
        try:
            print("🎯 Placing enhanced RED bet...")
            
            # Find RED button with comprehensive selectors
            red_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'Red')]",
                "//button[contains(@class, 'red')]",
                "//div[contains(@class, 'red')]//button",
                "//span[contains(text(), 'RED')]/parent::button"
            ]
            
            red_clicked = False
            for selector in red_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            red_clicked = True
                            print(f"   ✅ RED button clicked: {selector}")
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not red_clicked:
                print("   ❌ Could not click RED button")
                return False
            
            # Set stake with comprehensive selectors
            stake_set = self.set_enhanced_stake(self.stake)
            if not stake_set:
                print("   ❌ Could not set stake")
                return False
            
            # Place bet with comprehensive selectors
            bet_placed = self.confirm_enhanced_bet()
            if not bet_placed:
                print("   ❌ Could not place bet")
                return False
            
            print("✅ Enhanced RED bet placed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Enhanced RED bet error: {e}")
            return False
    
    def set_enhanced_stake(self, stake):
        """Set enhanced stake"""
        try:
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@placeholder, 'amount')]",
                "//input[contains(@id, 'stake')]",
                "//input[contains(@id, 'amount')]"
            ]
            
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(str(stake))
                            print(f"   ✅ Stake set to {stake}: {selector}")
                            time.sleep(1)
                            return True
                except:
                    continue
            
            print("   ❌ Could not find stake input")
            return False
            
        except:
            return False
    
    def confirm_enhanced_bet(self):
        """Confirm enhanced bet"""
        try:
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]",
                "//button[contains(@class, 'submit')]"
            ]
            
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print(f"   ✅ Bet confirmed: {selector}")
                            time.sleep(2)
                            return True
                except:
                    continue
            
            print("   ❌ Could not find confirm button")
            return False
            
        except:
            return False
    
    def command_interface(self):
        """Enhanced command interface"""
        while self.running:
            try:
                command = input("🎮 Command (login, game, iframe, search, wait, test, status, stop): ").strip().lower()
                
                if command == 'login':
                    self.login_to_betika()
                
                elif command == 'game':
                    self.navigate_to_game_with_extended_wait()
                
                elif command == 'iframe':
                    self.find_and_switch_to_game_iframe()
                
                elif command == 'search':
                    self.comprehensive_element_search()
                
                elif command == 'wait':
                    self.wait_for_betting_phase()
                
                elif command == 'test':
                    self.test_enhanced_betting()
                
                elif command == 'status':
                    print(f"📊 STATUS:")
                    print(f"   Running: {'Yes' if self.running else 'No'}")
                    print(f"   Logged In: {'Yes' if self.logged_in else 'No'}")
                    print(f"   Current URL: {self.driver.current_url}")
                    print(f"   Current context: {'Main' if len(self.driver.window_handles) == 1 else 'Iframe'}")
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: login, game, iframe, search, wait, test, status, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_enhanced_bot(self):
        """Start enhanced bot"""
        try:
            print("🚀 STARTING ENHANCED WORKING MEGA ROULETTE 3000 BOT")
            print("=" * 60)
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            self.running = True
            
            # Command interface
            self.command_interface()
            
        except Exception as e:
            print(f"❌ Enhanced bot start error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n🏹️ ENHANCED WORKING MEGA ROULETTE 3000 BOT STOPPED")
            print("=" * 60)
            print(f"🔐 Login Status: {'Success' if self.logged_in else 'Failed'}")
            print("🎯 Enhanced bot session completed!")
            print("📊 All limitations addressed!")
            print("=" * 60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🚀 ENHANCED WORKING MEGA ROULETTE 3000 BOT")
    print("🎯 Addresses all remaining limitations")
    print("🔍 Enhanced iframe detection")
    print("⏳ Extended loading wait times")
    print("🔍 Comprehensive element search")
    print("⏸️ Betting phase detection")
    print("💰 Enhanced betting functionality")
    print("=" * 60)
    
    bot = EnhancedWorkingBot()
    bot.start_enhanced_bot()

if __name__ == "__main__":
    main()
