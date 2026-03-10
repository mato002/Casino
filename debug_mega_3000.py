#!/usr/bin/env python3
"""
Debug Mega Roulette 3000 Bot
Focus on debugging login and game loading issues
"""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class DebugMega3000:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        print("🔍 DEBUG MEGA ROULETTE 3000 BOT")
        print("🎯 Focus on debugging login and loading")
    
    def setup_chrome(self):
        """Setup Chrome with debugging"""
        try:
            options = Options()
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            
            self.driver = webdriver.Chrome(options=options)
            
            print("✅ Chrome setup complete")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def debug_login_process(self):
        """Debug the login process step by step"""
        try:
            print("🔍 DEBUG LOGIN PROCESS")
            
            # Step 1: Check if credentials file exists
            try:
                with open("betika_credentials.json", "r") as f:
                    credentials = json.load(f)
                print(f"✅ Credentials file found for: {credentials.get('username', 'Unknown')}")
            except FileNotFoundError:
                print("❌ No credentials file found")
                return False
            except Exception as e:
                print(f"❌ Error reading credentials: {e}")
                return False
            
            # Step 2: Try different login approaches
            approaches = [
                ("Direct Login Page", "https://www.betika.com/en-ke/login"),
                ("Homepage Login", "https://www.betika.com"),
                ("Alternative Login", "https://www.betika.com/login")
            ]
            
            for approach_name, url in approaches:
                print(f"\n📍 Trying: {approach_name}")
                print(f"🌐 URL: {url}")
                
                try:
                    self.driver.get(url)
                    time.sleep(3)
                    
                    # Check current page
                    current_url = self.driver.current_url
                    page_title = self.driver.title
                    print(f"📄 Current URL: {current_url}")
                    print(f"📄 Page title: {page_title}")
                    
                    # Check if already logged in
                    if self.check_login_status():
                        print("✅ Already logged in!")
                        self.logged_in = True
                        return True
                    
                    # Look for login form elements
                    login_elements = self.find_login_elements()
                    
                    if login_elements['username_found'] and login_elements['password_found']:
                        print("✅ Login form found, attempting to fill...")
                        
                        # Fill form
                        if self.fill_login_form(credentials):
                            # Submit
                            if self.submit_login():
                                # Wait and verify
                                time.sleep(5)
                                if self.check_login_status():
                                    print(f"✅ Login successful via {approach_name}")
                                    self.logged_in = True
                                    return True
                                else:
                                    print(f"❌ Login verification failed via {approach_name}")
                            else:
                                print(f"❌ Could not submit login via {approach_name}")
                        else:
                            print(f"❌ Could not fill login form via {approach_name}")
                    else:
                        print(f"❌ Login form not found via {approach_name}")
                        print(f"   Username field: {'Found' if login_elements['username_found'] else 'Not found'}")
                        print(f"   Password field: {'Found' if login_elements['password_found'] else 'Not found'}")
                        print(f"   Submit button: {'Found' if login_elements['submit_found'] else 'Not found'}")
                        
                        # Save page source for debugging
                        self.save_debug_page(f"debug_{approach_name.lower().replace(' ', '_')}")
                        
                except Exception as e:
                    print(f"❌ Error with {approach_name}: {e}")
                    continue
            
            print("❌ All login approaches failed")
            return False
            
        except Exception as e:
            print(f"❌ Debug login error: {e}")
            return False
    
    def find_login_elements(self):
        """Find login form elements"""
        try:
            elements = {
                'username_found': False,
                'password_found': False,
                'submit_found': False
            }
            
            # Username selectors
            username_selectors = [
                "//input[@name='username']",
                "//input[@name='email']",
                "//input[@type='text']",
                "//input[contains(@placeholder, 'username')]",
                "//input[contains(@placeholder, 'email')]"
            ]
            
            for selector in username_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements['username_found'] = True
                        break
                except:
                    continue
            
            # Password selectors
            password_selectors = [
                "//input[@name='password']",
                "//input[@type='password']",
                "//input[contains(@placeholder, 'password')]"
            ]
            
            for selector in password_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements['password_found'] = True
                        break
                except:
                    continue
            
            # Submit selectors
            submit_selectors = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'Sign In')]",
                "//input[@type='submit']"
            ]
            
            for selector in submit_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements['submit_found'] = True
                        break
                except:
                    continue
            
            return elements
            
        except Exception as e:
            print(f"❌ Find login elements error: {e}")
            return {'username_found': False, 'password_found': False, 'submit_found': False}
    
    def fill_login_form(self, credentials):
        """Fill login form"""
        try:
            # Fill username
            username_selectors = [
                "//input[@name='username']",
                "//input[@name='email']",
                "//input[@type='text']",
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
                            print("   ✅ Username filled")
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Fill password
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
                        if element.is_displayed():
                            element.clear()
                            element.send_keys(credentials['password'])
                            password_filled = True
                            print("   ✅ Password filled")
                            time.sleep(1)
                            break
                except:
                    continue
            
            return username_filled and password_filled
            
        except Exception as e:
            print(f"❌ Fill login form error: {e}")
            return False
    
    def submit_login(self):
        """Submit login"""
        try:
            submit_selectors = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'Sign In')]",
                "//input[@type='submit']"
            ]
            
            for selector in submit_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.click()
                            print("   ✅ Submit button clicked")
                            time.sleep(2)
                            return True
                except:
                    continue
            
            print("   ❌ Could not find submit button")
            return False
            
        except Exception as e:
            print(f"❌ Submit login error: {e}")
            return False
    
    def check_login_status(self):
        """Check login status"""
        try:
            indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]",
                "//button[contains(text(), 'Logout')]"
            ]
            
            for indicator in indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            # URL check
            current_url = self.driver.current_url.lower()
            if 'login' not in current_url:
                return True
            
            return False
        except:
            return False
    
    def save_debug_page(self, filename):
        """Save page source for debugging"""
        try:
            with open(f"{filename}.html", "w", encoding="utf-8") as f:
                f.write(self.driver.page_source)
            print(f"💾 Page saved to: {filename}.html")
            
            self.driver.save_screenshot(f"{filename}.png")
            print(f"📸 Screenshot saved to: {filename}.png")
            
        except Exception as e:
            print(f"❌ Save debug page error: {e}")
    
    def debug_game_loading(self):
        """Debug game loading process"""
        try:
            print("\n🎯 DEBUG GAME LOADING")
            
            game_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
            
            print(f"🌐 Loading game URL: {game_url}")
            self.driver.get(game_url)
            
            # Wait and check progress
            for i in range(30):
                time.sleep(1)
                
                if i % 5 == 0:
                    print(f"   Waiting... {i}/30 seconds")
                    
                    # Check page content
                    page_text = self.driver.page_source.lower()
                    indicators = ['mega roulette', 'roulette3000', 'pragmatic', 'bet']
                    found = [ind for ind in indicators if ind in page_text]
                    
                    print(f"   Indicators found: {found}")
                    
                    # Check for iframes
                    iframes = self.driver.find_elements(By.XPATH, "//iframe")
                    if iframes:
                        print(f"   Found {len(iframes)} iframe(s)")
                        for j, iframe in enumerate(iframes):
                            try:
                                src = iframe.get_attribute('src')
                                print(f"     Iframe {j+1}: {src}")
                            except:
                                print(f"     Iframe {j+1}: [error getting src]")
            
            # Final check
            print("\n📊 FINAL GAME LOADING CHECK:")
            page_text = self.driver.page_source.lower()
            indicators = ['mega roulette', 'roulette3000', 'pragmatic', 'bet', 'multiplier']
            found = [ind for ind in indicators if ind in page_text]
            print(f"   Final indicators: {found}")
            
            # Check for game elements
            game_elements = self.find_game_elements()
            print(f"   Game elements found: {game_elements}")
            
            # Save final page
            self.save_debug_page("debug_game_final")
            
            return len(found) >= 3
            
        except Exception as e:
            print(f"❌ Debug game loading error: {e}")
            return False
    
    def find_game_elements(self):
        """Find game elements"""
        try:
            elements_found = {
                'red_button': False,
                'black_button': False,
                'stake_input': False,
                'place_bet': False,
                'number_buttons': 0,
                'iframes': 0
            }
            
            # Check main content
            red_selectors = ["//button[contains(text(), 'RED')]", "//button[contains(text(), 'Red')]", "//button[contains(@class, 'red'])"]
            for selector in red_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements_found['red_button'] = True
                        break
                except:
                    continue
            
            black_selectors = ["//button[contains(text(), 'BLACK')]", "//button[contains(text(), 'Black')]", "//button[contains(@class, 'black'])"]
            for selector in black_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements_found['black_button'] = True
                        break
                except:
                    continue
            
            stake_selectors = ["//input[contains(@class, 'stake')]", "//input[@name='stake']", "//input[contains(@placeholder, 'stake'])"]
            for selector in stake_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements_found['stake_input'] = True
                        break
                except:
                    continue
            
            place_selectors = ["//button[contains(text(), 'Place Bet')]", "//button[contains(text(), 'Bet')]", "//button[contains(text(), 'Confirm'])"]
            for selector in place_selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements_found['place_bet'] = True
                        break
                except:
                    continue
            
            # Count number buttons
            for i in range(1, 37):
                try:
                    elems = self.driver.find_elements(By.XPATH, f"//button[contains(text(), '{i}')]")
                    if elems and any(elem.is_displayed() for elem in elems):
                        elements_found['number_buttons'] += 1
                except:
                    continue
            
            # Count iframes
            try:
                iframes = self.driver.find_elements(By.XPATH, "//iframe")
                elements_found['iframes'] = len(iframes)
            except:
                pass
            
            return elements_found
            
        except Exception as e:
            print(f"❌ Find game elements error: {e}")
            return {'red_button': False, 'black_button': False, 'stake_input': False, 'place_bet': False, 'number_buttons': 0, 'iframes': 0}
    
    def debug_iframe_content(self):
        """Debug iframe content"""
        try:
            print("\n🔍 DEBUG IFRAME CONTENT")
            
            iframes = self.driver.find_elements(By.XPATH, "//iframe")
            
            if not iframes:
                print("❌ No iframes found")
                return False
            
            for i, iframe in enumerate(iframes):
                try:
                    print(f"\n📍 Checking iframe {i+1}:")
                    
                    # Switch to iframe
                    self.driver.switch_to.frame(iframe)
                    
                    # Check content
                    iframe_text = self.driver.page_source.lower()
                    indicators = ['red', 'black', 'bet', 'place', 'stake']
                    found = [ind for ind in indicators if ind in iframe_text]
                    
                    print(f"   Indicators in iframe: {found}")
                    
                    # Check for elements
                    iframe_elements = self.find_game_elements()
                    print(f"   Elements in iframe: {iframe_elements}")
                    
                    # Switch back
                    self.driver.switch_to.default_content()
                    
                    if len(found) >= 2:
                        print(f"✅ Iframe {i+1} contains game elements!")
                        return True
                    
                except Exception as e:
                    print(f"   ❌ Error checking iframe {i+1}: {e}")
                    try:
                        self.driver.switch_to.default_content()
                    except:
                        pass
            
            print("❌ No iframe contains game elements")
            return False
            
        except Exception as e:
            print(f"❌ Debug iframe content error: {e}")
            return False
    
    def command_interface(self):
        """Debug command interface"""
        while self.running:
            try:
                command = input("🔍 Command (login, game, iframe, save, status, stop): ").strip().lower()
                
                if command == 'login':
                    self.debug_login_process()
                
                elif command == 'game':
                    self.debug_game_loading()
                
                elif command == 'iframe':
                    self.debug_iframe_content()
                
                elif command == 'save':
                    self.save_debug_page("manual_debug")
                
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
                    print("💡 Commands: login, game, iframe, save, status, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_debug_bot(self):
        """Start the debug bot"""
        try:
            print("🚀 STARTING DEBUG MEGA ROULETTE 3000 BOT")
            print("=" * 50)
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            self.running = True
            
            # Command interface
            self.command_interface()
            
        except Exception as e:
            print(f"❌ Debug bot start error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the debug bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n🏹️ DEBUG MEGA ROULETTE 3000 BOT STOPPED")
            print("=" * 50)
            print("🔍 Debug session completed!")
            print("💾 Check saved HTML files for analysis")
            print("=" * 50)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🔍 DEBUG MEGA ROULETTE 3000 BOT")
    print("🎯 Focus on debugging login and loading")
    print("💾 Saves debug information for analysis")
    print("📊 Step-by-step problem diagnosis")
    print("=" * 50)
    
    bot = DebugMega3000()
    bot.start_debug_bot()

if __name__ == "__main__":
    main()
