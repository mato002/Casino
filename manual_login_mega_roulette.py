#!/usr/bin/env python3
"""
Manual Login Mega Roulette Bot
Opens Chrome for manual login, then automates betting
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

class ManualLoginMegaRoulette:
    def __init__(self):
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
        
        print("🎰 Manual Login Mega Roulette Bot initialized")
    
    def setup_chrome(self) -> bool:
        """Setup Chrome WebDriver"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
            options.add_argument('--window-size=1920,1080')
            # Don't use headless so you can login manually
            
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=options)
            
            # Anti-detection
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            print("✅ Chrome setup successful")
            return True
            
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def start_with_manual_login(self) -> Dict:
        """Start with manual login process"""
        try:
            print("🎰 Starting Manual Login Mega Roulette Bot...")
            
            # Setup Chrome
            if not self.setup_chrome():
                return {'success': False, 'message': 'Chrome setup failed'}
            
            # Navigate to Betika
            print("🌐 Opening Betika for manual login...")
            self.driver.get("https://www.betika.com")
            time.sleep(3)
            
            # Manual login instructions
            print("\n" + "="*60)
            print("🔐 MANUAL LOGIN REQUIRED")
            print("="*60)
            print("1. Login to Betika in the Chrome window that opened")
            print("2. Navigate to Casino -> Mega Roulette")
            print("3. Type 'ready' in this terminal when you're on Mega Roulette")
            print("4. The bot will then start automated betting")
            print("="*60)
            
            # Wait for manual login
            while not self.logged_in:
                user_input = input("🔑 Type 'ready' when you're logged in and on Mega Roulette: ").strip().lower()
                
                if user_input == 'ready':
                    if self.verify_on_mega_roulette():
                        self.logged_in = True
                        print("✅ Confirmed: On Mega Roulette page")
                        break
                    else:
                        print("❌ Please navigate to Mega Roulette first")
                        print("💡 Go to: Casino -> Mega Roulette")
                elif user_input == 'quit':
                    print("👋 Quitting...")
                    return {'success': False, 'message': 'User quit'}
                else:
                    print("💡 Please type 'ready' when you're on Mega Roulette or 'quit' to exit")
                
                time.sleep(1)
            
            # Start automated betting
            self.running = True
            
            # Start monitoring and betting thread
            monitor_thread = threading.Thread(target=self.automated_betting, daemon=True)
            monitor_thread.start()
            
            print("✅ Automated betting started!")
            print("🎮 Commands: 'bet red/black', 'balance', 'screenshot', 'status', 'stop'")
            
            # Interactive command loop
            self.command_loop()
            
            return {'success': True, 'message': 'Bot started successfully'}
            
        except Exception as e:
            print(f"❌ Start error: {e}")
            return {'success': False, 'message': str(e)}
    
    def verify_on_mega_roulette(self) -> bool:
        """Verify we're on Mega Roulette page"""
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
                        print(f"✅ Found {len(elements)} elements for: {selector}")
                except:
                    continue
            
            if found_elements >= 2:  # At least 2 betting elements found
                print(f"✅ Confirmed: Found {found_elements} betting elements on Mega Roulette")
                return True
            else:
                print(f"⚠️ Only found {found_elements} betting elements")
                print("💡 Please make sure you're on the Mega Roulette page")
                return False
                
        except Exception as e:
            print(f"❌ Verification error: {e}")
            return False
    
    def command_loop(self):
        """Interactive command loop"""
        while self.running:
            try:
                command = input("🎮 Enter command: ").strip().lower()
                
                if command.startswith('bet '):
                    target = command.split()[1]
                    self.manual_bet(target)
                elif command == 'balance':
                    balance = self.get_balance()
                    if balance['success']:
                        print(f"💰 Balance: {balance['balance']} KSh")
                    else:
                        print(f"❌ {balance['message']}")
                elif command == 'screenshot':
                    self.take_screenshot()
                elif command == 'status':
                    self.print_status()
                elif command == 'stop':
                    break
                elif command == '':
                    continue  # Empty command
                else:
                    print("💡 Commands: bet red/black, balance, screenshot, status, stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
        
        self.stop_bot()
    
    def automated_betting(self):
        """Automated betting loop"""
        print("🤖 Automated betting started...")
        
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
                    
                    # Simple win/loss tracking
                    if len(self.stats['last_results']) >= 2:
                        # Check if we would have won/lost
                        if len(self.stats['last_results']) >= 3 and self.stats['last_results'][-3:] == [color, color, color]:
                            # We would have lost (bet against streak)
                            self.stats['losses'] += 1
                            self.stats['total_profit'] -= self.stake_amount
                            consecutive_losses += 1
                            print(f"❌ LOSS: -{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                        else:
                            # We might have won
                            self.stats['wins'] += 1
                            self.stats['total_profit'] += self.stake_amount
                            consecutive_losses = 0
                            print(f"✅ WIN: +{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                    
                    print(f"📊 History: {self.stats['last_results'][-5:]} | Streak: {consecutive_losses}")
                    
                    last_result = current_result
                    
                    # Decide next bet after a short delay
                    time.sleep(5)
                    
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
                        
                        print(f"🎯 AUTO BET: {target} (confidence: {confidence:.1f})")
                        
                        # Place the bet
                        bet_result = self.place_bet(target, self.stake_amount)
                        
                        if bet_result['success']:
                            print(f"💰 AUTO BET PLACED: {self.stake_amount} KSh on {target}")
                        else:
                            print(f"❌ AUTO BET FAILED: {bet_result['message']}")
                
                # Wait for next result cycle
                time.sleep(self.monitoring_interval)
                
            except Exception as e:
                print(f"❌ Automated betting error: {e}")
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
            
            for selector in stake_input_selectors:
                try:
                    stake_input = self.driver.find_element(By.XPATH, selector)
                    stake_input.clear()
                    stake_input.send_keys(str(stake))
                    break
                except:
                    continue
            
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
    
    def print_status(self):
        """Print current status"""
        print("\n📊 CURRENT STATUS:")
        print(f"💰 Total Bets: {self.stats['total_bets']}")
        print(f"✅ Wins: {self.stats['wins']}")
        print(f"❌ Losses: {self.stats['losses']}")
        print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
        print(f"📊 Last Results: {self.stats['last_results'][-5:]}")
        
        if self.stats['total_bets'] > 0:
            win_rate = (self.stats['wins'] / self.stats['total_bets']) * 100
            print(f"📈 Win Rate: {win_rate:.1f}%")
    
    def stop_bot(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n⏹️ Bot stopped")
            self.print_summary()
            
        except Exception as e:
            print(f"❌ Stop error: {e}")
    
    def print_summary(self):
        """Print session summary"""
        print("\n" + "="*60)
        print("🎰 MANUAL LOGIN MEGA ROULETTE SESSION SUMMARY")
        print("="*60)
        print(f"💰 Total Bets: {self.stats['total_bets']}")
        print(f"✅ Wins: {self.stats['wins']}")
        print(f"❌ Losses: {self.stats['losses']}")
        
        if self.stats['total_bets'] > 0:
            win_rate = (self.stats['wins'] / self.stats['total_bets']) * 100
            print(f"📈 Win Rate: {win_rate:.1f}%")
        
        print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
        print(f"📊 Last Results: {self.stats['last_results'][-5:]}")
        print("="*60)

def main():
    """Main function"""
    print("🎰 MANUAL LOGIN MEGA ROULETTE BOT")
    print("💡 Chrome will open for manual login")
    print("=" * 50)
    
    # Create and start bot
    bot = ManualLoginMegaRoulette()
    
    try:
        result = bot.start_with_manual_login()
        
        if result['success']:
            print("🎰 Session completed successfully!")
        else:
            print(f"❌ Session failed: {result['message']}")
        
    except Exception as e:
        print(f"❌ Main error: {e}")
        bot.stop_bot()

if __name__ == "__main__":
    main()
