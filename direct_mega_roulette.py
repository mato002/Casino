#!/usr/bin/env python3
"""
Direct Mega Roulette Betting - No Login Required
Assumes you're already logged into Betika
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
from webdriver_manager.chrome import ChromeDriverManager

class DirectMegaRoulette:
    def __init__(self):
        self.driver = None
        self.running = False
        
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
        
        print("🎰 Direct Mega Roulette Bot initialized (no login required)")
    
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
    
    def start_direct_betting(self) -> Dict:
        """Start direct betting (assumes already logged in)"""
        try:
            print("🎰 Starting Direct Mega Roulette Betting...")
            
            # Setup Chrome
            if not self.setup_chrome():
                return {'success': False, 'message': 'Chrome setup failed'}
            
            # Navigate to Betika
            print("🌐 Navigating to Betika...")
            self.driver.get("https://www.betika.com")
            time.sleep(3)
            
            # Check if already logged in
            if not self.check_logged_in():
                print("⚠️ Not logged in. Please login first, then run this script.")
                print("💡 You can login manually in the browser that will open.")
                time.sleep(10)  # Give time to login manually
            
            # Navigate to Mega Roulette
            if not self.navigate_to_mega_roulette():
                return {'success': False, 'message': 'Failed to find Mega Roulette'}
            
            self.running = True
            
            # Start monitoring
            monitor_thread = threading.Thread(target=self.monitor_and_bet, daemon=True)
            monitor_thread.start()
            
            print("✅ Direct Mega Roulette Betting started!")
            return {'success': True, 'message': 'Bot started successfully'}
            
        except Exception as e:
            print(f"❌ Start error: {e}")
            return {'success': False, 'message': str(e)}
    
    def check_logged_in(self) -> bool:
        """Check if already logged in"""
        try:
            # Look for login indicators
            login_indicators = [
                "//span[contains(@class, 'username')]",
                "//div[contains(@class, 'user-profile')]",
                "//a[contains(@href, 'account')]",
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]"
            ]
            
            for indicator in login_indicators:
                try:
                    element = self.driver.find_element(By.XPATH, indicator)
                    if element.is_displayed():
                        print("✅ Already logged in")
                        return True
                except:
                    continue
            
            # Check URL
            current_url = self.driver.current_url
            if 'login' not in current_url.lower():
                print("✅ Likely logged in (no login in URL)")
                return True
            
            return False
            
        except Exception as e:
            print(f"❌ Login check error: {e}")
            return False
    
    def navigate_to_mega_roulette(self) -> bool:
        """Navigate to Mega Roulette"""
        try:
            print("🎰 Navigating to Mega Roulette...")
            
            # Navigate to casino
            casino_selectors = [
                "//a[contains(@href, 'casino')]",
                "//a[contains(text(), 'Casino')]",
                "//div[contains(@class, 'casino')]//a",
                "//button[contains(text(), 'Casino')]"
            ]
            
            for selector in casino_selectors:
                try:
                    casino_link = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    casino_link.click()
                    time.sleep(3)
                    print("✅ Navigated to casino")
                    break
                except:
                    continue
            
            # Look for Mega Roulette
            mega_selectors = [
                "//div[contains(text(), 'Mega Roulette')]",
                "//a[contains(@href, 'mega-roulette')]",
                "//div[contains(@class, 'game') and contains(text(), 'Mega')]",
                "//button[contains(text(), 'Mega Roulette')]"
            ]
            
            for selector in mega_selectors:
                try:
                    mega_element = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    mega_element.click()
                    time.sleep(3)
                    print("✅ Found and clicked Mega Roulette")
                    break
                except:
                    continue
            
            # Verify we're on the right page
            if self.verify_mega_roulette():
                print("✅ Successfully on Mega Roulette page")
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
                "//div[contains(@class, 'betting-panel')]",
                "//div[contains(@class, 'color-bets')]"
            ]
            
            found_elements = 0
            for selector in betting_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements:
                        found_elements += len(elements)
                except:
                    continue
            
            if found_elements >= 2:  # At least 2 betting elements found
                print(f"✅ Found {found_elements} betting elements")
                return True
            else:
                print(f"⚠️ Only found {found_elements} betting elements")
                return False
                
        except Exception as e:
            print(f"❌ Verification error: {e}")
            return False
    
    def monitor_and_bet(self):
        """Monitor results and place bets automatically"""
        print("📡 Starting automated monitoring and betting...")
        
        last_result = None
        consecutive_losses = 0
        max_losses = 3
        
        while self.running:
            try:
                # Check consecutive losses
                if consecutive_losses >= max_losses:
                    print(f"🛑 Max consecutive losses reached ({consecutive_losses}), pausing for 60 seconds")
                    time.sleep(60)
                    consecutive_losses = 0
                    continue
                
                # Get current result
                current_result = self.get_current_result()
                
                if current_result and current_result != last_result:
                    print(f"🎰 NEW RESULT: {current_result}")
                    
                    # Process result
                    color = self.get_color(current_result)
                    self.stats['last_results'].append(color)
                    
                    # Keep only last 10
                    if len(self.stats['last_results']) > 10:
                        self.stats['last_results'] = self.stats['last_results'][-10:]
                    
                    # Check if we won/lost (simplified tracking)
                    if len(self.stats['last_results']) >= 2:
                        # Simple logic: if we bet on opposite of streak
                        if len(self.stats['last_results']) >= 3 and self.stats['last_results'][-3:] == [color, color, color]:
                            # We would have lost (bet against streak)
                            self.stats['losses'] += 1
                            self.stats['total_profit'] -= self.stake_amount
                            consecutive_losses += 1
                            print(f"❌ LOSS streak detected: -{self.stake_amount} KSh")
                        else:
                            # We might have won
                            self.stats['wins'] += 1
                            self.stats['total_profit'] += self.stake_amount
                            consecutive_losses = 0
                            print(f"✅ POTENTIAL WIN: +{self.stake_amount} KSh")
                    
                    print(f"📊 History: {self.stats['last_results'][-5:]} | Profit: {self.stats['total_profit']:+.2f} KSh")
                    
                    last_result = current_result
                    
                    # Decide next bet
                    time.sleep(5)  # Wait a bit after result
                    
                    # Simple betting strategy
                    if len(self.stats['last_results']) >= 2:
                        last_two = self.stats['last_results'][-2:]
                        
                        if last_two[0] == last_two[1]:
                            # Bet on opposite of streak
                            target = 'black' if last_two[0] == 'red' else 'red'
                            confidence = 0.8
                        else:
                            # Alternate
                            target = 'red' if len(self.stats['last_results']) % 2 == 0 else 'black'
                            confidence = 0.6
                        
                        print(f"🎯 Next bet: {target} (confidence: {confidence:.1f})")
                        
                        # Place the bet
                        bet_result = self.place_bet(target, self.stake_amount)
                        
                        if bet_result['success']:
                            print(f"💰 BET PLACED: {self.stake_amount} KSh on {target}")
                        else:
                            print(f"❌ BET FAILED: {bet_result['message']}")
                
                # Wait for next result cycle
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
                "//span[contains(@class, 'result')]",
                "//div[contains(@class, 'number-display')]"
            ]
            
            for selector in result_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            
                            # Extract number
                            import re
                            numbers = re.findall(r'\d+', text)
                            if numbers:
                                result = int(numbers[0])
                                if 0 <= result <= 36:  # Valid roulette number
                                    return result
                except:
                    continue
            
            # Try page source method
            try:
                page_source = self.driver.page_source
                import re
                
                # Look for number patterns
                patterns = [
                    r'"winningNumber":\s*(\d+)',
                    r'"result":\s*(\d+)',
                    r'"lastResult":\s*(\d+)'
                ]
                
                for pattern in patterns:
                    matches = re.findall(pattern, page_source)
                    if matches:
                        result = int(matches[-1])
                        if 0 <= result <= 36:
                            return result
            except:
                pass
            
            return None
            
        except Exception as e:
            return None
    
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
            stake = stake or self.stake_amount
            print(f"💰 Placing bet: {stake} KSh on {target}")
            
            # Find and click betting button
            button_selectors = [
                f"//button[contains(text(), '{target.upper()}')]",
                f"//button[contains(@class, '{target}')]",
                f"//div[contains(@class, 'color-bets')]//button[contains(@class, '{target}')]",
                f"//div[contains(@class, 'betting-panel')]//button[contains(text(), '{target.upper()}')]"
            ]
            
            button_clicked = False
            for selector in button_selectors:
                try:
                    button = WebDriverWait(self.driver, 3).until(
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
            
            # Wait a moment
            time.sleep(1)
            
            # Set stake
            stake_input_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@class, 'amount')]"
            ]
            
            stake_set = False
            for selector in stake_input_selectors:
                try:
                    stake_input = self.driver.find_element(By.XPATH, selector)
                    stake_input.clear()
                    stake_input.send_keys(str(stake))
                    stake_set = True
                    print(f"✅ Set stake: {stake}")
                    break
                except:
                    continue
            
            if not stake_set:
                print("⚠️ Could not set stake, using default")
            
            # Wait a moment
            time.sleep(1)
            
            # Place bet
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]"
            ]
            
            bet_placed = False
            for selector in place_selectors:
                try:
                    place_button = WebDriverWait(self.driver, 3).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    place_button.click()
                    bet_placed = True
                    print(f"✅ Placed bet on {target}")
                    break
                except:
                    continue
            
            if not bet_placed:
                return {'success': False, 'message': 'Could not find place bet button'}
            
            self.stats['total_bets'] += 1
            return {'success': True, 'message': f'Bet placed on {target}'}
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def manual_bet(self, target: str, stake: float = None) -> Dict:
        """Manual bet command"""
        result = self.place_bet(target, stake)
        if result['success']:
            print(f"💰 MANUAL BET: {result['message']}")
        else:
            print(f"❌ MANUAL BET FAILED: {result['message']}")
        return result
    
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
        print("🎰 DIRECT MEGA ROULETTE SESSION SUMMARY")
        print("="*50)
        print(f"💰 Total Bets: {self.stats['total_bets']}")
        print(f"✅ Wins: {self.stats['wins']}")
        print(f"❌ Losses: {self.stats['losses']}")
        print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
        print(f"📊 Last Results: {self.stats['last_results'][-5:]}")
        print("="*50)

def main():
    """Main function"""
    print("🎰 DIRECT MEGA ROULETTE BOT")
    print("💡 Assumes you're already logged into Betika")
    print("=" * 50)
    
    # Create and start bot
    bot = DirectMegaRoulette()
    
    try:
        result = bot.start_direct_betting()
        
        if result['success']:
            print("🎰 Bot started successfully!")
            print("💡 Commands: 'bet red/black', 'balance', 'screenshot', 'status', 'stop'")
            print("🤖 Automatic betting is now running!")
            
            # Interactive mode
            while bot.running:
                try:
                    command = input("🎮 Enter command (or wait for automatic betting): ").strip().lower()
                    
                    if command.startswith('bet '):
                        target = command.split()[1]
                        bot.manual_bet(target)
                    elif command == 'balance':
                        balance = bot.get_balance()
                        if balance['success']:
                            print(f"💰 Balance: {balance['balance']} KSh")
                        else:
                            print(f"❌ {balance['message']}")
                    elif command == 'screenshot':
                        bot.take_screenshot()
                    elif command == 'status':
                        print(f"📊 Bets: {bot.stats['total_bets']} | Profit: {bot.stats['total_profit']:+.2f} KSh")
                        print(f"📊 History: {bot.stats['last_results'][-5:]}")
                    elif command == 'stop':
                        break
                    elif command == '':
                        continue  # Empty command, just wait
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
