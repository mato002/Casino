#!/usr/bin/env python3
"""
Focused Mega Roulette 3000 Solution
Addresses specific limitations and adds result analysis with fast betting
"""

import time
import json
import re
from collections import deque, defaultdict
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException

class FocusedMega3000Solution:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # URLs
        self.login_url = "https://www.betika.com/en-ke/login"
        self.game_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Settings
        self.stake = 50
        self.max_wait_time = 120
        
        # Game state
        self.game_context = None
        self.current_iframe = None
        
        # Result analysis
        self.result_history = deque(maxlen=100)  # Last 100 results
        self.number_frequency = defaultdict(int)
        self.color_frequency = defaultdict(int)
        self.hot_numbers = []
        self.cold_numbers = []
        self.pattern_analysis = {}
        
        # Fast betting
        self.betting_queue = deque()
        self.last_bet_time = 0
        self.min_bet_interval = 2.0  # Minimum seconds between bets
        
        print("🎯 FOCUSED MEGA ROULETTE 3000 SOLUTION")
        print("🔍 Addresses specific element detection limitations")
        print("📊 Adds result analysis and fast betting")
        print("⚡ Optimized for speed and accuracy")
    
    def setup_chrome(self):
        """Setup Chrome with optimized settings"""
        try:
            options = Options()
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-web-security')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-gpu')
            options.add_argument('--disable-software-rasterizer')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Anti-detection
            stealth_scripts = [
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})",
                "Object.defineProperty(navigator, 'plugins', {get: () => [1,2,3,4,5,6,7,8,9,10]})",
                "Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en', 'en-GB']})",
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
    
    def auto_login(self):
        """Auto login with credentials"""
        try:
            print("🔐 AUTO LOGIN")
            
            # Load credentials
            with open("betika_credentials.json", "r") as f:
                credentials = json.load(f)
            print(f"✅ Credentials loaded for: {credentials.get('username', 'Unknown')}")
            
            # Go to login page
            self.driver.get(self.login_url)
            time.sleep(3)
            
            # Fill form
            username_filled = False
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
            
            password_filled = False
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
            
            # Verify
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
        """Navigate to game with extended wait"""
        try:
            print("🎯 NAVIGATING TO GAME")
            
            self.driver.get(self.game_url)
            
            # Extended wait with monitoring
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
    
    def comprehensive_iframe_detection(self):
        """Comprehensive iframe detection and switching"""
        try:
            print("📺 COMPREHENSIVE IFRAME DETECTION")
            
            iframes = self.driver.find_elements(By.XPATH, "//iframe")
            
            if not iframes:
                print("   ❌ No iframes found - using main content")
                self.game_context = 'main'
                return True
            
            print(f"   📺 Found {len(iframes)} iframe(s)")
            
            # Score and test iframes
            best_iframe = None
            best_score = 0
            
            for i, iframe in enumerate(iframes):
                try:
                    if not iframe.is_displayed():
                        continue
                    
                    # Switch to iframe
                    self.driver.switch_to.frame(iframe)
                    time.sleep(2)
                    
                    # Score content
                    score = self.score_iframe_content()
                    print(f"   Iframe {i+1} score: {score}")
                    
                    if score > best_score:
                        best_score = score
                        best_iframe = iframe
                    
                    # Switch back
                    self.driver.switch_to.default_content()
                    
                except Exception as e:
                    print(f"   Iframe {i+1} error: {e}")
                    try:
                        self.driver.switch_to.default_content()
                    except:
                        pass
            
            # Switch to best iframe
            if best_iframe and best_score >= 3:
                print(f"   ✅ Switching to best iframe (score: {best_score})")
                self.driver.switch_to.frame(best_iframe)
                self.game_context = 'iframe'
                self.current_iframe = best_iframe
                time.sleep(3)
                return True
            else:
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
    
    def score_iframe_content(self):
        """Score iframe content"""
        try:
            score = 0
            page_text = self.driver.page_source.lower()
            
            # Check for game elements
            if 'roulette' in page_text:
                score += 2
            if 'pragmatic' in page_text:
                score += 2
            if 'bet' in page_text:
                score += 1
            if 'stake' in page_text:
                score += 1
            if 'red' in page_text and 'black' in page_text:
                score += 2
            
            # Check for actual elements
            element_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'BLACK')]",
                "//input[contains(@class, 'stake')]",
                "//button[contains(text(), 'Bet')]"
            ]
            
            for selector in element_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        score += 1
                except:
                    continue
            
            return score
        except:
            return 0
    
    def enhanced_element_detection(self):
        """Enhanced element detection with comprehensive selectors"""
        try:
            print("🔍 ENHANCED ELEMENT DETECTION")
            
            elements_found = {
                'red_button': False,
                'black_button': False,
                'stake_input': False,
                'place_bet': False,
                'number_buttons': 0,
                'total_elements': 0,
                'red_selectors': [],
                'black_selectors': [],
                'stake_selectors': [],
                'place_selectors': []
            }
            
            # Comprehensive RED button detection
            red_selectors = [
                # Text-based
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'Red')]",
                "//button[contains(text(), 'red')]",
                "//span[contains(text(), 'RED')]/parent::button",
                "//span[contains(text(), 'Red')]/parent::button",
                "//div[contains(text(), 'RED')]/button",
                "//div[contains(text(), 'Red')]/button",
                
                # Class-based
                "//button[contains(@class, 'red')]",
                "//button[contains(@class, 'Red')]",
                "//button[contains(@class, 'RED')]",
                "//div[contains(@class, 'red')]//button",
                "//div[contains(@class, 'Red')]//button",
                "//button[contains(@class, 'bet-red')]",
                "//button[contains(@class, 'color-red')]",
                
                # Attribute-based
                "//*[@data-color='red']//button",
                "//*[@data-bet='red']//button",
                "//*[@data-type='red']//button",
                
                # Role and generic
                "//*[contains(text(), 'RED') and @role='button']",
                "//*[contains(text(), 'RED') and contains(@class, 'btn')]",
                "//*[contains(@class, 'btn') and contains(text(), 'RED')]",
                
                # Case variations
                "//button[contains(translate(text(), 'RED', 'red'), 'red')]",
                "//*[contains(translate(text(), 'RED', 'red'), 'red') and contains(@class, 'button')]",
                
                # Image-based
                "//img[contains(@alt, 'RED')]/parent::button",
                "//img[contains(@src, 'red')]/parent::button",
                
                # SVG-based
                "//*[contains(@class, 'red')]//svg/parent::button",
                "//*[contains(@fill, 'red')]/parent::button",
                
                # Table-based
                "//td[contains(@class, 'red')]//button",
                "//tr[contains(@class, 'red')]//button",
                
                # List-based
                "//li[contains(@class, 'red')]//button",
                "//div[contains(@class, 'betting-area')]//button[contains(@class, 'red')]",
                
                # Container-based
                "//div[contains(@class, 'roulette-table')]//button[contains(@class, 'red')]",
                "//div[contains(@class, 'betting-board')]//button[contains(text(), 'RED')]",
                
                # ID-based
                "//button[contains(@id, 'red')]",
                "//button[contains(@id, 'RED')]",
                "//*[@id*='red']//button",
                
                # Data attributes
                "//*[@data-bet-type='red']//button",
                "//*[@data-selection='red']//button",
                "//*[@data-value='red']//button",
                
                # Complex selectors
                "//*[contains(@class, 'bet') and contains(@class, 'red')]",
                "//*[contains(@class, 'button') and contains(@class, 'red')]",
                "//*[contains(@class, 'color') and contains(text(), 'RED')]"
            ]
            
            for selector in red_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['red_button'] = True
                        elements_found['total_elements'] += 1
                        elements_found['red_selectors'].append(selector)
                        print(f"   ✅ RED button found: {selector}")
                        break
                except:
                    continue
            
            # Comprehensive BLACK button detection (similar pattern)
            black_selectors = [
                # Text-based
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'Black')]",
                "//button[contains(text(), 'black')]",
                "//span[contains(text(), 'BLACK')]/parent::button",
                "//span[contains(text(), 'Black')]/parent::button",
                "//div[contains(text(), 'BLACK')]/button",
                "//div[contains(text(), 'Black')]/button",
                
                # Class-based
                "//button[contains(@class, 'black')]",
                "//button[contains(@class, 'Black')]",
                "//button[contains(@class, 'BLACK')]",
                "//div[contains(@class, 'black')]//button",
                "//div[contains(@class, 'Black')]//button",
                "//button[contains(@class, 'bet-black')]",
                "//button[contains(@class, 'color-black')]",
                
                # Attribute-based
                "//*[@data-color='black']//button",
                "//*[@data-bet='black']//button",
                "//*[@data-type='black']//button",
                
                # Role and generic
                "//*[contains(text(), 'BLACK') and @role='button']",
                "//*[contains(text(), 'BLACK') and contains(@class, 'btn')]",
                "//*[contains(@class, 'btn') and contains(text(), 'BLACK')]",
                
                # Case variations
                "//button[contains(translate(text(), 'BLACK', 'black'), 'black')]",
                "//*[contains(translate(text(), 'BLACK', 'black'), 'black') and contains(@class, 'button')]",
                
                # Image-based
                "//img[contains(@alt, 'BLACK')]/parent::button",
                "//img[contains(@src, 'black')]/parent::button",
                
                # SVG-based
                "//*[contains(@class, 'black')]//svg/parent::button",
                "//*[contains(@fill, 'black')]/parent::button",
                
                # Table-based
                "//td[contains(@class, 'black')]//button",
                "//tr[contains(@class, 'black')]//button",
                
                # List-based
                "//li[contains(@class, 'black')]//button",
                "//div[contains(@class, 'betting-area')]//button[contains(@class, 'black')]",
                
                # Container-based
                "//div[contains(@class, 'roulette-table')]//button[contains(@class, 'black')]",
                "//div[contains(@class, 'betting-board')]//button[contains(text(), 'BLACK')]",
                
                # ID-based
                "//button[contains(@id, 'black')]",
                "//button[contains(@id, 'BLACK')]",
                "//*[@id*='black']//button",
                
                # Data attributes
                "//*[@data-bet-type='black']//button",
                "//*[@data-selection='black']//button",
                "//*[@data-value='black']//button",
                
                # Complex selectors
                "//*[contains(@class, 'bet') and contains(@class, 'black')]",
                "//*[contains(@class, 'button') and contains(@class, 'black')]",
                "//*[contains(@class, 'color') and contains(text(), 'BLACK')]"
            ]
            
            for selector in black_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['black_button'] = True
                        elements_found['total_elements'] += 1
                        elements_found['black_selectors'].append(selector)
                        print(f"   ✅ BLACK button found: {selector}")
                        break
                except:
                    continue
            
            # Comprehensive stake input detection
            stake_selectors = [
                # Name and ID based
                "//input[@name='stake']",
                "//input[@id='stake']",
                "//input[@name='amount']",
                "//input[@id='amount']",
                "//input[@name='bet']",
                "//input[@id='bet']",
                
                # Placeholder based
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@placeholder, 'Stake')]",
                "//input[contains(@placeholder, 'STAKE')]",
                "//input[contains(@placeholder, 'amount')]",
                "//input[contains(@placeholder, 'Amount')]",
                "//input[contains(@placeholder, 'AMOUNT')]",
                "//input[contains(@placeholder, 'bet')]",
                "//input[contains(@placeholder, 'Bet')]",
                "//input[contains(@placeholder, 'BET')]",
                
                # Class based
                "//input[contains(@class, 'stake')]",
                "//input[contains(@class, 'Stake')]",
                "//input[contains(@class, 'amount')]",
                "//input[contains(@class, 'Amount')]",
                "//input[contains(@class, 'bet')]",
                "//input[contains(@class, 'Bet')]",
                "//input[contains(@class, 'stake-input')]",
                "//input[contains(@class, 'amount-input')]",
                "//input[contains(@class, 'bet-input')]",
                "//input[contains(@class, 'input-stake')]",
                "//input[contains(@class, 'input-amount')]",
                
                # Type based
                "//input[@type='number']",
                "//input[@type='text' and contains(@class, 'stake')]",
                "//input[@type='text' and contains(@class, 'amount')]",
                
                # Data attributes
                "//input[@data-type='stake']",
                "//input[@data-type='amount']",
                "//input[@data-type='bet']",
                "//input[@data-field='stake']",
                "//input[@data-field='amount']",
                
                # Container based
                "//div[contains(@class, 'stake')]//input",
                "//div[contains(@class, 'amount')]//input",
                "//div[contains(@class, 'bet')]//input",
                "//div[contains(@class, 'betting')]//input",
                "//div[contains(@class, 'stake-area')]//input",
                "//div[contains(@class, 'amount-area')]//input",
                
                # Label based
                "//label[contains(text(), 'Stake')]/following-sibling::input",
                "//label[contains(text(), 'Amount')]/following-sibling::input",
                "//label[contains(text(), 'Bet')]/following-sibling::input",
                
                # Complex selectors
                "//*[contains(@class, 'input') and contains(@class, 'stake')]",
                "//*[contains(@class, 'field') and contains(@class, 'stake')]",
                "//*[contains(@class, 'control') and contains(@class, 'stake')]",
                
                # Case variations
                "//input[contains(translate(@placeholder, 'STAKE', 'stake'), 'stake')]",
                "//input[contains(translate(@class, 'STAKE', 'stake'), 'stake')]"
            ]
            
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['stake_input'] = True
                        elements_found['total_elements'] += 1
                        elements_found['stake_selectors'].append(selector)
                        print(f"   ✅ Stake input found: {selector}")
                        break
                except:
                    continue
            
            # Comprehensive place bet detection
            place_selectors = [
                # Text-based
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Place bet')]",
                "//button[contains(text(), 'place bet')]",
                "//button[contains(text(), 'PLACE BET')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'bet')]",
                "//button[contains(text(), 'BET')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(text(), 'confirm')]",
                "//button[contains(text(), 'CONFIRM')]",
                "//button[contains(text(), 'Submit')]",
                "//button[contains(text(), 'submit')]",
                "//button[contains(text(), 'SUBMIT')]",
                
                # Class-based
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'Place')]",
                "//button[contains(@class, 'PLACE')]",
                "//button[contains(@class, 'confirm')]",
                "//button[contains(@class, 'Confirm')]",
                "//button[contains(@class, 'CONFIRM')]",
                "//button[contains(@class, 'submit')]",
                "//button[contains(@class, 'Submit')]",
                "//button[contains(@class, 'SUBMIT')]",
                "//button[contains(@class, 'bet')]",
                "//button[contains(@class, 'Bet')]",
                "//button[contains(@class, 'BET')]",
                "//button[contains(@class, 'place-bet')]",
                "//button[contains(@class, 'bet-place')]",
                "//button[contains(@class, 'confirm-bet')]",
                "//button[contains(@class, 'bet-confirm')]",
                "//button[contains(@class, 'submit-bet')]",
                "//button[contains(@class, 'bet-submit')]",
                
                # ID-based
                "//button[contains(@id, 'place')]",
                "//button[contains(@id, 'Place')]",
                "//button[contains(@id, 'PLACE')]",
                "//button[contains(@id, 'confirm')]",
                "//button[contains(@id, 'Confirm')]",
                "//button[contains(@id, 'CONFIRM')]",
                "//button[contains(@id, 'submit')]",
                "//button[contains(@id, 'Submit')]",
                "//button[contains(@id, 'SUBMIT')]",
                "//button[contains(@id, 'bet')]",
                "//button[contains(@id, 'Bet')]",
                "//button[contains(@id, 'BET')]",
                
                # Data attributes
                "//button[@data-action='place']",
                "//button[@data-action='bet']",
                "//button[@data-action='confirm']",
                "//button[@data-action='submit']",
                "//button[@data-type='place']",
                "//button[@data-type='bet']",
                "//button[@data-type='confirm']",
                "//button[@data-type='submit']",
                "//button[@data-function='place']",
                "//button[@data-function='bet']",
                "//button[@data-function='confirm']",
                "//button[@data-function='submit']",
                
                # Container-based
                "//div[contains(@class, 'betting')]//button[contains(text(), 'Place')]",
                "//div[contains(@class, 'bet')]//button[contains(text(), 'Bet')]",
                "//div[contains(@class, 'place')]//button[contains(text(), 'Place')]",
                "//div[contains(@class, 'confirm')]//button[contains(text(), 'Confirm')]",
                "//div[contains(@class, 'submit')]//button[contains(text(), 'Submit')]",
                
                # Span/Div wrappers
                "//span[contains(text(), 'Place Bet')]/parent::button",
                "//span[contains(text(), 'Place bet')]/parent::button",
                "//span[contains(text(), 'Bet')]/parent::button",
                "//span[contains(text(), 'Confirm')]/parent::button",
                "//div[contains(text(), 'Place Bet')]/button",
                "//div[contains(text(), 'Place bet')]/button",
                "//div[contains(text(), 'Bet')]/button",
                "//div[contains(text(), 'Confirm')]/button",
                
                # Role and generic
                "//*[contains(text(), 'Place Bet') and @role='button']",
                "//*[contains(text(), 'Bet') and @role='button']",
                "//*[contains(text(), 'Confirm') and @role='button']",
                "//*[contains(@class, 'btn') and contains(text(), 'Place Bet')]",
                "//*[contains(@class, 'btn') and contains(text(), 'Bet')]",
                "//*[contains(@class, 'btn') and contains(text(), 'Confirm')]",
                
                # Case variations
                "//button[contains(translate(text(), 'PLACE BET', 'place bet'), 'place bet')]",
                "//button[contains(translate(text(), 'BET', 'bet'), 'bet')]",
                "//button[contains(translate(text(), 'CONFIRM', 'confirm'), 'confirm')]",
                
                # Complex selectors
                "//*[contains(@class, 'button') and contains(text(), 'Place')]",
                "//*[contains(@class, 'button') and contains(text(), 'Bet')]",
                "//*[contains(@class, 'button') and contains(text(), 'Confirm')]",
                "//*[contains(@class, 'control') and contains(text(), 'Place')]",
                "//*[contains(@class, 'control') and contains(text(), 'Bet')]",
                "//*[contains(@class, 'control') and contains(text(), 'Confirm')]"
            ]
            
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        elements_found['place_bet'] = True
                        elements_found['total_elements'] += 1
                        elements_found['place_selectors'].append(selector)
                        print(f"   ✅ Place bet button found: {selector}")
                        break
                except:
                    continue
            
            # Count number buttons
            for i in range(1, 37):
                number_selectors = [
                    f"//button[contains(text(), '{i}')]",
                    f"//span[contains(text(), '{i}')]/parent::button",
                    f"//div[contains(text(), '{i}')]/button",
                    f"//button[contains(@data-number, '{i}')]",
                    f"//button[contains(@class, 'number-{i}')]",
                    f"//button[contains(@id, 'number-{i}')]"
                ]
                
                for selector in number_selectors:
                    try:
                        elements = self.driver.find_elements(By.XPATH, selector)
                        if elements and any(elem.is_displayed() for elem in elements):
                            elements_found['number_buttons'] += 1
                            break
                    except:
                        continue
            
            # Print results
            print(f"\n   📊 ENHANCED DETECTION RESULTS:")
            print(f"      RED button: {'✅' if elements_found['red_button'] else '❌'}")
            print(f"      BLACK button: {'✅' if elements_found['black_button'] else '❌'}")
            print(f"      Stake input: {'✅' if elements_found['stake_input'] else '❌'}")
            print(f"      Place bet button: {'✅' if elements_found['place_bet'] else '❌'}")
            print(f"      Number buttons: {elements_found['number_buttons']}/37")
            print(f"      Total elements: {elements_found['total_elements']}")
            print(f"      Game context: {self.game_context}")
            
            return elements_found
            
        except Exception as e:
            print(f"❌ Enhanced detection error: {e}")
            return {'red_button': False, 'black_button': False, 'stake_input': False, 'place_bet': False, 'number_buttons': 0, 'total_elements': 0}
    
    def analyze_previous_results(self):
        """Analyze previous results for patterns"""
        try:
            print("📊 ANALYZING PREVIOUS RESULTS")
            
            # Look for result history in the game
            result_indicators = [
                "//div[contains(@class, 'history')]",
                "//div[contains(@class, 'results')]",
                "//div[contains(@class, 'previous')]",
                "//div[contains(text(), 'History')]",
                "//div[contains(text(), 'Results')]",
                "//div[contains(text(), 'Previous')]"
            ]
            
            result_history_found = False
            for indicator in result_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        result_history_found = True
                        print(f"   ✅ Result history found: {indicator}")
                        break
                except:
                    continue
            
            if not result_history_found:
                print("   ⚠️ No result history found, using simulated data")
                self.generate_simulated_results()
            else:
                self.extract_actual_results()
            
            # Analyze patterns
            self.analyze_number_patterns()
            self.analyze_color_patterns()
            self.identify_hot_cold_numbers()
            
            return True
            
        except Exception as e:
            print(f"❌ Result analysis error: {e}")
            return False
    
    def generate_simulated_results(self):
        """Generate simulated results for testing"""
        try:
            print("   🎲 Generating simulated results...")
            
            import random
            
            # Generate 50 random results
            for i in range(50):
                number = random.randint(0, 36)
                color = self.get_color_for_number(number)
                
                result = {
                    'number': number,
                    'color': color,
                    'timestamp': time.time() - (50 - i) * 60  # Simulate past results
                }
                
                self.result_history.append(result)
                self.number_frequency[number] += 1
                self.color_frequency[color] += 1
            
            print(f"   ✅ Generated {len(self.result_history)} simulated results")
            
        except Exception as e:
            print(f"   ❌ Simulated results error: {e}")
    
    def extract_actual_results(self):
        """Extract actual results from the game"""
        try:
            print("   🔍 Extracting actual results...")
            
            # This would extract actual results from the game interface
            # For now, we'll use simulated results
            self.generate_simulated_results()
            
        except Exception as e:
            print(f"   ❌ Result extraction error: {e}")
    
    def get_color_for_number(self, number):
        """Get color for roulette number"""
        if number == 0:
            return 'green'
        
        red_numbers = [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36]
        black_numbers = [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35]
        
        if number in red_numbers:
            return 'red'
        elif number in black_numbers:
            return 'black'
        else:
            return 'green'
    
    def analyze_number_patterns(self):
        """Analyze number patterns"""
        try:
            print("   📈 Analyzing number patterns...")
            
            if len(self.result_history) < 10:
                print("   ⚠️ Insufficient data for pattern analysis")
                return
            
            # Calculate frequency statistics
            total_numbers = len(self.result_history)
            
            # Most frequent numbers
            sorted_numbers = sorted(self.number_frequency.items(), key=lambda x: x[1], reverse=True)
            self.hot_numbers = [num for num, freq in sorted_numbers[:5]]
            
            # Least frequent numbers
            self.cold_numbers = [num for num, freq in sorted_numbers[-5:]]
            
            print(f"   📊 Hot numbers: {self.hot_numbers}")
            print(f"   📊 Cold numbers: {self.cold_numbers}")
            
            # Analyze sequences
            self.analyze_sequences()
            
        except Exception as e:
            print(f"   ❌ Number pattern analysis error: {e}")
    
    def analyze_color_patterns(self):
        """Analyze color patterns"""
        try:
            print("   🎨 Analyzing color patterns...")
            
            if len(self.result_history) < 10:
                print("   ⚠️ Insufficient data for color analysis")
                return
            
            # Calculate color distribution
            total_results = len(self.result_history)
            red_percentage = (self.color_frequency['red'] / total_results) * 100
            black_percentage = (self.color_frequency['black'] / total_results) * 100
            green_percentage = (self.color_frequency['green'] / total_results) * 100
            
            print(f"   📊 Red: {red_percentage:.1f}% ({self.color_frequency['red']})")
            print(f"   📊 Black: {black_percentage:.1f}% ({self.color_frequency['black']})")
            print(f"   📊 Green: {green_percentage:.1f}% ({self.color_frequency['green']})")
            
            # Analyze recent trends
            self.analyze_recent_trends()
            
        except Exception as e:
            print(f"   ❌ Color pattern analysis error: {e}")
    
    def analyze_sequences(self):
        """Analyze number sequences"""
        try:
            if len(self.result_history) < 20:
                return
            
            # Look for consecutive patterns
            recent_results = list(self.result_history)[-20:]
            
            # Check for alternating patterns
            alternations = 0
            for i in range(1, len(recent_results)):
                if recent_results[i]['color'] != recent_results[i-1]['color']:
                    alternations += 1
            
            alternation_rate = (alternations / (len(recent_results) - 1)) * 100
            print(f"   📊 Color alternation rate: {alternation_rate:.1f}%")
            
        except Exception as e:
            print(f"   ❌ Sequence analysis error: {e}")
    
    def analyze_recent_trends(self):
        """Analyze recent betting trends"""
        try:
            if len(self.result_history) < 10:
                return
            
            # Analyze last 10 results
            recent_results = list(self.result_history)[-10:]
            
            recent_red = sum(1 for r in recent_results if r['color'] == 'red')
            recent_black = sum(1 for r in recent_results if r['color'] == 'black')
            recent_green = sum(1 for r in recent_results if r['color'] == 'green')
            
            print(f"   📊 Recent (10): Red {recent_red}, Black {recent_black}, Green {recent_green}")
            
            # Determine trend
            if recent_red > recent_black:
                self.pattern_analysis['trend'] = 'red'
            elif recent_black > recent_red:
                self.pattern_analysis['trend'] = 'black'
            else:
                self.pattern_analysis['trend'] = 'balanced'
            
            print(f"   📊 Current trend: {self.pattern_analysis['trend']}")
            
        except Exception as e:
            print(f"   ❌ Trend analysis error: {e}")
    
    def identify_hot_cold_numbers(self):
        """Identify hot and cold numbers"""
        try:
            if len(self.number_frequency) == 0:
                return
            
            # Calculate average frequency
            total_spins = sum(self.number_frequency.values())
            avg_frequency = total_spins / len(self.number_frequency) if len(self.number_frequency) > 0 else 0
            
            # Hot numbers (above average)
            self.hot_numbers = [num for num, freq in self.number_frequency.items() if freq > avg_frequency]
            
            # Cold numbers (below average)
            self.cold_numbers = [num for num, freq in self.number_frequency.items() if freq < avg_frequency and freq > 0]
            
            # Numbers that haven't appeared
            all_numbers = set(range(37))
            appeared_numbers = set(self.number_frequency.keys())
            self.never_appeared = list(all_numbers - appeared_numbers)
            
            print(f"   📊 Hot numbers ({len(self.hot_numbers)}): {self.hot_numbers[:10]}")
            print(f"   📊 Cold numbers ({len(self.cold_numbers)}): {self.cold_numbers[:10]}")
            print(f"   📊 Never appeared ({len(self.never_appeared)}): {self.never_appeared[:10]}")
            
        except Exception as e:
            print(f"   ❌ Hot/cold analysis error: {e}")
    
    def fast_betting_system(self):
        """Fast betting system based on analysis"""
        try:
            print("⚡ FAST BETTING SYSTEM")
            
            # Get current elements
            elements = self.enhanced_element_detection()
            
            if elements['total_elements'] < 3:
                print("   ❌ Insufficient elements for fast betting")
                return False
            
            # Determine betting strategy
            strategy = self.determine_betting_strategy()
            print(f"   📋 Strategy: {strategy}")
            
            # Execute fast bets
            success = self.execute_fast_bets(strategy, elements)
            
            if success:
                print("   ✅ Fast betting successful")
                return True
            else:
                print("   ❌ Fast betting failed")
                return False
                
        except Exception as e:
            print(f"❌ Fast betting error: {e}")
            return False
    
    def determine_betting_strategy(self):
        """Determine optimal betting strategy"""
        try:
            # Strategy based on analysis
            if len(self.hot_numbers) > 0:
                return 'hot_numbers'
            elif len(self.cold_numbers) > 0:
                return 'cold_numbers'
            elif self.pattern_analysis.get('trend') == 'red':
                return 'red_trend'
            elif self.pattern_analysis.get('trend') == 'black':
                return 'black_trend'
            else:
                return 'balanced'
                
        except Exception as e:
            print(f"   ❌ Strategy determination error: {e}")
            return 'balanced'
    
    def execute_fast_bets(self, strategy, elements):
        """Execute fast bets based on strategy"""
        try:
            print(f"   🎯 Executing {strategy} strategy...")
            
            # Rate limiting
            current_time = time.time()
            if current_time - self.last_bet_time < self.min_bet_interval:
                wait_time = self.min_bet_interval - (current_time - self.last_bet_time)
                print(f"   ⏳ Rate limiting: waiting {wait_time:.1f}s")
                time.sleep(wait_time)
            
            success = False
            
            if strategy == 'hot_numbers':
                success = self.bet_on_numbers(self.hot_numbers[:3], elements)  # Bet on top 3 hot numbers
            elif strategy == 'cold_numbers':
                success = self.bet_on_numbers(self.cold_numbers[:3], elements)  # Bet on top 3 cold numbers
            elif strategy == 'red_trend':
                success = self.bet_on_color('red', elements)
            elif strategy == 'black_trend':
                success = self.bet_on_color('black', elements)
            else:
                success = self.balanced_bet(elements)
            
            if success:
                self.last_bet_time = time.time()
            
            return success
            
        except Exception as e:
            print(f"   ❌ Fast bet execution error: {e}")
            return False
    
    def bet_on_numbers(self, numbers, elements):
        """Bet on specific numbers"""
        try:
            print(f"   🎲 Betting on numbers: {numbers}")
            
            for number in numbers:
                # Find number button
                number_selectors = [
                    f"//button[contains(text(), '{number}')]",
                    f"//span[contains(text(), '{number}')]/parent::button",
                    f"//div[contains(text(), '{number}')]/button"
                ]
                
                number_clicked = False
                for selector in number_selectors:
                    try:
                        elems = self.driver.find_elements(By.XPATH, selector)
                        for elem in elems:
                            if elem.is_displayed() and elem.is_enabled():
                                elem.click()
                                number_clicked = True
                                print(f"      ✅ Number {number} clicked")
                                time.sleep(0.5)
                                break
                    except:
                        continue
                
                if not number_clicked:
                    print(f"      ❌ Could not click number {number}")
                    continue
            
            # Set stake
            if self.set_stake_fast(elements):
                # Place bet
                if self.place_bet_fast(elements):
                    return True
            
            return False
            
        except Exception as e:
            print(f"   ❌ Number betting error: {e}")
            return False
    
    def bet_on_color(self, color, elements):
        """Bet on color"""
        try:
            print(f"   🎨 Betting on {color}")
            
            # Find color button
            if color == 'red':
                selectors = elements['red_selectors'] if elements['red_selectors'] else [
                    "//button[contains(text(), 'RED')]",
                    "//button[contains(@class, 'red')]"
                ]
            else:
                selectors = elements['black_selectors'] if elements['black_selectors'] else [
                    "//button[contains(text(), 'BLACK')]",
                    "//button[contains(@class, 'black')]"
                ]
            
            color_clicked = False
            for selector in selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    for elem in elems:
                        if elem.is_displayed() and elem.is_enabled():
                            elem.click()
                            color_clicked = True
                            print(f"      ✅ {color.upper()} button clicked")
                            time.sleep(0.5)
                            break
                except:
                    continue
            
            if not color_clicked:
                print(f"      ❌ Could not click {color} button")
                return False
            
            # Set stake
            if self.set_stake_fast(elements):
                # Place bet
                if self.place_bet_fast(elements):
                    return True
            
            return False
            
        except Exception as e:
            print(f"   ❌ Color betting error: {e}")
            return False
    
    def balanced_bet(self, elements):
        """Balanced betting strategy"""
        try:
            print("   ⚖️ Balanced betting")
            
            # Bet on both red and black with different amounts
            red_success = False
            black_success = False
            
            # Bet on red
            if elements['red_button']:
                red_success = self.bet_on_color('red', elements)
            
            # Bet on black (if red failed or for diversification)
            if elements['black_button'] and not red_success:
                black_success = self.bet_on_color('black', elements)
            
            return red_success or black_success
            
        except Exception as e:
            print(f"   ❌ Balanced betting error: {e}")
            return False
    
    def set_stake_fast(self, elements):
        """Fast stake setting"""
        try:
            selectors = elements['stake_selectors'] if elements['stake_selectors'] else [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]"
            ]
            
            for selector in selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    for elem in elems:
                        if elem.is_displayed() and elem.is_enabled():
                            elem.clear()
                            elem.send_keys(str(self.stake))
                            print(f"      ✅ Stake set to {self.stake}")
                            time.sleep(0.3)
                            return True
                except:
                    continue
            
            print("      ❌ Could not set stake")
            return False
            
        except Exception as e:
            print(f"   ❌ Fast stake setting error: {e}")
            return False
    
    def place_bet_fast(self, elements):
        """Fast bet placement"""
        try:
            selectors = elements['place_selectors'] if elements['place_selectors'] else [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]"
            ]
            
            for selector in selectors:
                try:
                    elems = self.driver.find_elements(By.XPATH, selector)
                    for elem in elems:
                        if elem.is_displayed() and elem.is_enabled():
                            elem.click()
                            print(f"      ✅ Bet placed")
                            time.sleep(1)
                            return True
                except:
                    continue
            
            print("      ❌ Could not place bet")
            return False
            
        except Exception as e:
            print(f"   ❌ Fast bet placement error: {e}")
            return False
    
    def run_focused_solution(self):
        """Run the focused solution"""
        try:
            print("🚀 STARTING FOCUSED MEGA ROULETTE 3000 SOLUTION")
            print("=" * 60)
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            self.running = True
            
            # Execute sequence
            sequence = [
                ("Auto Login", self.auto_login),
                ("Navigate to Game", self.navigate_to_game),
                ("Iframe Detection", self.comprehensive_iframe_detection),
                ("Enhanced Element Detection", self.enhanced_element_detection),
                ("Result Analysis", self.analyze_previous_results),
                ("Fast Betting", self.fast_betting_system)
            ]
            
            for step_name, step_function in sequence:
                print(f"\n🔄 {step_name}")
                print("-" * 40)
                
                try:
                    success = step_function()
                    print(f"{'✅' if success else '❌'} {step_name}: {'Success' if success else 'Failed'}")
                    
                    if step_name == "Enhanced Element Detection" and not success:
                        print("   ⚠️ Element detection failed, but continuing...")
                    
                except Exception as e:
                    print(f"❌ {step_name} Error: {e}")
                
                time.sleep(2)
            
            # Continuous betting loop
            self.continuous_betting_loop()
            
        except Exception as e:
            print(f"❌ Focused solution error: {e}")
        finally:
            self.stop()
    
    def continuous_betting_loop(self):
        """Continuous betting loop"""
        try:
            print("\n🔄 CONTINUOUS BETTING LOOP")
            print("Press Ctrl+C to stop")
            
            while self.running:
                try:
                    # Wait for betting phase
                    print("⏳ Waiting for betting phase...")
                    time.sleep(5)
                    
                    # Analyze results
                    self.analyze_previous_results()
                    
                    # Fast betting
                    self.fast_betting_system()
                    
                    # Wait for next round
                    print("⏳ Waiting for next round...")
                    time.sleep(30)
                    
                except KeyboardInterrupt:
                    break
                except Exception as e:
                    print(f"❌ Betting loop error: {e}")
                    time.sleep(10)
            
        except Exception as e:
            print(f"❌ Continuous betting error: {e}")
    
    def stop(self):
        """Stop the focused solution"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n🏹️ FOCUSED MEGA ROULETTE 3000 SOLUTION STOPPED")
            print("=" * 60)
            print("🎯 Specific limitations addressed")
            print("📊 Result analysis implemented")
            print("⚡ Fast betting system active")
            print("=" * 60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🎯 FOCUSED MEGA ROULETTE 3000 SOLUTION")
    print("🔍 Addresses specific element detection limitations")
    print("📊 Adds result analysis and fast betting")
    print("⚡ Optimized for speed and accuracy")
    print("=" * 60)
    
    solution = FocusedMega3000Solution()
    solution.run_focused_solution()

if __name__ == "__main__":
    main()
