#!/usr/bin/env python3
"""
Simple Mega Roulette 3000 Bot
Focus on getting to the game and testing betting
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class SimpleMega3000:
    def __init__(self):
        self.driver = None
        self.running = False
        
        # Game URL
        self.game_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Settings
        self.stake = 50
        self.bet_count = 0
        
        print("🎰 SIMPLE MEGA ROULETTE 3000 BOT")
        print("🎯 Focus on game access and betting")
    
    def setup_chrome(self):
        """Setup Chrome"""
        try:
            options = Options()
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Basic anti-detection
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            print("✅ Chrome setup complete")
            return True
        except Exception as e:
            print(f"❌ Chrome error: {e}")
            return False
    
    def manual_login_approach(self):
        """Manual login approach"""
        try:
            print("🔐 MANUAL LOGIN APPROACH")
            
            # Step 1: Go to homepage
            print("🌐 Loading Betika homepage...")
            self.driver.get("https://www.betika.com")
            time.sleep(5)
            
            # Step 2: Check if already logged in
            if self.check_if_logged_in():
                print("✅ Already logged in!")
                return True
            
            # Step 3: Look for login button
            print("🔍 Looking for login button...")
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
                        if element.is_displayed():
                            element.click()
                            login_clicked = True
                            print("✅ Login button clicked")
                            time.sleep(3)
                            break
                except:
                    continue
            
            if not login_clicked:
                print("❌ Could not find login button")
                return False
            
            # Step 4: Wait for manual login
            print("🔑 Please login manually in the browser...")
            print("💡 After login, press Enter to continue")
            input("🔑 Press Enter when you're logged in: ")
            
            # Step 5: Verify login
            if self.check_if_logged_in():
                print("✅ Login verified!")
                return True
            else:
                print("❌ Login verification failed")
                return False
                
        except Exception as e:
            print(f"❌ Manual login error: {e}")
            return False
    
    def check_if_logged_in(self):
        """Check if logged in"""
        try:
            # Look for login indicators
            login_indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]",
                "//button[contains(text(), 'Logout')]"
            ]
            
            for indicator in login_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            return False
            
        except:
            return False
    
    def go_to_mega_roulette_3000(self):
        """Navigate to Mega Roulette 3000"""
        try:
            print("🎯 NAVIGATING TO MEGA ROULETTE 3000")
            print(f"🌐 Loading: {self.game_url}")
            
            self.driver.get(self.game_url)
            time.sleep(15)  # Long wait for game to load
            
            print("📄 Current URL:", self.driver.current_url)
            print("📄 Page title:", self.driver.title)
            
            # Check if game loaded
            if self.verify_game_loaded():
                print("✅ Mega Roulette 3000 loaded!")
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
            
            # Check for game indicators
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
            print(f"❌ Verification error: {e}")
            return False
    
    def analyze_betting_interface(self):
        """Analyze betting interface"""
        try:
            print("🔍 ANALYZING BETTING INTERFACE")
            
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
                        print(f"✅ RED button found: {selector}")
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
                        print(f"✅ BLACK button found: {selector}")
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
                        print(f"✅ Stake input found: {selector}")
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
                        print(f"✅ Place bet button found: {selector}")
                        break
                except:
                    continue
            
            # Check for number buttons (straight up bets)
            number_found = 0
            for i in range(1, 37):
                number_selectors = [
                    f"//button[contains(text(), '{i}')]",
                    f"//button[contains(@class, 'number-{i}')]"
                ]
                
                for selector in number_selectors:
                    try:
                        elements = self.driver.find_elements(By.XPATH, selector)
                        if elements and any(elem.is_displayed() for elem in elements):
                            number_found += 1
                            break
                    except:
                        continue
            
            print(f"📊 BETTING INTERFACE ANALYSIS:")
            print(f"   RED button: {'✅' if red_found else '❌'}")
            print(f"   BLACK button: {'✅' if black_found else '❌'}")
            print(f"   Stake input: {'✅' if stake_found else '❌'}")
            print(f"   Place bet button: {'✅' if place_found else '❌'}")
            print(f"   Number buttons: {number_found}/37 found")
            
            # Check for multiplier indicators
            multiplier_selectors = [
                "//div[contains(@class, 'multiplier')]",
                "//div[contains(text(), 'x')]",
                "//span[contains(text(), 'x')]"
            ]
            
            multiplier_found = False
            for selector in multiplier_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        text = elements[0].text.strip()
                        if 'x' in text and any(char.isdigit() for char in text):
                            multiplier_found = True
                            print(f"✅ Multiplier display found: {text}")
                            break
                except:
                    continue
            
            print(f"   Multiplier display: {'✅' if multiplier_found else '❌'}")
            
            return red_found and black_found and stake_found and place_found
            
        except Exception as e:
            print(f"❌ Interface analysis error: {e}")
            return False
    
    def test_straight_up_betting(self):
        """Test straight up betting (for multipliers)"""
        try:
            print("💰 TESTING STRAIGHT UP BETTING")
            
            # Test betting on a few numbers
            test_numbers = [1, 2, 3]
            
            for number in test_numbers:
                print(f"🎯 Testing bet on number {number}...")
                
                # Find and click number button
                number_selectors = [
                    f"//button[contains(text(), '{number}')]",
                    f"//button[contains(@class, 'number-{number}')]"
                ]
                
                number_clicked = False
                for selector in number_selectors:
                    try:
                        elements = self.driver.find_elements(By.XPATH, selector)
                        for element in elements:
                            if element.is_displayed() and element.is_enabled():
                                element.click()
                                number_clicked = True
                                print(f"   ✅ Number {number} clicked")
                                time.sleep(1)
                                break
                    except:
                        continue
                
                if not number_clicked:
                    print(f"   ❌ Could not click number {number}")
                    continue
                
                # Set stake
                stake_set = self.set_stake(self.stake)
                if not stake_set:
                    print(f"   ❌ Could not set stake for number {number}")
                    continue
                
                print(f"   ✅ Stake set to {self.stake} for number {number}")
            
            # Try to place all bets
            place_success = self.place_bets()
            
            if place_success:
                print("✅ Straight up bets placed successfully!")
                self.bet_count += 1
                return True
            else:
                print("❌ Failed to place straight up bets")
                return False
                
        except Exception as e:
            print(f"❌ Straight up betting test error: {e}")
            return False
    
    def test_red_black_betting(self):
        """Test red/black betting"""
        try:
            print("💰 TESTING RED/BLACK BETTING")
            
            # Test red
            print("🎯 Testing RED bet...")
            red_success = self.place_color_bet('red', self.stake)
            
            if red_success:
                print("✅ RED bet placed successfully!")
            else:
                print("❌ Failed to place RED bet")
            
            return red_success
            
        except Exception as e:
            print(f"❌ Red/Black betting test error: {e}")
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
            stake_set = self.set_stake(stake)
            if not stake_set:
                print(f"   ❌ Could not set stake")
                return False
            
            # Place bet
            place_success = self.place_bets()
            return place_success
            
        except Exception as e:
            print(f"❌ Color bet error: {e}")
            return False
    
    def set_stake(self, stake):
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
            print(f"   ❌ Stake setting error: {e}")
            return False
    
    def place_bets(self):
        """Place/confirm bets"""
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
                            print(f"   ✅ Place bet button clicked")
                            time.sleep(2)
                            return True
                except:
                    continue
            
            print("   ❌ Could not find place bet button")
            return False
            
        except Exception as e:
            print(f"   ❌ Bet placement error: {e}")
            return False
    
    def simple_betting_loop(self):
        """Simple betting loop for testing"""
        try:
            print("🎰 STARTING SIMPLE BETTING LOOP")
            
            for i in range(5):  # Test 5 rounds
                try:
                    print(f"\n🎯 ROUND {i+1}")
                    print("=" * 40)
                    
                    # Analyze interface
                    if not self.analyze_betting_interface():
                        print("❌ Betting interface not ready")
                        time.sleep(10)
                        continue
                    
                    # Test straight up betting (for multipliers)
                    if i % 2 == 0:
                        success = self.test_straight_up_betting()
                    else:
                        success = self.test_red_black_betting()
                    
                    if success:
                        print(f"✅ Round {i+1} betting successful")
                    else:
                        print(f"❌ Round {i+1} betting failed")
                    
                    # Wait for next round
                    print("⏳ Waiting 30 seconds for next round...")
                    time.sleep(30)
                    
                except Exception as e:
                    print(f"❌ Round {i+1} error: {e}")
                    time.sleep(10)
            
            print(f"🎰 BETTING LOOP COMPLETE: {self.bet_count} successful bets")
            
        except Exception as e:
            print(f"❌ Betting loop error: {e}")
    
    def command_interface(self):
        """Simple command interface"""
        while self.running:
            try:
                command = input("🎮 Command (analyze, test numbers, test red, test black, stop): ").strip().lower()
                
                if command == 'analyze':
                    self.analyze_betting_interface()
                
                elif command == 'test numbers':
                    self.test_straight_up_betting()
                
                elif command == 'test red':
                    self.test_red_black_betting()
                
                elif command == 'test black':
                    self.place_color_bet('black', self.stake)
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: analyze, test numbers, test red, test black, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_simple_bot(self):
        """Start the simple bot"""
        try:
            print("🚀 STARTING SIMPLE MEGA ROULETTE 3000 BOT")
            print("=" * 50)
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            # Manual login
            if not self.manual_login_approach():
                return False
            
            # Navigate to game
            if not self.go_to_mega_roulette_3000():
                return False
            
            self.running = True
            
            # Start betting loop
            self.simple_betting_loop()
            
            # Command interface
            self.command_interface()
            
        except Exception as e:
            print(f"❌ Simple bot start error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n🏹️ SIMPLE MEGA ROULETTE 3000 BOT STOPPED")
            print("=" * 50)
            print(f"💰 Total bets placed: {self.bet_count}")
            print(f"🎯 Thank you for testing!")
            print("=" * 50)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🎰 SIMPLE MEGA ROULETTE 3000 BOT")
    print("🎯 Focus on game access and betting")
    print("💰 Test straight up and red/black betting")
    print("🔍 Analyze betting interface")
    print("📊 Simple and direct approach")
    print("=" * 50)
    
    bot = SimpleMega3000()
    bot.start_simple_bot()

if __name__ == "__main__":
    main()
