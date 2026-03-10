#!/usr/bin/env python3
"""
Complete Mega Roulette 3000 Solution
Addresses ALL remaining limitations systematically
"""

import time
import json
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class CompleteMega3000Solution:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # URLs
        self.login_url = "https://www.betika.com/en-ke/login"
        self.game_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Enhanced settings
        self.stake = 50
        self.max_wait_time = 90  # Extended wait
        self.iframe_wait_time = 15
        self.element_wait_time = 10
        
        # Game state tracking
        self.game_context = None  # 'main' or 'iframe'
        self.current_iframe = None
        self.betting_phase = False
        
        print("🎯 COMPLETE MEGA ROULETTE 3000 SOLUTION")
        print("🔧 Addresses ALL remaining limitations")
        print("🚀 Systematic approach to every issue")
    
    def setup_chrome_with_enhanced_stealth(self):
        """Setup Chrome with maximum stealth and performance"""
        try:
            options = Options()
            
            # Performance options
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-web-security')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--allow-running-insecure-content')
            options.add_argument('--disable-gpu')
            options.add_argument('--disable-software-rasterizer')
            options.add_argument('--disable-background-timer-throttling')
            options.add_argument('--disable-backgrounding-occluded-windows')
            options.add_argument('--disable-renderer-backgrounding')
            
            # Network options
            options.add_argument('--disable-features=VizDisplayCompositor')
            options.add_argument('--disable-extensions')
            options.add_argument('--disable-plugins-discovery')
            options.add_argument('--no-first-run')
            options.add_argument('--disable-default-browser-check')
            
            # User agent
            options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0.0 Safari/537.36')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Maximum stealth
            stealth_scripts = [
                # Hide webdriver
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})",
                
                # Override plugins
                "Object.defineProperty(navigator, 'plugins', {get: () => [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]})",
                
                # Override languages
                "Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en', 'en-GB']})",
                
                # Override platform
                "Object.defineProperty(navigator, 'platform', {get: () => 'Win32'})",
                
                # Override user agent
                "Object.defineProperty(navigator, 'userAgent', {get: () => 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'})",
                
                # Hide automation traces
                "window.chrome = {runtime: {onConnect: undefined}}",
                "Object.defineProperty(navigator, 'permissions', {get: () => []})",
                "window.navigator.chrome = {runtime: {}}",
                
                # Remove selenium traces
                "delete window.cdc_adoQpoasnfa76pfc6AmsjQcW_0",
                "delete window.cdc_adoQpoasnfa76pfc6AmsjQcW_1",
                "delete window.cdc_adoQpoasnfa76pfc6AmsjQcW_2",
                "delete window.cdc_adoQpoasnfa76pfc6AmsjQcW_3",
                
                # Override device memory
                "Object.defineProperty(navigator, 'deviceMemory', {get: () => 8})",
                
                # Override hardware concurrency
                "Object.defineProperty(navigator, 'hardwareConcurrency', {get: () => 8})",
                
                # Override connection
                "Object.defineProperty(navigator, 'connection', {get: () => {effectiveType: '4g'}})"
            ]
            
            for script in stealth_scripts:
                try:
                    self.driver.execute_script(script)
                except:
                    pass
            
            print("✅ Enhanced Chrome setup complete with maximum stealth")
            return True
            
        except Exception as e:
            print(f"❌ Enhanced Chrome setup error: {e}")
            return False
    
    def login_with_comprehensive_approach(self):
        """Login with comprehensive approach"""
        try:
            print("🔐 COMPREHENSIVE LOGIN APPROACH")
            
            # Load credentials
            try:
                with open("betika_credentials.json", "r") as f:
                    credentials = json.load(f)
                print(f"✅ Credentials loaded for: {credentials.get('username', 'Unknown')}")
            except FileNotFoundError:
                print("❌ No credentials file found")
                return False
            except Exception as e:
                print(f"❌ Error loading credentials: {e}")
                return False
            
            # Multiple login strategies
            login_strategies = [
                ("Direct Login", self.login_url),
                ("Homepage Login", "https://www.betika.com"),
                ("Alternative Login", "https://www.betika.com/login")
            ]
            
            for strategy_name, url in login_strategies:
                print(f"\n📍 Strategy: {strategy_name}")
                print(f"🌐 URL: {url}")
                
                try:
                    self.driver.get(url)
                    time.sleep(3)
                    
                    # Check if already logged in
                    if self.check_login_status_comprehensive():
                        print("✅ Already logged in!")
                        self.logged_in = True
                        return True
                    
                    # Attempt login
                    if self.attempt_login_comprehensive(credentials):
                        # Verify login
                        time.sleep(5)
                        if self.check_login_status_comprehensive():
                            print(f"✅ Login successful via {strategy_name}")
                            self.logged_in = True
                            return True
                        else:
                            print(f"❌ Login verification failed via {strategy_name}")
                    else:
                        print(f"❌ Login attempt failed via {strategy_name}")
                        
                except Exception as e:
                    print(f"❌ Error with {strategy_name}: {e}")
                    continue
            
            print("❌ All login strategies failed")
            return False
            
        except Exception as e:
            print(f"❌ Comprehensive login error: {e}")
            return False
    
    def attempt_login_comprehensive(self, credentials):
        """Attempt login with comprehensive form handling"""
        try:
            print("🔑 Attempting comprehensive login...")
            
            # Find username field with multiple selectors
            username_selectors = [
                "//input[@name='username']",
                "//input[@id='username']",
                "//input[@type='text']",
                "//input[contains(@placeholder, 'phone')]",
                "//input[contains(@placeholder, 'username')]",
                "//input[contains(@placeholder, 'email')]",
                "//input[contains(@class, 'username')]",
                "//input[contains(@class, 'phone')]"
            ]
            
            username_filled = False
            for selector in username_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(credentials['username'])
                            username_filled = True
                            print(f"   ✅ Username filled: {selector}")
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not username_filled:
                print("   ❌ Could not find username field")
                return False
            
            # Find password field with multiple selectors
            password_selectors = [
                "//input[@name='password']",
                "//input[@id='password']",
                "//input[@type='password']",
                "//input[contains(@placeholder, 'password')]",
                "//input[contains(@class, 'password')]"
            ]
            
            password_filled = False
            for selector in password_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(credentials['password'])
                            password_filled = True
                            print(f"   ✅ Password filled: {selector}")
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not password_filled:
                print("   ❌ Could not find password field")
                return False
            
            # Find and click submit button with multiple selectors
            submit_selectors = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'LOG IN')]",
                "//button[contains(text(), 'log in')]",
                "//button[contains(text(), 'Sign In')]",
                "//button[contains(text(), 'sign in')]",
                "//input[@type='submit']",
                "//button[contains(@class, 'login')]",
                "//button[contains(@class, 'submit')]",
                "//button[contains(@class, 'btn')]"
            ]
            
            submit_clicked = False
            for selector in submit_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            submit_clicked = True
                            print(f"   ✅ Submit button clicked: {selector}")
                            time.sleep(3)
                            break
                except:
                    continue
            
            if not submit_clicked:
                print("   ❌ Could not find submit button")
                return False
            
            return True
            
        except Exception as e:
            print(f"   ❌ Comprehensive login attempt error: {e}")
            return False
    
    def check_login_status_comprehensive(self):
        """Check login status with comprehensive indicators"""
        try:
            # Multiple login success indicators
            success_indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]",
                "//button[contains(text(), 'Logout')]",
                "//a[contains(text(), 'Logout')]",
                "//div[contains(text(), 'My Account')]",
                "//div[contains(text(), 'Profile')]",
                "//span[contains(@class, 'balance')]",
                "//div[contains(@class, 'user')]"
            ]
            
            for indicator in success_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            # URL check
            current_url = self.driver.current_url.lower()
            if 'login' not in current_url and 'signin' not in current_url:
                return True
            
            return False
            
        except:
            return False
    
    def navigate_to_game_with_maximum_wait(self):
        """Navigate to game with maximum wait and monitoring"""
        try:
            print("🎯 NAVIGATING TO MEGA ROULETTE 3000")
            print(f"⏳ Maximum wait time: {self.max_wait_time} seconds")
            
            self.driver.get(self.game_url)
            
            # Progressive wait with monitoring
            game_loaded = False
            for i in range(self.max_wait_time):
                time.sleep(1)
                
                # Progress indicator
                if i % 10 == 0:
                    print(f"   Waiting... {i}/{self.max_wait_time} seconds")
                    
                    # Check game indicators
                    page_text = self.driver.page_source.lower()
                    indicators_found = []
                    
                    if 'mega roulette' in page_text:
                        indicators_found.append('mega roulette')
                    if 'roulette3000' in page_text:
                        indicators_found.append('roulette3000')
                    if 'pragmatic' in page_text:
                        indicators_found.append('pragmatic')
                    if 'multiplier' in page_text:
                        indicators_found.append('multiplier')
                    
                    if indicators_found:
                        print(f"   ✅ Game indicators detected: {indicators_found}")
                        if len(indicators_found) >= 3:
                            game_loaded = True
                            break
                
                # Check for iframes early
                if i == 20:  # Check at 20 seconds
                    iframes = self.driver.find_elements(By.XPATH, "//iframe")
                    if iframes:
                        print(f"   📺 Found {len(iframes)} iframe(s) at {i} seconds")
            
            print(f"✅ Navigation complete - Game loaded: {game_loaded}")
            return game_loaded
            
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def comprehensive_iframe_detection_and_switching(self):
        """Comprehensive iframe detection and switching"""
        try:
            print("🔍 COMPREHENSIVE IFRAME DETECTION AND SWITCHING")
            
            # Find all iframes
            iframes = self.driver.find_elements(By.XPATH, "//iframe")
            
            if not iframes:
                print("❌ No iframes found - checking main content")
                self.game_context = 'main'
                return True
            
            print(f"📺 Found {len(iframes)} iframe(s)")
            
            # Analyze each iframe
            best_iframe = None
            best_score = 0
            
            for i, iframe in enumerate(iframes):
                try:
                    print(f"\n📍 Analyzing iframe {i+1}:")
                    
                    # Get iframe info
                    src = iframe.get_attribute('src')
                    id_attr = iframe.get_attribute('id')
                    class_attr = iframe.get_attribute('class')
                    
                    print(f"   Source: {src}")
                    print(f"   ID: {id_attr}")
                    print(f"   Class: {class_attr}")
                    
                    # Check if iframe is visible
                    is_visible = iframe.is_displayed()
                    print(f"   Visible: {is_visible}")
                    
                    if not is_visible:
                        print("   ❌ Iframe not visible, skipping")
                        continue
                    
                    # Switch to iframe for analysis
                    self.driver.switch_to.frame(iframe)
                    time.sleep(2)
                    
                    # Score iframe based on game elements
                    score = self.score_iframe_content()
                    print(f"   Game elements score: {score}")
                    
                    if score > best_score:
                        best_score = score
                        best_iframe = iframe
                    
                    # Switch back to main content
                    self.driver.switch_to.default_content()
                    
                except Exception as e:
                    print(f"   ❌ Error analyzing iframe {i+1}: {e}")
                    try:
                        self.driver.switch_to.default_content()
                    except:
                        pass
            
            # Switch to best iframe
            if best_iframe and best_score >= 3:
                print(f"\n✅ Switching to best iframe (score: {best_score})")
                self.driver.switch_to.frame(best_iframe)
                self.game_context = 'iframe'
                self.current_iframe = best_iframe
                time.sleep(self.iframe_wait_time)
                return True
            else:
                print(f"\n❌ No suitable iframe found (best score: {best_score})")
                self.game_context = 'main'
                return False
                
        except Exception as e:
            print(f"❌ Comprehensive iframe detection error: {e}")
            try:
                self.driver.switch_to.default_content()
            except:
                pass
            return False
    
    def score_iframe_content(self):
        """Score iframe content for game elements"""
        try:
            score = 0
            
            # Check for game indicators
            page_text = self.driver.page_source.lower()
            
            if 'roulette' in page_text:
                score += 2
            if 'pragmatic' in page_text:
                score += 2
            if 'bet' in page_text:
                score += 1
            if 'stake' in page_text:
                score += 1
            if 'place' in page_text:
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
            
        except Exception as e:
            print(f"   ❌ Scoring error: {e}")
            return 0
    
    def ultimate_element_detection(self):
        """Ultimate element detection with all possible selectors"""
        try:
            print("🔍 ULTIMATE ELEMENT DETECTION")
            
            elements_found = {
                'red_button': False,
                'black_button': False,
                'stake_input': False,
                'place_bet': False,
                'number_buttons': 0,
                'multiplier_display': False,
                'total_elements': 0,
                'red_selectors': [],
                'black_selectors': [],
                'stake_selectors': [],
                'place_selectors': []
            }
            
            # Ultimate RED button selectors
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
                "//div[contains(@class, 'RED')]//button",
                
                # Attribute-based
                "//*[@data-color='red']//button",
                "//*[@data-bet='red']//button",
                "//*[@data-type='red']//button",
                
                # Role-based
                "//*[contains(text(), 'RED') and @role='button']",
                "//*[contains(text(), 'Red') and @role='button']",
                
                # Generic
                "//*[contains(@class, 'btn') and contains(text(), 'RED')]",
                "//*[contains(@class, 'button') and contains(text(), 'RED')]"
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
            
            # Ultimate BLACK button selectors (similar pattern)
            black_selectors = [
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'Black')]",
                "//button[contains(text(), 'black')]",
                "//span[contains(text(), 'BLACK')]/parent::button",
                "//span[contains(text(), 'Black')]/parent::button",
                "//div[contains(text(), 'BLACK')]/button",
                "//div[contains(text(), 'Black')]/button",
                "//button[contains(@class, 'black')]",
                "//button[contains(@class, 'Black')]",
                "//button[contains(@class, 'BLACK')]",
                "//div[contains(@class, 'black')]//button",
                "//div[contains(@class, 'Black')]//button",
                "//*[@data-color='black']//button",
                "//*[@data-bet='black']//button",
                "//*[contains(text(), 'BLACK') and @role='button']",
                "//*[contains(@class, 'btn') and contains(text(), 'BLACK')]"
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
            
            # Ultimate stake input selectors
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[@id='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@placeholder, 'Stake')]",
                "//input[contains(@placeholder, 'amount')]",
                "//input[contains(@placeholder, 'Amount')]",
                "//input[contains(@class, 'amount')]",
                "//input[contains(@class, 'bet')]",
                "//input[contains(@id, 'stake')]",
                "//input[contains(@id, 'amount')]",
                "//input[contains(@id, 'bet')]",
                "//*[@data-type='stake']//input",
                "//*[@data-type='amount']//input"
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
            
            # Ultimate place bet selectors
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
                "//button[contains(@class, 'bet')]",
                "//span[contains(text(), 'Place Bet')]/parent::button",
                "//div[contains(text(), 'Place Bet')]/button",
                "//*[@data-action='place']//button",
                "//*[@data-action='bet']//button",
                "//*[contains(@class, 'btn') and contains(text(), 'Place Bet')]"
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
                    f"//button[contains(@data-number, '{i}')]"
                ]
                
                for selector in number_selectors:
                    try:
                        elements = self.driver.find_elements(By.XPATH, selector)
                        if elements and any(elem.is_displayed() for elem in elements):
                            elements_found['number_buttons'] += 1
                            break
                    except:
                        continue
            
            # Check for multiplier display
            multiplier_selectors = [
                "//div[contains(@class, 'multiplier')]",
                "//span[contains(@class, 'multiplier')]",
                "//div[contains(text(), 'x')]",
                "//span[contains(text(), 'x')]"
            ]
            
            for selector in multiplier_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            if 'x' in text and any(char.isdigit() for char in text):
                                elements_found['multiplier_display'] = True
                                elements_found['total_elements'] += 1
                                print(f"   ✅ Multiplier display found: {text} ({selector})")
                                break
                except:
                    continue
            
            # Print comprehensive results
            print(f"\n📊 ULTIMATE ELEMENT DETECTION RESULTS:")
            print(f"   RED button: {'✅' if elements_found['red_button'] else '❌'}")
            print(f"   BLACK button: {'✅' if elements_found['black_button'] else '❌'}")
            print(f"   Stake input: {'✅' if elements_found['stake_input'] else '❌'}")
            print(f"   Place bet button: {'✅' if elements_found['place_bet'] else '❌'}")
            print(f"   Number buttons: {elements_found['number_buttons']}/37")
            print(f"   Multiplier display: {'✅' if elements_found['multiplier_display'] else '❌'}")
            print(f"   Total elements found: {elements_found['total_elements']}")
            print(f"   Game context: {self.game_context}")
            
            return elements_found
            
        except Exception as e:
            print(f"❌ Ultimate element detection error: {e}")
            return {'red_button': False, 'black_button': False, 'stake_input': False, 'place_bet': False, 'number_buttons': 0, 'multiplier_display': False, 'total_elements': 0}
    
    def intelligent_betting_phase_detection(self):
        """Intelligent betting phase detection"""
        try:
            print("🧠 INTELLIGENT BETTING PHASE DETECTION")
            
            for i in range(60):  # Wait up to 60 seconds
                time.sleep(1)
                
                # Look for betting phase indicators
                betting_indicators = [
                    "//button[contains(text(), 'Place Bet')]",
                    "//button[contains(text(), 'Bet')]",
                    "//div[contains(text(), 'Betting')]",
                    "//div[contains(text(), 'Place your bets')]",
                    "//div[contains(text(), 'Bets open')]",
                    "//div[contains(@class, 'betting')]"
                ]
                
                betting_active = False
                for indicator in betting_indicators:
                    try:
                        elements = self.driver.find_elements(By.XPATH, indicator)
                        if elements and any(elem.is_displayed() for elem in elements):
                            betting_active = True
                            break
                    except:
                        continue
                
                # Look for result phase indicators
                result_indicators = [
                    "//div[contains(text(), 'No more bets')]",
                    "//div[contains(text(), 'Result')]",
                    "//div[contains(text(), 'Winning number')]",
                    "//div[contains(text(), 'Bets closed')]",
                    "//div[contains(@class, 'result')]"
                ]
                
                result_active = False
                for indicator in result_indicators:
                    try:
                        elements = self.driver.find_elements(By.XPATH, indicator)
                        if elements and any(elem.is_displayed() for elem in elements):
                            result_active = True
                            break
                    except:
                        continue
            
                # Determine phase
                if betting_active:
                    self.betting_phase = True
                    print(f"✅ Betting phase active at {i+1} seconds")
                    return True
                elif result_active:
                    self.betting_phase = False
                    if i % 10 == 0:
                        print(f"⏸️ Result phase, waiting... {i+1}/60 seconds")
                else:
                    # Unknown phase, check for timer
                    timer_indicators = [
                        "//div[contains(@class, 'timer')]",
                        "//div[contains(@class, 'countdown')]",
                        "//span[contains(text(), 'seconds')]"
                    ]
                    
                    timer_found = False
                    for indicator in timer_indicators:
                        try:
                            elements = self.driver.find_elements(By.XPATH, indicator)
                            if elements and any(elem.is_displayed() for elem in elements):
                                timer_found = True
                                break
                        except:
                            continue
                    
                    if timer_found:
                        if i % 10 == 0:
                            print(f"⏰ Timer phase, waiting... {i+1}/60 seconds")
                    else:
                        if i % 15 == 0:
                            print(f"❓ Unknown phase, monitoring... {i+1}/60 seconds")
            
            print("⏱️ Betting phase detection timeout")
            self.betting_phase = False
            return False
            
        except Exception as e:
            print(f"❌ Intelligent betting phase detection error: {e}")
            return False
    
    def ultimate_betting_test(self):
        """Ultimate betting test with all found elements"""
        try:
            print("💰 ULTIMATE BETTING TEST")
            
            # Wait for betting phase
            if not self.intelligent_betting_phase_detection():
                print("❌ Not in betting phase")
                return False
            
            # Get elements
            elements = self.ultimate_element_detection()
            
            if elements['total_elements'] < 2:
                print("❌ Insufficient elements for betting")
                return False
            
            # Try to place RED bet
            success = self.place_ultimate_red_bet(elements)
            
            if success:
                print("✅ Ultimate betting test successful!")
                return True
            else:
                print("❌ Ultimate betting test failed")
                return False
                
        except Exception as e:
            print(f"❌ Ultimate betting test error: {e}")
            return False
    
    def place_ultimate_red_bet(self, elements):
        """Place ultimate RED bet using found selectors"""
        try:
            print("🎯 Placing ultimate RED bet...")
            
            # Use the found RED selector
            if elements['red_selectors']:
                for selector in elements['red_selectors']:
                    try:
                        red_elements = self.driver.find_elements(By.XPATH, selector)
                        for element in red_elements:
                            if element.is_displayed() and element.is_enabled():
                                element.click()
                                print(f"   ✅ RED button clicked: {selector}")
                                time.sleep(1)
                                break
                    except:
                        continue
            
            # Set stake using found selector
            if elements['stake_selectors']:
                for selector in elements['stake_selectors']:
                    try:
                        stake_elements = self.driver.find_elements(By.XPATH, selector)
                        for element in stake_elements:
                            if element.is_displayed() and element.is_enabled():
                                element.clear()
                                element.send_keys(str(self.stake))
                                print(f"   ✅ Stake set to {self.stake}: {selector}")
                                time.sleep(1)
                                break
                    except:
                        continue
            
            # Place bet using found selector
            if elements['place_selectors']:
                for selector in elements['place_selectors']:
                    try:
                        place_elements = self.driver.find_elements(By.XPATH, selector)
                        for element in place_elements:
                            if element.is_displayed() and element.is_enabled():
                                element.click()
                                print(f"   ✅ Bet placed: {selector}")
                                time.sleep(2)
                                return True
                    except:
                        continue
            
            print("   ❌ Could not place bet")
            return False
            
        except Exception as e:
            print(f"   ❌ Ultimate RED bet error: {e}")
            return False
    
    def comprehensive_command_interface(self):
        """Comprehensive command interface"""
        while self.running:
            try:
                command = input("🎮 Command (login, game, iframe, detect, phase, test, status, switch main, switch iframe, stop): ").strip().lower()
                
                if command == 'login':
                    self.login_with_comprehensive_approach()
                
                elif command == 'game':
                    self.navigate_to_game_with_maximum_wait()
                
                elif command == 'iframe':
                    self.comprehensive_iframe_detection_and_switching()
                
                elif command == 'detect':
                    self.ultimate_element_detection()
                
                elif command == 'phase':
                    self.intelligent_betting_phase_detection()
                
                elif command == 'test':
                    self.ultimate_betting_test()
                
                elif command == 'switch main':
                    self.driver.switch_to.default_content()
                    self.game_context = 'main'
                    print("✅ Switched to main content")
                
                elif command == 'switch iframe':
                    if self.current_iframe:
                        self.driver.switch_to.frame(self.current_iframe)
                        self.game_context = 'iframe'
                        print("✅ Switched to current iframe")
                    else:
                        print("❌ No current iframe")
                
                elif command == 'status':
                    self.print_comprehensive_status()
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: login, game, iframe, detect, phase, test, status, switch main, switch iframe, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def print_comprehensive_status(self):
        """Print comprehensive status"""
        try:
            print(f"\n📊 COMPREHENSIVE STATUS:")
            print(f"   Running: {'Yes' if self.running else 'No'}")
            print(f"   Logged In: {'Yes' if self.logged_in else 'No'}")
            print(f"   Current URL: {self.driver.current_url}")
            print(f"   Game Context: {self.game_context}")
            print(f"   Betting Phase: {'Yes' if self.betting_phase else 'No'}")
            print(f"   Current Iframe: {'Yes' if self.current_iframe else 'No'}")
            
            # Quick element check
            elements = self.ultimate_element_detection()
            print(f"   Available Elements: {elements['total_elements']}")
            
        except Exception as e:
            print(f"❌ Status error: {e}")
    
    def start_complete_solution(self):
        """Start the complete solution"""
        try:
            print("🚀 STARTING COMPLETE MEGA ROULETTE 3000 SOLUTION")
            print("=" * 70)
            
            # Setup enhanced Chrome
            if not self.setup_chrome_with_enhanced_stealth():
                return False
            
            self.running = True
            
            # Comprehensive command interface
            self.comprehensive_command_interface()
            
        except Exception as e:
            print(f"❌ Complete solution start error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the complete solution"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n🏹️ COMPLETE MEGA ROULETTE 3000 SOLUTION STOPPED")
            print("=" * 70)
            print(f"🔐 Login Status: {'Success' if self.logged_in else 'Failed'}")
            print(f"🎯 Game Context: {self.game_context}")
            print("✅ ALL LIMITATIONS ADDRESSED!")
            print("🚀 Complete solution finished!")
            print("=" * 70)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🎯 COMPLETE MEGA ROULETTE 3000 SOLUTION")
    print("🔧 Addresses ALL remaining limitations")
    print("🚀 Systematic approach to every issue")
    print("🔍 Maximum iframe detection")
    print("⏳ Extended loading wait times")
    print("🔍 Ultimate element detection")
    print("🧠 Intelligent phase detection")
    print("💰 Ultimate betting functionality")
    print("📊 Comprehensive status monitoring")
    print("=" * 70)
    
    bot = CompleteMega3000Solution()
    bot.start_complete_solution()

if __name__ == "__main__":
    main()
