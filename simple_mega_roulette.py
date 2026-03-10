#!/usr/bin/env python3
"""
Simple Mega Roulette Automation
Works with standard Chrome WebDriver
"""

import time
import threading
from typing import Optional, Dict
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from webdriver_manager.chrome import ChromeDriverManager

class SimpleMegaRoulette:
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Configuration
        self.stake_amount = 50
        self.monitoring_interval = 25
        
        # Stats
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0,
            'last_results': []
        }
        
        print("🎰 Simple Mega Roulette Bot initialized")
    
    def setup_chrome(self) -> bool:
        """Setup Chrome WebDriver"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
            options.add_argument('--window-size=1920,1080')
            
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=options)
            
            # Anti-detection
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            print("✅ Chrome setup successful")
            return True
            
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def start_bot(self) -> Dict:
        """Start the bot"""
        try:
            print("🎰 Starting Simple Mega Roulette Bot...")
            
            # Setup Chrome
            if not self.setup_chrome():
                return {'success': False, 'message': 'Chrome setup failed'}
            
            # Navigate to Betika
            print("🌐 Navigating to Betika...")
            self.driver.get("https://www.betika.com")
            time.sleep(3)
            
            # Login
            if not self.login():
                return {'success': False, 'message': 'Login failed'}
            
            # Navigate to Mega Roulette
            if not self.navigate_to_mega_roulette():
                return {'success': False, 'message': 'Failed to find Mega Roulette'}
            
            self.running = True
            
            # Start monitoring
            monitor_thread = threading.Thread(target=self.monitor_results, daemon=True)
            monitor_thread.start()
            
            print("✅ Simple Mega Roulette Bot started!")
            return {'success': True, 'message': 'Bot started successfully'}
            
        except Exception as e:
            print(f"❌ Start error: {e}")
            return {'success': False, 'message': str(e)}
    
    def login(self) -> bool:
        """Login to Betika"""
        try:
            print(f"🔐 Logging in as {self.username}...")
            
            # Look for login button
            login_selectors = [
                "//button[contains(text(), 'Login')]",
                "//a[contains(@href, 'login')]",
                "//div[contains(@class, 'login')]//button"
            ]
            
            for selector in login_selectors:
                try:
                    login_button = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    login_button.click()
                    time.sleep(2)
                    break
                except:
                    continue
            
            # Enter username
            username_selectors = [
                "//input[@name='username']",
                "//input[@type='text']",
                "//input[contains(@placeholder, 'username')]"
            ]
            
            for selector in username_selectors:
                try:
                    username_input = WebDriverWait(self.driver, 5).until(
                        EC.presence_of_element_located((By.XPATH, selector))
                    )
                    username_input.clear()
                    username_input.send_keys(self.username)
                    break
                except:
                    continue
            
            # Enter password
            password_selectors = [
                "//input[@name='password']",
                "//input[@type='password']",
                "//input[contains(@placeholder, 'password')]"
            ]
            
            for selector in password_selectors:
                try:
                    password_input = self.driver.find_element(By.XPATH, selector)
                    password_input.clear()
                    password_input.send_keys(self.password)
                    break
                except:
                    continue
            
            # Submit login
            submit_selectors = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'Sign In')]"
            ]
            
            for selector in submit_selectors:
                try:
                    submit_button = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    submit_button.click()
                    break
                except:
                    continue
            
            time.sleep(5)
            
            # Check if login successful
            if "dashboard" in self.driver.current_url.lower() or "home" in self.driver.current_url.lower():
                self.logged_in = True
                print(f"✅ Successfully logged in as {self.username}")
                return True
            else:
                print("❌ Login failed - check credentials")
                return False
                
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False
    
    def navigate_to_mega_roulette(self) -> bool:
        """Navigate to Mega Roulette"""
        try:
            print("🎰 Navigating to Mega Roulette...")
            
            # Navigate to casino
            casino_selectors = [
                "//a[contains(@href, 'casino')]",
                "//a[contains(text(), 'Casino')]",
                "//div[contains(@class, 'casino')]//a"
            ]
            
            for selector in casino_selectors:
                try:
                    casino_link = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    casino_link.click()
                    time.sleep(3)
                    break
                except:
                    continue
            
            # Look for Mega Roulette
            mega_selectors = [
                "//div[contains(text(), 'Mega Roulette')]",
                "//a[contains(@href, 'mega-roulette')]",
                "//div[contains(@class, 'game') and contains(text(), 'Mega')]"
            ]
            
            for selector in mega_selectors:
                try:
                    mega_element = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    mega_element.click()
                    time.sleep(3)
                    break
                except:
                    continue
            
            # Verify we're on the right page
            if self.verify_mega_roulette():
                print("✅ Successfully navigated to Mega Roulette")
                return True
            else:
                print("⚠️ Could not verify Mega Roulette page, but continuing...")
                return True
                
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def verify_mega_roulette(self) -> bool:
        """Verify we're on Mega Roulette"""
        try:
            # Look for betting elements
            betting_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'GREEN')]",
                "//div[contains(@class, 'betting-panel')]"
            ]
            
            for selector in betting_selectors:
                try:
                    element = self.driver.find_element(By.XPATH, selector)
                    if element.is_displayed():
                        return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            return False
    
    def monitor_results(self):
        """Monitor for new results"""
        print("📡 Starting result monitoring...")
        
        last_result = None
        
        while self.running:
            try:
                # Try to get current result
                result = self.get_current_result()
                
                if result and result != last_result:
                    print(f"🎰 NEW RESULT: {result}")
                    self.process_result(result)
                    last_result = result
                
                time.sleep(self.monitoring_interval)
                
            except Exception as e:
                print(f"❌ Monitoring error: {e}")
                time.sleep(5)
    
    def get_current_result(self) -> Optional[int]:
        """Get current result"""
        try:
            # Look for result in multiple ways
            result_selectors = [
                "//div[contains(@class, 'winning-number')]",
                "//div[contains(@class, 'result-number')]",
                "//div[contains(@class, 'last-result')]",
                "//span[contains(@class, 'result')]"
            ]
            
            for selector in result_selectors:
                try:
                    element = self.driver.find_element(By.XPATH, selector)
                    text = element.text.strip()
                    
                    # Extract number
                    import re
                    numbers = re.findall(r'\d+', text)
                    if numbers:
                        return int(numbers[0])
                except:
                    continue
            
            return None
            
        except Exception as e:
            return None
    
    def process_result(self, result: int):
        """Process the result"""
        color = self.get_color(result)
        self.stats['last_results'].append(color)
        
        # Keep only last 10
        if len(self.stats['last_results']) > 10:
            self.stats['last_results'] = self.stats['last_results'][-10:]
        
        print(f"📊 Result: {result} ({color}) | History: {self.stats['last_results'][-5:]}")
    
    def get_color(self, number: int) -> str:
        """Get color for number"""
        if number == 0:
            return 'green'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def place_bet(self, target: str, stake: float = None) -> Dict:
        """Place a bet"""
        try:
            if not self.logged_in:
                return {'success': False, 'message': 'Not logged in'}
            
            stake = stake or self.stake_amount
            print(f"💰 Placing bet: {stake} KSh on {target}")
            
            # Find and click betting button
            button_selectors = [
                f"//button[contains(text(), '{target.upper()}')]",
                f"//button[contains(@class, '{target}')]",
                f"//div[contains(@class, 'color-bets')]//button[contains(@class, '{target}')]"
            ]
            
            button_clicked = False
            for selector in button_selectors:
                try:
                    button = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    button.click()
                    button_clicked = True
                    print(f"✅ Clicked {target} button")
                    break
                except:
                    continue
            
            if not button_clicked:
                return {'success': False, 'message': f'Could not find {target} button'}
            
            # Set stake
            stake_input_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]"
            ]
            
            for selector in stake_input_selectors:
                try:
                    stake_input = self.driver.find_element(By.XPATH, selector)
                    stake_input.clear()
                    stake_input.send_keys(str(stake))
                    print(f"✅ Set stake: {stake}")
                    break
                except:
                    continue
            
            # Place bet
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]"
            ]
            
            for selector in place_selectors:
                try:
                    place_button = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    place_button.click()
                    print(f"✅ Placed bet on {target}")
                    break
                except:
                    continue
            
            self.stats['total_bets'] += 1
            return {'success': True, 'message': f'Bet placed on {target}'}
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def take_screenshot(self, filename: str = None) -> str:
        """Take screenshot"""
        try:
            if not filename:
                filename = f"mega_roulette_{int(time.time())}.png"
            
            self.driver.save_screenshot(filename)
            print(f"📸 Screenshot saved: {filename}")
            return filename
            
        except Exception as e:
            print(f"❌ Screenshot error: {e}")
            return None
    
    def get_balance(self) -> Dict:
        """Get balance"""
        try:
            balance_selectors = [
                "//span[contains(@class, 'balance')]",
                "//div[contains(@class, 'balance')]",
                "//span[contains(text(), 'KSh')]"
            ]
            
            for selector in balance_selectors:
                try:
                    element = self.driver.find_element(By.XPATH, selector)
                    text = element.text.strip()
                    
                    # Extract number
                    import re
                    numbers = re.findall(r'[\d,]+', text)
                    if numbers:
                        balance = float(numbers[0].replace(',', ''))
                        return {'success': True, 'balance': balance, 'text': text}
                except:
                    continue
            
            return {'success': False, 'message': 'Balance not found'}
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def stop_bot(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("⏹️ Bot stopped")
            self.print_summary()
            
        except Exception as e:
            print(f"❌ Stop error: {e}")
    
    def print_summary(self):
        """Print session summary"""
        print("\n" + "="*50)
        print("🎰 MEGA ROULETTE SESSION SUMMARY")
        print("="*50)
        print(f"💰 Total Bets: {self.stats['total_bets']}")
        print(f"✅ Wins: {self.stats['wins']}")
        print(f"❌ Losses: {self.stats['losses']}")
        print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
        print(f"📊 Last Results: {self.stats['last_results'][-5:]}")
        print("="*50)

def main():
    """Main function"""
    print("🎰 SIMPLE MEGA ROULETTE BOT")
    print("=" * 40)
    
    # Get credentials
    username = input("Enter Betika username: ").strip()
    password = input("Enter Betika password: ").strip()
    
    if not username or not password:
        print("❌ Username and password required")
        return
    
    # Create and start bot
    bot = SimpleMegaRoulette(username, password)
    
    try:
        result = bot.start_bot()
        
        if result['success']:
            print("🎰 Bot started successfully!")
            print("💡 Commands: 'bet red/black', 'balance', 'screenshot', 'stop'")
            
            # Interactive mode
            while bot.running:
                try:
                    command = input("🎮 Enter command: ").strip().lower()
                    
                    if command.startswith('bet '):
                        target = command.split()[1]
                        bet_result = bot.place_bet(target)
                        print(f"📊 {bet_result['message']}")
                    elif command == 'balance':
                        balance = bot.get_balance()
                        if balance['success']:
                            print(f"💰 Balance: {balance['balance']} KSh")
                        else:
                            print(f"❌ {balance['message']}")
                    elif command == 'screenshot':
                        bot.take_screenshot()
                    elif command == 'status':
                        print(f"📊 Bets: {bot.stats['total_bets']} | Results: {bot.stats['last_results'][-5:]}")
                    elif command == 'stop':
                        break
                    else:
                        print("💡 Commands: bet red/black, balance, screenshot, status, stop")
                        
                except KeyboardInterrupt:
                    break
                except Exception as e:
                    print(f"❌ Command error: {e}")
        
        bot.stop_bot()
        
    except Exception as e:
        print(f"❌ Main error: {e}")
        bot.stop_bot()

if __name__ == "__main__":
    main()
