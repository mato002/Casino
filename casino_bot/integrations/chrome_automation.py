"""
Chrome Automation for Real Betika Integration
Direct browser automation with Chrome WebDriver
"""

import time
import json
import random
from typing import Optional, Dict, List, Tuple
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import undetected_chromedriver as uc
from webdriver_manager.chrome import ChromeDriverManager

class ChromeAutomation:
    def __init__(self, headless: bool = False, user_data_dir: Optional[str] = None):
        self.headless = headless
        self.user_data_dir = user_data_dir
        self.driver = None
        self.logged_in = False
        self.username = None
        self.current_url = None
        
        # Betika specific selectors (updated for Mega Roulette)
        self.selectors = {
            'login_button': "//button[contains(text(), 'Login') or contains(text(), 'Sign In')]",
            'username_input': "//input[@name='username' or @name='email' or @id='username']",
            'password_input': "//input[@name='password' or @type='password']",
            'submit_login': "//button[@type='submit' or contains(text(), 'Login')]",
            'roulette_games': "//div[contains(@class, 'game') and contains(text(), 'Roulette')]",
            'mega_roulette': "//div[contains(@class, 'game') and contains(text(), 'Mega')]",
            # Mega Roulette specific selectors
            'bet_red': "//button[contains(@class, 'red') or contains(@data-bet, 'red') or .//span[contains(text(), 'RED')]]",
            'bet_black': "//button[contains(@class, 'black') or contains(@data-bet, 'black') or .//span[contains(text(), 'BLACK')]]",
            'bet_green': "//button[contains(@class, 'green') or contains(@data-bet, 'green') or .//span[contains(text(), 'GREEN')]]",
            'bet_odd': "//button[contains(@class, 'odd') or contains(@data-bet, 'odd') or .//span[contains(text(), 'ODD')]]",
            'bet_even': "//button[contains(@class, 'even') or contains(@data-bet, 'even') or .//span[contains(text(), 'EVEN')]]",
            # Stake and betting controls
            'stake_input': "//input[contains(@class, 'stake') or contains(@placeholder, 'Stake') or @name='stake']",
            'stake_buttons': "//div[contains(@class, 'stake-buttons')]//button",
            'place_bet': "//button[contains(@class, 'place') or contains(text(), 'Bet') or contains(text(), 'Confirm')]",
            'confirm_bet': "//button[contains(text(), 'Confirm') or contains(@class, 'confirm')]",
            # Balance and results
            'balance': "//span[contains(@class, 'balance') or contains(text(), 'KSh')]",
            'timer': "//div[contains(@class, 'timer') or contains(@class, 'countdown')]",
            'results': "//div[contains(@class, 'result') or contains(@class, 'number')]",
            'last_result': "//div[contains(@class, 'last-result') or contains(@class, 'latest')]",
            'history': "//div[contains(@class, 'history')]//div[contains(@class, 'number')]",
            # Mega Roulette specific
            'betting_panel': "//div[contains(@class, 'betting-panel') or contains(@class, 'bet-panel')]",
            'color_buttons': "//div[contains(@class, 'color-bets')]//button",
            'number_display': "//div[contains(@class, 'winning-number') or contains(@class, 'result-number')]"
        }
        
        print("🌐 Chrome Automation initialized")
    
    def setup_chrome(self) -> bool:
        """Setup Chrome WebDriver with advanced options"""
        try:
            options = Options()
            
            # Basic options
            if self.headless:
                options.add_argument('--headless')
            
            # Anti-detection options
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-extensions')
            options.add_argument('--disable-plugins')
            options.add_argument('--disable-images')
            options.add_argument('--disable-javascript')  # Can be enabled if needed
            
            # User agent
            options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
            
            # Window size
            options.add_argument('--window-size=1920,1080')
            
            # User data directory (for session persistence)
            if self.user_data_dir:
                options.add_argument(f'--user-data-dir={self.user_data_dir}')
            
            # Performance options
            options.add_argument('--disable-gpu')
            options.add_argument('--disable-software-rasterizer')
            options.add_argument('--disable-background-timer-throttling')
            options.add_argument('--disable-backgrounding-occluded-windows')
            options.add_argument('--disable-renderer-backgrounding')
            
            # Network options
            options.add_argument('--disable-web-security')
            options.add_argument('--allow-running-insecure-content')
            options.add_argument('--disable-features=VizDisplayCompositor')
            
            try:
                # Try undetected-chromedriver first
                self.driver = uc.Chrome(options=options)
                print("🚀 Undetected ChromeDriver setup successful")
            except Exception as e:
                print(f"⚠️ Undetected ChromeDriver failed: {e}")
                # Fallback to regular ChromeDriver
                service = Service(ChromeDriverManager().install())
                self.driver = webdriver.Chrome(service=service, options=options)
                print("🔄 Regular ChromeDriver setup successful")
            
            # Set timeouts
            self.driver.set_page_load_timeout(30)
            self.driver.implicitly_wait(10)
            
            # Execute anti-detection scripts
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            return True
            
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def navigate_to_betika(self) -> bool:
        """Navigate to Betika website"""
        try:
            print("🌐 Navigating to Betika...")
            self.driver.get("https://www.betika.com")
            time.sleep(3)
            
            # Wait for page to load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            self.current_url = self.driver.current_url
            print(f"✅ Navigated to: {self.current_url}")
            return True
            
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def login_to_betika(self, username: str, password: str) -> Dict:
        """Login to Betika using Chrome automation"""
        try:
            if not self.driver:
                return {'success': False, 'message': 'Chrome not setup'}
            
            self.username = username
            print(f"🔐 Logging in as {username}...")
            
            # Find and click login button
            try:
                login_button = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, self.selectors['login_button']))
                )
                login_button.click()
                time.sleep(2)
            except TimeoutException:
                # Try alternative login methods
                self.driver.find_element(By.XPATH, "//a[contains(@href, 'login')]").click()
                time.sleep(2)
            
            # Enter username
            username_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, self.selectors['username_input']))
            )
            username_input.clear()
            username_input.send_keys(username)
            
            # Enter password
            password_input = self.driver.find_element(By.XPATH, self.selectors['password_input'])
            password_input.clear()
            password_input.send_keys(password)
            
            # Submit login
            submit_button = self.driver.find_element(By.XPATH, self.selectors['submit_login'])
            submit_button.click()
            
            # Wait for login to complete
            time.sleep(5)
            
            # Check if login successful
            if self._check_login_success():
                self.logged_in = True
                print(f"✅ Successfully logged in as {username}")
                return {'success': True, 'message': 'Login successful'}
            else:
                return {'success': False, 'message': 'Login failed - check credentials'}
                
        except Exception as e:
            print(f"❌ Login error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _check_login_success(self) -> bool:
        """Check if login was successful"""
        try:
            # Check for login indicators
            indicators = [
                "//span[contains(@class, 'username')]",
                "//div[contains(@class, 'user-profile')]",
                "//a[contains(@href, 'account')]",
                "//span[contains(text(), 'KSh')]"
            ]
            
            for indicator in indicators:
                try:
                    element = self.driver.find_element(By.XPATH, indicator)
                    if element.is_displayed():
                        return True
                except:
                    continue
            
            # Check URL change
            current_url = self.driver.current_url
            if 'login' not in current_url.lower() and 'auth' not in current_url.lower():
                return True
            
            return False
            
        except:
            return False
    
    def navigate_to_casino(self) -> bool:
        """Navigate to casino section"""
        try:
            print("🎰 Navigating to casino...")
            
            # Look for casino link
            casino_links = [
                "//a[contains(@href, 'casino')]",
                "//a[contains(text(), 'Casino')]",
                "//div[contains(@class, 'casino')]/a"
            ]
            
            for link in casino_links:
                try:
                    casino_link = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, link))
                    )
                    casino_link.click()
                    time.sleep(3)
                    break
                except:
                    continue
            
            # Navigate directly to casino if needed
            if 'casino' not in self.driver.current_url.lower():
                self.driver.get("https://www.betika.com/casino")
                time.sleep(3)
            
            print("✅ Navigated to casino section")
            return True
            
        except Exception as e:
            print(f"❌ Casino navigation error: {e}")
            return False
    
    def find_roulette_games(self) -> List[Dict]:
        """Find available roulette games"""
        try:
            print("🎯 Finding roulette games...")
            
            games = []
            
            # Look for roulette game elements
            game_selectors = [
                "//div[contains(@class, 'game') and contains(text(), 'Roulette')]",
                "//div[contains(@class, 'casino-game')]",
                "//a[contains(@href, 'roulette')]"
            ]
            
            for selector in game_selectors:
                try:
                    game_elements = self.driver.find_elements(By.XPATH, selector)
                    
                    for element in game_elements:
                        try:
                            game_name = element.text.strip()
                            game_url = element.get_attribute('href') or element.get_attribute('data-url')
                            
                            if 'roulette' in game_name.lower():
                                games.append({
                                    'name': game_name,
                                    'url': game_url,
                                    'element': element
                                })
                        except:
                            continue
                            
                except:
                    continue
            
            print(f"🎮 Found {len(games)} roulette games")
            return games
            
        except Exception as e:
            print(f"❌ Find games error: {e}")
            return []
    
    def open_roulette_game(self, game: Dict) -> bool:
        """Open specific roulette game"""
        try:
            print(f"🎰 Opening {game['name']}...")
            
            if game.get('url'):
                self.driver.get(game['url'])
            else:
                game['element'].click()
            
            time.sleep(5)
            
            # Wait for game to load
            WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.TAG_NAME, "canvas"))
            )
            
            print(f"✅ Opened {game['name']}")
            return True
            
        except Exception as e:
            print(f"❌ Open game error: {e}")
            return False
    
    def place_bet_chrome(self, stake: float, target: str) -> Dict:
        """Place bet using Chrome automation (updated for Mega Roulette)"""
        try:
            if not self.logged_in:
                return {'success': False, 'message': 'Not logged in'}
            
            print(f"💰 Placing Mega Roulette bet: {stake} KSh on {target}")
            
            # Wait for betting panel to be ready
            try:
                betting_panel = WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, self.selectors['betting_panel']))
                )
            except TimeoutException:
                print("⚠️ Betting panel not found, trying alternative...")
                # Continue without betting panel check
            
            # Find betting buttons with multiple fallback strategies
            bet_buttons = {
                'red': [
                    self.selectors['bet_red'],
                    "//button[contains(@class, 'bet') and contains(@class, 'red')]",
                    "//div[contains(@class, 'color-bets')]//button[contains(@class, 'red')]",
                    "//button[.//span[contains(text(), 'RED')]]",
                    "//div[contains(@class, 'red')]//button"
                ],
                'black': [
                    self.selectors['bet_black'],
                    "//button[contains(@class, 'bet') and contains(@class, 'black')]",
                    "//div[contains(@class, 'color-bets')]//button[contains(@class, 'black')]",
                    "//button[.//span[contains(text(), 'BLACK')]]",
                    "//div[contains(@class, 'black')]//button"
                ],
                'green': [
                    self.selectors['bet_green'],
                    "//button[contains(@class, 'bet') and contains(@class, 'green')]",
                    "//div[contains(@class, 'color-bets')]//button[contains(@class, 'green')]",
                    "//button[.//span[contains(text(), 'GREEN')]]",
                    "//div[contains(@class, 'green')]//button"
                ],
                'odd': [
                    self.selectors['bet_odd'],
                    "//button[contains(@class, 'bet') and contains(@class, 'odd')]",
                    "//button[.//span[contains(text(), 'ODD')]]"
                ],
                'even': [
                    self.selectors['bet_even'],
                    "//button[contains(@class, 'bet') and contains(@class, 'even')]",
                    "//button[.//span[contains(text(), 'EVEN')]]"
                ]
            }
            
            # Click target button with fallbacks
            if target.lower() in bet_buttons:
                button_clicked = False
                for selector in bet_buttons[target.lower()]:
                    try:
                        bet_button = WebDriverWait(self.driver, 3).until(
                            EC.element_to_be_clickable((By.XPATH, selector))
                        )
                        self.scroll_to_element(bet_button)
                        self.human_like_delay(0.5, 1.0)
                        bet_button.click()
                        button_clicked = True
                        print(f"✅ Clicked {target} button with selector: {selector}")
                        break
                    except TimeoutException:
                        continue
                
                if not button_clicked:
                    return {'success': False, 'message': f'Could not find {target} bet button'}
            else:
                return {'success': False, 'message': f'Invalid target: {target}'}
            
            # Set stake amount with multiple methods
            stake_set = False
            
            # Method 1: Direct input
            try:
                stake_input = WebDriverWait(self.driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, self.selectors['stake_input']))
                )
                stake_input.clear()
                stake_input.send_keys(str(stake))
                stake_set = True
                print(f"✅ Set stake via input: {stake}")
            except TimeoutException:
                print("⚠️ Stake input not found, trying stake buttons...")
            
            # Method 2: Stake buttons (if available)
            if not stake_set:
                try:
                    stake_buttons = self.driver.find_elements(By.XPATH, self.selectors['stake_buttons'])
                    for button in stake_buttons:
                        button_text = button.text.strip()
                        if button_text == str(stake) or button_text == f"{stake}":
                            button.click()
                            stake_set = True
                            print(f"✅ Set stake via button: {stake}")
                            break
                except:
                    pass
            
            if not stake_set:
                print("⚠️ Could not set stake amount, continuing...")
            
            # Wait a moment for UI to update
            self.human_like_delay(1, 2)
            
            # Place bet with multiple confirmation methods
            bet_placed = False
            
            # Method 1: Place bet button
            place_selectors = [
                self.selectors['place_bet'],
                self.selectors['confirm_bet'],
                "//button[contains(@class, 'confirm')]",
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(text(), 'Bet Now')]"
            ]
            
            for selector in place_selectors:
                try:
                    place_button = WebDriverWait(self.driver, 3).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    self.scroll_to_element(place_button)
                    self.human_like_delay(0.5, 1.0)
                    place_button.click()
                    bet_placed = True
                    print(f"✅ Clicked place bet button: {selector}")
                    break
                except TimeoutException:
                    continue
            
            # Method 2: Double-click if single click doesn't work
            if not bet_placed:
                try:
                    first_selector = place_selectors[0]
                    place_button = self.driver.find_element(By.XPATH, first_selector)
                    ActionChains(self.driver).double_click(place_button).perform()
                    bet_placed = True
                    print("✅ Double-clicked place bet button")
                except:
                    pass
            
            if not bet_placed:
                return {'success': False, 'message': 'Could not find place bet button'}
            
            # Wait for bet confirmation
            time.sleep(3)
            
            # Check for confirmation with multiple indicators
            if self._check_bet_confirmation():
                print(f"✅ Mega Roulette bet placed successfully: {stake} KSh on {target}")
                return {'success': True, 'message': 'Mega Roulette bet placed successfully'}
            else:
                # Check for error messages
                error_selectors = [
                    "//div[contains(@class, 'error')]",
                    "//div[contains(@class, 'alert')]",
                    "//span[contains(text(), 'insufficient')]",
                    "//span[contains(text(), 'failed')]"
                ]
                
                for error_selector in error_selectors:
                    try:
                        error_element = self.driver.find_element(By.XPATH, error_selector)
                        if error_element.is_displayed():
                            error_text = error_element.text.strip()
                            return {'success': False, 'message': f'Bet failed: {error_text}'}
                    except:
                        continue
                
                return {'success': False, 'message': 'Bet confirmation not received'}
                
        except Exception as e:
            print(f"❌ Mega Roulette bet placement error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _check_bet_confirmation(self) -> bool:
        """Check if bet was placed successfully"""
        try:
            # Look for confirmation elements
            confirmation_selectors = [
                "//div[contains(@class, 'bet-confirmation')]",
                "//div[contains(@class, 'success') and contains(text(), 'bet')]",
                "//span[contains(text(), 'Bet placed')]",
                "//div[contains(@class, 'bet-success')]"
            ]
            
            for selector in confirmation_selectors:
                try:
                    element = WebDriverWait(self.driver, 3).until(
                        EC.presence_of_element_located((By.XPATH, selector))
                    )
                    if element.is_displayed():
                        return True
                except:
                    continue
            
            return False
            
        except:
            return False
    
    def get_current_balance(self) -> Dict:
        """Get current account balance"""
        try:
            balance_selectors = [
                "//span[contains(@class, 'balance')]",
                "//div[contains(@class, 'balance')]",
                "//span[contains(text(), 'KSh')]",
                "//div[contains(text(), 'KSh')]"
            ]
            
            for selector in balance_selectors:
                try:
                    balance_element = self.driver.find_element(By.XPATH, selector)
                    balance_text = balance_element.text.strip()
                    
                    # Extract numeric value
                    import re
                    numbers = re.findall(r'[\d,]+', balance_text)
                    if numbers:
                        balance = float(numbers[0].replace(',', ''))
                        return {'success': True, 'balance': balance, 'text': balance_text}
                except:
                    continue
            
            return {'success': False, 'message': 'Balance not found'}
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def get_last_result(self) -> Dict:
        """Get last roulette result (updated for Mega Roulette)"""
        try:
            # Multiple methods to get the last result
            result_selectors = [
                # Primary result display
                self.selectors['number_display'],
                "//div[contains(@class, 'winning-number')]",
                "//div[contains(@class, 'result-number')]",
                "//div[contains(@class, 'last-result')]",
                # Alternative result displays
                "//span[contains(@class, 'result')]",
                "//div[contains(@class, 'latest')]/span",
                "//div[contains(@class, 'current-result')]",
                # History-based result
                self.selectors['history'],
                "//div[contains(@class, 'history')]//div[contains(@class, 'number')][1]",
                "//div[contains(@class, 'previous')]/div[contains(@class, 'number')]"
            ]
            
            for selector in result_selectors:
                try:
                    result_element = self.driver.find_element(By.XPATH, selector)
                    result_text = result_element.text.strip()
                    
                    # Extract number from text
                    import re
                    numbers = re.findall(r'\d+', result_text)
                    if numbers:
                        number = int(numbers[0])
                        color = self._get_color_by_number(number)
                        
                        print(f"🎯 Found result: {number} ({color}) from selector: {selector}")
                        return {
                            'success': True,
                            'number': number,
                            'color': color,
                            'text': result_text,
                            'selector': selector
                        }
                except Exception as e:
                    continue
            
            # Try to get result from page source as fallback
            try:
                page_source = self.driver.page_source
                import re
                
                # Look for number patterns in the page source
                number_patterns = [
                    r'"winningNumber":\s*(\d+)',
                    r'"result":\s*(\d+)',
                    r'"lastResult":\s*(\d+)',
                    r'winning-number.*?(\d+)',
                    r'result-number.*?(\d+)'
                ]
                
                for pattern in number_patterns:
                    matches = re.findall(pattern, page_source)
                    if matches:
                        number = int(matches[-1])  # Get the last match
                        color = self._get_color_by_number(number)
                        
                        print(f"🎯 Found result from page source: {number} ({color})")
                        return {
                            'success': True,
                            'number': number,
                            'color': color,
                            'text': str(number),
                            'source': 'page_source'
                        }
            
            except Exception as e:
                print(f"⚠️ Page source parsing failed: {e}")
            
            return {'success': False, 'message': 'Result not found'}
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def _get_color_by_number(self, number: int) -> str:
        """Get color by roulette number"""
        if number == 0:
            return 'green'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def monitor_results(self, callback=None, interval: int = 30):
        """Monitor roulette results continuously"""
        print(f"📡 Starting result monitoring (every {interval}s)...")
        
        last_result = None
        
        while self.logged_in:
            try:
                current_result = self.get_last_result()
                
                if current_result['success']:
                    if last_result is None or current_result['number'] != last_result:
                        # New result detected
                        print(f"🎰 New result: {current_result['number']} ({current_result['color']})")
                        
                        if callback:
                            callback(current_result)
                        
                        last_result = current_result['number']
                
                time.sleep(interval)
                
            except Exception as e:
                print(f"❌ Monitoring error: {e}")
                time.sleep(5)
    
    def take_screenshot(self, filename: str = None) -> str:
        """Take screenshot for debugging"""
        try:
            if not filename:
                filename = f"betika_screenshot_{int(time.time())}.png"
            
            self.driver.save_screenshot(filename)
            print(f"📸 Screenshot saved: {filename}")
            return filename
            
        except Exception as e:
            print(f"❌ Screenshot error: {e}")
            return None
    
    def get_page_source(self) -> str:
        """Get current page source for debugging"""
        try:
            return self.driver.page_source
        except Exception as e:
            print(f"❌ Get page source error: {e}")
            return ""
    
    def execute_javascript(self, script: str) -> any:
        """Execute JavaScript in browser"""
        try:
            return self.driver.execute_script(script)
        except Exception as e:
            print(f"❌ JavaScript execution error: {e}")
            return None
    
    def wait_for_element(self, selector: str, timeout: int = 10) -> bool:
        """Wait for element to appear"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((By.XPATH, selector))
            )
            return True
        except TimeoutException:
            return False
    
    def scroll_to_element(self, element):
        """Scroll to specific element"""
        try:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            time.sleep(1)
        except Exception as e:
            print(f"❌ Scroll error: {e}")
    
    def human_like_delay(self, min_delay: float = 0.5, max_delay: float = 2.0):
        """Add human-like random delay"""
        delay = random.uniform(min_delay, max_delay)
        time.sleep(delay)
    
    def logout(self) -> Dict:
        """Logout from Betika"""
        try:
            print("🔐 Logging out...")
            
            # Look for logout button
            logout_selectors = [
                "//a[contains(@href, 'logout')]",
                "//button[contains(text(), 'Logout')]",
                "//div[contains(@class, 'logout')]/a"
            ]
            
            for selector in logout_selectors:
                try:
                    logout_button = self.driver.find_element(By.XPATH, selector)
                    logout_button.click()
                    time.sleep(3)
                    break
                except:
                    continue
            
            self.logged_in = False
            print("✅ Logged out successfully")
            return {'success': True, 'message': 'Logout successful'}
            
        except Exception as e:
            print(f"❌ Logout error: {e}")
            return {'success': False, 'message': str(e)}
    
    def close(self):
        """Close Chrome driver"""
        try:
            if self.driver:
                self.driver.quit()
                self.driver = None
                print("🔒 Chrome driver closed")
        except Exception as e:
            print(f"❌ Close error: {e}")
    
    def get_status(self) -> Dict:
        """Get current automation status"""
        return {
            'driver_active': self.driver is not None,
            'logged_in': self.logged_in,
            'username': self.username,
            'current_url': self.current_url or self.driver.current_url if self.driver else None,
            'headless': self.headless
        }

# Example usage and testing
def test_chrome_automation():
    """Test Chrome automation functionality"""
    automation = ChromeAutomation(headless=False)
    
    try:
        # Setup Chrome
        if not automation.setup_chrome():
            print("❌ Chrome setup failed")
            return
        
        # Navigate to Betika
        if not automation.navigate_to_betika():
            print("❌ Navigation failed")
            return
        
        # Login (would need real credentials)
        # result = automation.login_to_betika("username", "password")
        # if not result['success']:
        #     print(f"❌ Login failed: {result['message']}")
        #     return
        
        print("✅ Chrome automation test completed")
        
    finally:
        automation.close()

if __name__ == "__main__":
    test_chrome_automation()
