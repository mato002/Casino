#!/usr/bin/env python3
"""
Correct Layout Betting Solution
Using CORRECT roulette layout understanding: 1-18 = even (low), 19-36 = odd (high)
"""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class CorrectLayoutBetting:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # URLs
        self.login_url = "https://www.betika.com/en-ke/login"
        self.game_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Settings
        self.stake = 50
        self.max_wait_time = 90
        
        # CORRECT Roulette layout understanding
        self.red_numbers = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
        self.black_numbers = [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]
        
        # CORRECT Layout: 1-18 = even (low), 19-36 = odd (high)
        self.low_numbers = list(range(1, 19))  # 1-18
        self.high_numbers = list(range(19, 37))  # 19-36
        
        # Layout combinations
        self.layout_patterns = {
            'low_red': [],      # RED numbers in 1-18
            'high_red': [],     # RED numbers in 19-36
            'low_black': [],    # BLACK numbers in 1-18
            'high_black': []    # BLACK numbers in 19-36
        }
        
        # Initialize layout patterns
        self.initialize_layout_patterns()
        
        print("🎯 CORRECT LAYOUT BETTING SOLUTION")
        print("📊 Using CORRECT roulette layout understanding")
        print("🔢 1-18 = even (low numbers)")
        print("🔢 19-36 = odd (high numbers)")
        print("🎯 Smart betting based on layout")
    
    def initialize_layout_patterns(self):
        """Initialize layout patterns with CORRECT understanding"""
        try:
            # RED numbers in low section (1-18)
            self.layout_patterns['low_red'] = [num for num in self.red_numbers if num in self.low_numbers]
            
            # RED numbers in high section (19-36)
            self.layout_patterns['high_red'] = [num for num in self.red_numbers if num in self.high_numbers]
            
            # BLACK numbers in low section (1-18)
            self.layout_patterns['low_black'] = [num for num in self.black_numbers if num in self.low_numbers]
            
            # BLACK numbers in high section (19-36)
            self.layout_patterns['high_black'] = [num for num in self.black_numbers if num in self.high_numbers]
            
            print(f"📊 CORRECT Layout Patterns:")
            print(f"   🔴 Low RED (1-18): {self.layout_patterns['low_red']}")
            print(f"   🔴 High RED (19-36): {self.layout_patterns['high_red']}")
            print(f"   ⚫ Low BLACK (1-18): {self.layout_patterns['low_black']}")
            print(f"   ⚫ High BLACK (19-36): {self.layout_patterns['high_black']}")
            
        except Exception as e:
            print(f"❌ Layout pattern initialization error: {e}")
    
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
            
            # Basic anti-detection
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            print("✅ Chrome setup complete")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def auto_login(self):
        """Auto login"""
        try:
            print("🔐 AUTO LOGIN")
            
            with open("betika_credentials.json", "r") as f:
                credentials = json.load(f)
            print(f"✅ Credentials loaded for: {credentials.get('username', 'Unknown')}")
            
            self.driver.get(self.login_url)
            time.sleep(3)
            
            # Fill form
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
                            time.sleep(5)
                            break
                except:
                    continue
            
            if self.check_login_status():
                print("✅ Login successful!")
                self.logged_in = True
                return True
            
            print("❌ Login failed")
            return False
            
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False
    
    def check_login_status(self):
        """Check login status"""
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
    
    def navigate_to_game(self):
        """Navigate to game"""
        try:
            print("🎯 NAVIGATING TO GAME")
            
            self.driver.get(self.game_url)
            
            for i in range(self.max_wait_time):
                time.sleep(1)
                
                if i % 10 == 0:
                    print(f"   Waiting... {i}/{self.max_wait_time} seconds")
                    
                    page_text = self.driver.page_source.lower()
                    indicators = ['mega roulette', 'roulette3000', 'pragmatic', 'bet']
                    found = [ind for ind in indicators if ind in page_text]
                    
                    if len(found) >= 3:
                        print(f"   ✅ Game loaded: {found}")
                        break
            
            return True
            
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def find_game_iframe(self):
        """Find game iframe"""
        try:
            print("📺 FINDING GAME IFRAME")
            
            iframes = self.driver.find_elements(By.XPATH, "//iframe")
            
            if not iframes:
                print("   ❌ No iframes found - using main content")
                self.game_context = 'main'
                return True
            
            print(f"   📺 Found {len(iframes)} iframe(s)")
            
            # Try each iframe
            for i, iframe in enumerate(iframes):
                try:
                    if not iframe.is_displayed():
                        continue
                    
                    self.driver.switch_to.frame(iframe)
                    time.sleep(2)
                    
                    # Check if this iframe has betting elements
                    if self.check_betting_elements():
                        print(f"   ✅ Found betting elements in iframe {i+1}")
                        self.game_context = 'iframe'
                        self.current_iframe = iframe
                        return True
                    
                    self.driver.switch_to.default_content()
                    
                except Exception as e:
                    print(f"   Iframe {i+1} error: {e}")
                    try:
                        self.driver.switch_to.default_content()
                    except:
                        pass
            
            print("   ⚠️ No suitable iframe, using main content")
            self.game_context = 'main'
            return True
                
        except Exception as e:
            print(f"❌ Iframe detection error: {e}")
            try:
                self.driver.switch_to.default_content()
            except:
                pass
            return False
    
    def check_betting_elements(self):
        """Check if betting elements exist"""
        try:
            # Look for RED, BLACK, and betting elements
            elements_to_check = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'BLACK')]",
                "//input[contains(@class, 'stake')]",
                "//button[contains(text(), 'Place Bet')]"
            ]
            
            found_count = 0
            for selector in elements_to_check:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        found_count += 1
                except:
                    continue
            
            return found_count >= 2
            
        except:
            return False
    
    def find_betting_elements(self):
        """Find actual betting elements"""
        try:
            print("🔍 FINDING BETTING ELEMENTS")
            
            elements_found = {
                'red_button': False,
                'black_button': False,
                'low_button': False,
                'high_button': False,
                'stake_input': False,
                'place_bet': False,
                'total_elements': 0,
                'working_selectors': {}
            }
            
            # Find RED button
            red_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'Red')]",
                "//button[contains(@class, 'red')]",
                "//div[contains(@class, 'red')]//button",
                "//button[contains(@data-bet='red')]"
            ]
            
            for selector in red_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['red_button'] = True
                        elements_found['total_elements'] += 1
                        elements_found['working_selectors']['red_button'] = selector
                        print(f"   ✅ RED button: {selector}")
                        break
                except:
                    continue
            
            # Find BLACK button
            black_selectors = [
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'Black')]",
                "//button[contains(@class, 'black')]",
                "//div[contains(@class, 'black')]//button",
                "//button[contains(@data-bet='black')]"
            ]
            
            for selector in black_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['black_button'] = True
                        elements_found['total_elements'] += 1
                        elements_found['working_selectors']['black_button'] = selector
                        print(f"   ✅ BLACK button: {selector}")
                        break
                except:
                    continue
            
            # Find LOW button (1-18)
            low_selectors = [
                "//button[contains(text(), 'LOW')]",
                "//button[contains(text(), 'Low')]",
                "//button[contains(text(), '1-18')]",
                "//button[contains(text(), '1-18')]",
                "//button[contains(@class, 'low')]",
                "//button[contains(@data-bet='low')]"
            ]
            
            for selector in low_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['low_button'] = True
                        elements_found['total_elements'] += 1
                        elements_found['working_selectors']['low_button'] = selector
                        print(f"   ✅ LOW button: {selector}")
                        break
                except:
                    continue
            
            # Find HIGH button (19-36)
            high_selectors = [
                "//button[contains(text(), 'HIGH')]",
                "//button[contains(text(), 'High')]",
                "//button[contains(text(), '19-36')]",
                "//button[contains(text(), '19-36')]",
                "//button[contains(@class, 'high')]",
                "//button[contains(@data-bet='high')]"
            ]
            
            for selector in high_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['high_button'] = True
                        elements_found['total_elements'] += 1
                        elements_found['working_selectors']['high_button'] = selector
                        print(f"   ✅ HIGH button: {selector}")
                        break
                except:
                    continue
            
            # Find stake input
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@placeholder, 'amount')]",
                "//input[contains(@data-type='stake')]"
            ]
            
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['stake_input'] = True
                        elements_found['total_elements'] += 1
                        elements_found['working_selectors']['stake_input'] = selector
                        print(f"   ✅ Stake input: {selector}")
                        break
                except:
                    continue
            
            # Find place bet button
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@data-action='place')]"
            ]
            
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['place_bet'] = True
                        elements_found['total_elements'] += 1
                        elements_found['working_selectors']['place_bet'] = selector
                        print(f"   ✅ Place bet button: {selector}")
                        break
                except:
                    continue
            
            print(f"\n   📊 BETTING ELEMENTS FOUND:")
            print(f"      RED button: {'✅' if elements_found['red_button'] else '❌'}")
            print(f"      BLACK button: {'✅' if elements_found['black_button'] else '❌'}")
            print(f"      LOW button (1-18): {'✅' if elements_found['low_button'] else '❌'}")
            print(f"      HIGH button (19-36): {'✅' if elements_found['high_button'] else '❌'}")
            print(f"      Stake input: {'✅' if elements_found['stake_input'] else '❌'}")
            print(f"      Place bet button: {'✅' if elements_found['place_bet'] else '❌'}")
            print(f"      Total elements: {elements_found['total_elements']}")
            print(f"      Game context: {self.game_context}")
            
            return elements_found
            
        except Exception as e:
            print(f"❌ Element finding error: {e}")
            return {'red_button': False, 'black_button': False, 'low_button': False, 'high_button': False, 'stake_input': False, 'place_bet': False, 'total_elements': 0}
    
    def wait_for_betting_phase(self):
        """Wait for betting phase"""
        try:
            print("⏳ WAITING FOR BETTING PHASE")
            
            for i in range(60):
                time.sleep(1)
                
                # Check for betting indicators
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
                
                # Check for result phase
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
                    if i % 10 == 0:
                        print(f"⏸️ Result phase, waiting... {i+1}/60")
                else:
                    if i % 15 == 0:
                        print(f"❓ Unknown phase, monitoring... {i+1}/60")
            
            print("⏱️ Betting phase wait timeout")
            return False
            
        except Exception as e:
            print(f"❌ Betting phase wait error: {e}")
            return False
    
    def smart_layout_betting(self, elements):
        """Smart betting based on correct layout understanding"""
        try:
            print("🎯 SMART LAYOUT BETTING")
            
            # Determine best betting strategy based on available elements
            if elements['low_button'] and elements['high_button']:
                # We have LOW/HIGH buttons - use layout strategy
                return self.bet_low_high_strategy(elements)
            elif elements['red_button'] and elements['black_button']:
                # We have RED/BLACK buttons - use color strategy
                return self.bet_color_strategy(elements)
            else:
                print("❌ Insufficient betting options")
                return False
                
        except Exception as e:
            print(f"❌ Smart layout betting error: {e}")
            return False
    
    def bet_low_high_strategy(self, elements):
        """Bet using LOW/HIGH strategy"""
        try:
            print("📊 Using LOW/HIGH strategy (1-18 vs 19-36)")
            
            # Alternate between LOW and HIGH
            import random
            bet_low = random.choice([True, False])
            
            if bet_low:
                print("🎯 Betting on LOW (1-18)")
                success = self.place_low_bet(elements)
            else:
                print("🎯 Betting on HIGH (19-36)")
                success = self.place_high_bet(elements)
            
            return success
            
        except Exception as e:
            print(f"❌ LOW/HIGH strategy error: {e}")
            return False
    
    def bet_color_strategy(self, elements):
        """Bet using color strategy"""
        try:
            print("🎨 Using color strategy")
            
            # Alternate between RED and BLACK
            import random
            bet_red = random.choice([True, False])
            
            if bet_red:
                print("🎯 Betting on RED")
                success = self.place_red_bet(elements)
            else:
                print("🎯 Betting on BLACK")
                success = self.place_black_bet(elements)
            
            return success
            
        except Exception as e:
            print(f"❌ Color strategy error: {e}")
            return False
    
    def place_low_bet(self, elements):
        """Place LOW bet (1-18)"""
        try:
            if 'low_button' not in elements['working_selectors']:
                print("   ❌ No LOW button selector available")
                return False
            
            selector = elements['working_selectors']['low_button']
            
            try:
                elems = self.driver.find_elements(By.XPATH, selector)
                clicked = False
                for elem in elems:
                    if elem.is_displayed() and elem.is_enabled():
                        elem.click()
                        clicked = True
                        print("   ✅ LOW button clicked")
                        time.sleep(1)
                        break
                
                if not clicked:
                    print("   ❌ Could not click LOW button")
                    return False
            except:
                print("   ❌ LOW button click error")
                return False
            
            # Set stake
            if not self.set_stake(elements):
                return False
            
            # Place bet
            if not self.place_bet(elements):
                return False
            
            print("✅ LOW bet placed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ LOW bet error: {e}")
            return False
    
    def place_high_bet(self, elements):
        """Place HIGH bet (19-36)"""
        try:
            if 'high_button' not in elements['working_selectors']:
                print("   ❌ No HIGH button selector available")
                return False
            
            selector = elements['working_selectors']['high_button']
            
            try:
                elems = self.driver.find_elements(By.XPATH, selector)
                clicked = False
                for elem in elems:
                    if elem.is_displayed() and elem.is_enabled():
                        elem.click()
                        clicked = True
                        print("   ✅ HIGH button clicked")
                        time.sleep(1)
                        break
                
                if not clicked:
                    print("   ❌ Could not click HIGH button")
                    return False
            except:
                print("   ❌ HIGH button click error")
                return False
            
            # Set stake
            if not self.set_stake(elements):
                return False
            
            # Place bet
            if not self.place_bet(elements):
                return False
            
            print("✅ HIGH bet placed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ HIGH bet error: {e}")
            return False
    
    def place_red_bet(self, elements):
        """Place RED bet"""
        try:
            if 'red_button' not in elements['working_selectors']:
                print("   ❌ No RED button selector available")
                return False
            
            selector = elements['working_selectors']['red_button']
            
            try:
                elems = self.driver.find_elements(By.XPATH, selector)
                clicked = False
                for elem in elems:
                    if elem.is_displayed() and elem.is_enabled():
                        elem.click()
                        clicked = True
                        print("   ✅ RED button clicked")
                        time.sleep(1)
                        break
                
                if not clicked:
                    print("   ❌ Could not click RED button")
                    return False
            except:
                print("   ❌ RED button click error")
                return False
            
            # Set stake
            if not self.set_stake(elements):
                return False
            
            # Place bet
            if not self.place_bet(elements):
                return False
            
            print("✅ RED bet placed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ RED bet error: {e}")
            return False
    
    def place_black_bet(self, elements):
        """Place BLACK bet"""
        try:
            if 'black_button' not in elements['working_selectors']:
                print("   ❌ No BLACK button selector available")
                return False
            
            selector = elements['working_selectors']['black_button']
            
            try:
                elems = self.driver.find_elements(By.XPATH, selector)
                clicked = False
                for elem in elems:
                    if elem.is_displayed() and elem.is_enabled():
                        elem.click()
                        clicked = True
                        print("   ✅ BLACK button clicked")
                        time.sleep(1)
                        break
                
                if not clicked:
                    print("   ❌ Could not click BLACK button")
                    return False
            except:
                print("   ❌ BLACK button click error")
                return False
            
            # Set stake
            if not self.set_stake(elements):
                return False
            
            # Place bet
            if not self.place_bet(elements):
                return False
            
            print("✅ BLACK bet placed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ BLACK bet error: {e}")
            return False
    
    def set_stake(self, elements):
        """Set stake amount"""
        try:
            if 'stake_input' not in elements['working_selectors']:
                print("   ❌ No stake input selector available")
                return False
            
            selector = elements['working_selectors']['stake_input']
            
            try:
                elems = self.driver.find_elements(By.XPATH, selector)
                stake_set = False
                for elem in elems:
                    if elem.is_displayed() and elem.is_enabled():
                        elem.clear()
                        elem.send_keys(str(self.stake))
                        stake_set = True
                        print(f"   ✅ Stake set to {self.stake}")
                        time.sleep(1)
                        break
                
                if not stake_set:
                    print("   ❌ Could not set stake")
                    return False
            except:
                print("   ❌ Stake setting error")
                return False
            
            return True
            
        except Exception as e:
            print(f"❌ Stake setting error: {e}")
            return False
    
    def place_bet(self, elements):
        """Place/confirm bet"""
        try:
            if 'place_bet' not in elements['working_selectors']:
                print("   ❌ No place bet selector available")
                return False
            
            selector = elements['working_selectors']['place_bet']
            
            try:
                elems = self.driver.find_elements(By.XPATH, selector)
                bet_placed = False
                for elem in elems:
                    if elem.is_displayed() and elem.is_enabled():
                        elem.click()
                        bet_placed = True
                        print("   ✅ Bet placed")
                        time.sleep(2)
                        break
                
                if not bet_placed:
                    print("   ❌ Could not place bet")
                    return False
            except:
                print("   ❌ Bet placement error")
                return False
            
            return True
            
        except Exception as e:
            print(f"❌ Bet placement error: {e}")
            return False
    
    def smart_betting_loop(self):
        """Smart betting loop"""
        try:
            print("🎰 SMART BETTING LOOP")
            print("Using CORRECT layout understanding: 1-18=even, 19-36=odd")
            print("Press Ctrl+C to stop")
            
            bet_count = 0
            
            while self.running:
                try:
                    # Wait for betting phase
                    if not self.wait_for_betting_phase():
                        print("⚠️ Could not detect betting phase, trying anyway...")
                    
                    # Find betting elements
                    elements = self.find_betting_elements()
                    
                    if elements['total_elements'] < 3:
                        print("❌ Insufficient betting elements, waiting...")
                        time.sleep(10)
                        continue
                    
                    # Smart betting based on layout
                    success = self.smart_layout_betting(elements)
                    
                    if success:
                        bet_count += 1
                        print(f"✅ Smart bet #{bet_count} placed successfully")
                    else:
                        print("❌ Smart bet failed")
                    
                    # Wait for next round
                    print("⏳ Waiting for next round...")
                    time.sleep(30)
                    
                except KeyboardInterrupt:
                    break
                except Exception as e:
                    print(f"❌ Smart betting loop error: {e}")
                    time.sleep(10)
            
            print(f"🎰 Smart betting loop complete. Total bets: {bet_count}")
            
        except Exception as e:
            print(f"❌ Smart betting loop error: {e}")
    
    def run_correct_layout_betting(self):
        """Run correct layout betting solution"""
        try:
            print("🚀 STARTING CORRECT LAYOUT BETTING SOLUTION")
            print("=" * 60)
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            self.running = True
            
            # Execute sequence
            sequence = [
                ("Auto Login", self.auto_login),
                ("Navigate to Game", self.navigate_to_game),
                ("Find Game Iframe", self.find_game_iframe),
                ("Find Betting Elements", self.find_betting_elements),
                ("Smart Betting Loop", self.smart_betting_loop)
            ]
            
            for step_name, step_function in sequence:
                print(f"\n🔄 {step_name}")
                print("-" * 30)
                
                try:
                    success = step_function()
                    print(f"{'✅' if success else '❌'} {step_name}: {'Success' if success else 'Failed'}")
                    
                    if step_name == "Find Betting Elements" and not success:
                        print("⚠️ Could not find betting elements, stopping...")
                        break
                        
                except Exception as e:
                    print(f"❌ {step_name} Error: {e}")
                    if step_name in ["Auto Login", "Navigate to Game"]:
                        break
                
                time.sleep(2)
            
        except Exception as e:
            print(f"❌ Correct layout betting error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the correct layout betting solution"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n🏹️ CORRECT LAYOUT BETTING SOLUTION STOPPED")
            print("=" * 60)
            print("📊 Using CORRECT roulette layout understanding")
            print("🔢 1-18 = even (low numbers)")
            print("🔢 19-36 = odd (high numbers)")
            print("🎯 Smart betting based on layout")
            print("=" * 60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🎯 CORRECT LAYOUT BETTING SOLUTION")
    print("📊 Using CORRECT roulette layout understanding")
    print("🔢 1-18 = even (low numbers)")
    print("🔢 19-36 = odd (high numbers)")
    print("🎯 Smart betting based on layout")
    print("=" * 60)
    
    bot = CorrectLayoutBetting()
    bot.run_correct_layout_betting()

if __name__ == "__main__":
    main()
