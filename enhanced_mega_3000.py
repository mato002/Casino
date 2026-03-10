#!/usr/bin/env python3
"""
Enhanced Mega Roulette 3000 Bot
Handles iframes and longer loading times
"""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class EnhancedMega3000:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Game configuration
        self.game_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        self.stake = 50
        
        print("🚀 ENHANCED MEGA ROULETTE 3000 BOT")
        print("🎯 Handles iframes and loading delays")
    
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
            
            print("✅ Enhanced Chrome setup complete")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def auto_login(self):
        """Auto login using saved credentials"""
        try:
            print("🔐 AUTO LOGIN PROCESS")
            
            # Load credentials
            with open("betika_credentials.json", "r") as f:
                credentials = json.load(f)
            
            print(f"✅ Loaded credentials for: {credentials.get('username', 'Unknown')}")
            
            # Direct login
            self.driver.get("https://www.betika.com/en-ke/login")
            time.sleep(3)
            
            # Fill login
            username_filled = False
            password_filled = False
            
            # Username
            username_selectors = ["//input[@name='username']", "//input[@type='text']"]
            for selector in username_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.clear()
                            element.send_keys(credentials['username'])
                            username_filled = True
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
                            password_filled = True
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Submit
            submit_selectors = ["//button[@type='submit']", "//button[contains(text(), 'Login'])"]
            for selector in submit_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.click()
                            time.sleep(3)
                            break
                except:
                    continue
            
            # Verify login
            if self.check_login_status():
                print("✅ Login successful!")
                self.logged_in = True
                return True
            else:
                print("❌ Login failed")
                return False
                
        except Exception as e:
            print(f"❌ Auto login error: {e}")
            return False
    
    def check_login_status(self):
        """Check if logged in"""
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
    
    def navigate_to_game_with_wait(self):
        """Navigate to game with extended wait time"""
        try:
            print("🎯 NAVIGATING TO MEGA ROULETTE 3000")
            print("⏳ This may take up to 30 seconds to fully load...")
            
            self.driver.get(self.game_url)
            
            # Extended wait for game to load
            for i in range(30):
                time.sleep(1)
                if i % 5 == 0:
                    print(f"   Waiting... {i}/30 seconds")
            
            print("✅ Extended wait complete")
            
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
                'bet'
            ]
            
            found = [ind for ind in indicators if ind in page_text]
            print(f"📊 Game indicators found: {found}")
            
            return len(found) >= 3
            
        except Exception as e:
            return False
    
    def check_for_iframe(self):
        """Check if game is in iframe"""
        try:
            print("🔍 CHECKING FOR IFRAME")
            
            # Look for iframes
            iframe_selectors = [
                "//iframe",
                "//iframe[contains(@src, 'pragmatic')]",
                "//iframe[contains(@src, 'game')]"
            ]
            
            for selector in iframe_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements:
                        print(f"✅ Found {len(elements)} iframe(s)")
                        
                        for i, iframe in enumerate(elements):
                            try:
                                if iframe.is_displayed():
                                    print(f"   Iframe {i+1}: {iframe.get_attribute('src')}")
                                    
                                    # Switch to iframe
                                    self.driver.switch_to.frame(iframe)
                                    
                                    # Check for game elements inside iframe
                                    if self.check_game_elements_in_frame():
                                        print(f"✅ Game elements found in iframe {i+1}")
                                        return True
                                    
                                    # Switch back to main content
                                    self.driver.switch_to.default_content()
                            except:
                                continue
                except:
                    continue
            
            print("❌ No suitable iframe found with game elements")
            return False
            
        except Exception as e:
            print(f"❌ Iframe check error: {e}")
            return False
    
    def check_game_elements_in_frame(self):
        """Check for game elements inside iframe"""
        try:
            # Look for betting elements
            element_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'BLACK')]",
                "//input[contains(@class, 'stake')]",
                "//button[contains(text(), 'Place Bet')]"
            ]
            
            found_elements = 0
            for selector in element_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        found_elements += 1
                except:
                    continue
            
            print(f"   Found {found_elements}/4 game elements in iframe")
            return found_elements >= 2
            
        except Exception as e:
            print(f"   ❌ Frame element check error: {e}")
            return False
    
    def comprehensive_interface_test(self):
        """Comprehensive interface testing"""
        try:
            print("🔍 COMPREHENSIVE INTERFACE TEST")
            
            # Test in main content first
            print("📍 Testing main content...")
            main_results = self.test_betting_elements()
            
            # Test in iframe if available
            print("📍 Testing iframe content...")
            iframe_results = self.check_for_iframe()
            
            if iframe_results:
                print("✅ Game elements found in iframe!")
                return True
            elif main_results['found'] >= 2:
                print("✅ Game elements found in main content!")
                return True
            else:
                print("❌ Game elements not found")
                return False
                
        except Exception as e:
            print(f"❌ Comprehensive test error: {e}")
            return False
    
    def test_betting_elements(self):
        """Test betting elements in current context"""
        try:
            results = {'found': 0, 'elements': {}}
            
            # Test RED button
            red_selectors = ["//button[contains(text(), 'RED')]", "//button[contains(text(), 'Red')]", "//button[contains(@class, 'red'])"]
            for selector in red_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        results['elements']['red'] = True
                        results['found'] += 1
                        print(f"   ✅ RED button found")
                        break
                except:
                    continue
            
            # Test BLACK button
            black_selectors = ["//button[contains(text(), 'BLACK')]", "//button[contains(text(), 'Black')]", "//button[contains(@class, 'black'])"]
            for selector in black_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        results['elements']['black'] = True
                        results['found'] += 1
                        print(f"   ✅ BLACK button found")
                        break
                except:
                    continue
            
            # Test stake input
            stake_selectors = ["//input[contains(@class, 'stake')]", "//input[@name='stake']", "//input[contains(@placeholder, 'stake'])"]
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        results['elements']['stake'] = True
                        results['found'] += 1
                        print(f"   ✅ Stake input found")
                        break
                except:
                    continue
            
            # Test place bet button
            place_selectors = ["//button[contains(text(), 'Place Bet')]", "//button[contains(text(), 'Bet')]", "//button[contains(text(), 'Confirm'])"]
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        results['elements']['place'] = True
                        results['found'] += 1
                        print(f"   ✅ Place bet button found")
                        break
                except:
                    continue
            
            return results
            
        except Exception as e:
            print(f"❌ Betting elements test error: {e}")
            return {'found': 0, 'elements': {}}
    
    def test_betting_in_context(self):
        """Test betting in current context (main or iframe)"""
        try:
            print("💰 TESTING BETTING IN CURRENT CONTEXT")
            
            # Test RED bet
            red_success = self.place_color_bet_in_context('red', self.stake)
            
            if red_success:
                print("✅ RED bet test successful!")
                return True
            else:
                print("❌ RED bet test failed")
                return False
                
        except Exception as e:
            print(f"❌ Betting test error: {e}")
            return False
    
    def place_color_bet_in_context(self, color, stake):
        """Place color bet in current context"""
        try:
            print(f"🎯 Testing {color.upper()} bet...")
            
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
            button_clicked = False
            for selector in button_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            button_clicked = True
                            print(f"   ✅ {color.upper()} button clicked")
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not button_clicked:
                print(f"   ❌ Could not click {color} button")
                return False
            
            # Set stake
            stake_success = self.set_stake_in_context(stake)
            if not stake_success:
                print(f"   ❌ Could not set stake")
                return False
            
            # Place bet
            place_success = self.place_bets_in_context()
            return place_success
            
        except Exception as e:
            print(f"   ❌ {color} bet error: {e}")
            return False
    
    def set_stake_in_context(self, stake):
        """Set stake in current context"""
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
    
    def place_bets_in_context(self):
        """Place bets in current context"""
        try:
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]"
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
        """Enhanced command interface"""
        while self.running:
            try:
                command = input("🎮 Command (test main, test iframe, test bet, switch main, switch iframe, status, stop): ").strip().lower()
                
                if command == 'test main':
                    self.driver.switch_to.default_content()
                    results = self.test_betting_elements()
                    print(f"📊 Main content: {results['found']} elements found")
                
                elif command == 'test iframe':
                    self.check_for_iframe()
                
                elif command == 'test bet':
                    self.test_betting_in_context()
                
                elif command == 'switch main':
                    self.driver.switch_to.default_content()
                    print("✅ Switched to main content")
                
                elif command == 'switch iframe':
                    iframes = self.driver.find_elements(By.XPATH, "//iframe")
                    if iframes:
                        self.driver.switch_to.frame(iframes[0])
                        print("✅ Switched to first iframe")
                    else:
                        print("❌ No iframes found")
                
                elif command == 'status':
                    print(f"📊 STATUS:")
                    print(f"   Running: {'Yes' if self.running else 'No'}")
                    print(f"   Logged In: {'Yes' if self.logged_in else 'No'}")
                    print(f"   Current URL: {self.driver.current_url}")
                    print(f"   Current context: {'Main' if self.driver.current_url.startswith('http') else 'Iframe'}")
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: test main, test iframe, test bet, switch main, switch iframe, status, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_enhanced_bot(self):
        """Start the enhanced bot"""
        try:
            print("🚀 STARTING ENHANCED MEGA ROULETTE 3000 BOT")
            print("=" * 60)
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            # Auto login
            if not self.auto_login():
                return False
            
            # Navigate with extended wait
            if not self.navigate_to_game_with_wait():
                print("⚠️ Game may still be loading, continuing...")
            
            # Comprehensive interface test
            if self.comprehensive_interface_test():
                print("✅ Interface test passed!")
            else:
                print("⚠️ Interface test failed, but continuing...")
            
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
            
            print("\n🏹️ ENHANCED MEGA ROULETTE 3000 BOT STOPPED")
            print("=" * 60)
            print(f"🔐 Login Status: {'Success' if self.logged_in else 'Failed'}")
            print("🎯 Enhanced bot completed!")
            print("=" * 60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🚀 ENHANCED MEGA ROULETTE 3000 BOT")
    print("🎯 Handles iframes and loading delays")
    print("🔐 Auto login with saved credentials")
    print("💰 Comprehensive betting interface testing")
    print("📊 Enhanced debugging capabilities")
    print("=" * 60)
    
    bot = EnhancedMega3000()
    bot.start_enhanced_bot()

if __name__ == "__main__":
    main()
