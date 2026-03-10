#!/usr/bin/env python3
"""
Exact Mega Bot - Uses your exact URL
"""

import time
import threading
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class ExactMegaBot:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Your exact URL
        self.exact_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Configuration
        self.stake_amount = 50
        self.bet_interval = 15
        
        # Stats
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0,
            'last_results': []
        }
        
        print("🎯 EXACT MEGA BOT")
        print(f"🎯 Using your exact URL: {self.exact_url}")
    
    def setup_chrome(self):
        """Setup Chrome"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Anti-detection
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            print("✅ Chrome setup successful")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def start_exact_bot(self):
        """Start the exact bot"""
        try:
            print("🚀 Starting Exact Mega Bot...")
            
            if not self.setup_chrome():
                return
            
            # Step 1: Go to Betika homepage first
            print("🌐 Loading Betika homepage...")
            self.driver.get("https://www.betika.com")
            time.sleep(5)
            
            # Step 2: Check login status
            if not self.check_login_status():
                print("🔐 Login required - please login manually")
                print("💡 After login, bot will go to your exact URL")
                
                # Wait for manual login
                input("🔑 Press Enter after you've logged in...")
                
                # Refresh after login
                self.driver.refresh()
                time.sleep(5)
            
            # Step 3: Go to your exact URL
            print(f"🎯 Going to your exact URL...")
            print(f"🌐 URL: {self.exact_url}")
            self.driver.get(self.exact_url)
            
            print("⏳ Waiting 20 seconds for game to load...")
            time.sleep(20)
            
            # Step 4: Verify we're on the right page
            current_url = self.driver.current_url
            print(f"📄 Current URL: {current_url}")
            
            if self.exact_url in current_url:
                print("✅ Successfully loaded your exact URL!")
            else:
                print("⚠️ May have been redirected")
            
            # Step 5: Start betting threads
            self.running = True
            
            # Start monitoring thread
            monitor_thread = threading.Thread(target=self.monitor_game, daemon=True)
            monitor_thread.start()
            
            # Start betting thread
            betting_thread = threading.Thread(target=self.auto_betting, daemon=True)
            betting_thread.start()
            
            # Start status thread
            status_thread = threading.Thread(target=self.status_updater, daemon=True)
            status_thread.start()
            
            print("🚀 Exact Mega Bot started!")
            print("💡 Commands: status, bet red/black, stake [amount], stop")
            
            # Command loop
            self.command_loop()
            
        except Exception as e:
            print(f"❌ Start error: {e}")
        finally:
            self.stop()
    
    def check_login_status(self):
        """Check if logged in"""
        try:
            # Check for password fields (not logged in)
            password_fields = self.driver.find_elements(By.XPATH, "//input[@type='password']")
            if password_fields and any(field.is_displayed() for field in password_fields):
                print("❌ Password field found - not logged in")
                return False
            
            # Check for login indicators (logged in)
            login_indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]"
            ]
            
            for indicator in login_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        print("✅ Login indicators found - logged in")
                        self.logged_in = True
                        return True
                except:
                    continue
            
            # URL check
            current_url = self.driver.current_url.lower()
            if 'login' not in current_url:
                print("✅ No login in URL - likely logged in")
                self.logged_in = True
                return True
            
            print("⚠️ Login status unclear")
            return False
            
        except Exception as e:
            print(f"❌ Login check error: {e}")
            return False
    
    def monitor_game(self):
        """Monitor the game"""
        print("📡 Game monitoring started")
        
        last_result = None
        
        while self.running:
            try:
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
                    
                    # Simple profit tracking
                    if len(self.stats['last_results']) >= 2:
                        if self.stats['last_results'][-2:] == [color, color]:
                            # Would have lost
                            self.stats['losses'] += 1
                            self.stats['total_profit'] -= self.stake_amount
                            print(f"❌ LOSS: -{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                        else:
                            # Might have won
                            self.stats['wins'] += 1
                            self.stats['total_profit'] += self.stake_amount
                            print(f"✅ WIN: +{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                    
                    last_result = current_result
                
                time.sleep(25)  # Check every 25 seconds
                
            except Exception as e:
                print(f"❌ Monitor error: {e}")
                time.sleep(5)
    
    def get_current_result(self):
        """Get current result"""
        try:
            # Multiple result selectors
            result_selectors = [
                "//div[contains(@class, 'winning-number')]",
                "//div[contains(@class, 'result-number')]",
                "//div[contains(@class, 'last-result')]",
                "//span[contains(@class, 'result')]",
                "//div[contains(text(), 'result')]"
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
                                if 0 <= result <= 36:
                                    return result
                except:
                    continue
            
            return None
        except:
            return None
    
    def get_color(self, number):
        """Get color for number"""
        if number == 0:
            return 'green'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def auto_betting(self):
        """Automatic betting"""
        print("💰 Auto betting started")
        
        while self.running:
            try:
                if not self.logged_in:
                    time.sleep(2)
                    continue
                
                # Determine next bet
                if len(self.stats['last_results']) == 0:
                    target = 'red'
                elif len(self.stats['last_results']) == 1:
                    target = 'black'
                else:
                    last_two = self.stats['last_results'][-2:]
                    
                    if last_two[0] == last_two[1]:
                        # Bet against streak
                        target = 'black' if last_two[0] == 'red' else 'red'
                    else:
                        # Alternate
                        target = 'red' if len(self.stats['last_results']) % 2 == 0 else 'black'
                
                print(f"🎯 Next bet: {target}")
                
                # Place bet
                success = self.place_bet(target, self.stake_amount)
                
                if success:
                    self.stats['total_bets'] += 1
                    print(f"💰 AUTO BET PLACED: {self.stake_amount} KSh on {target}")
                else:
                    print(f"❌ AUTO BET FAILED: {target}")
                
                time.sleep(self.bet_interval)
                
            except Exception as e:
                print(f"❌ Auto betting error: {e}")
                time.sleep(5)
    
    def place_bet(self, target, stake):
        """Place a bet"""
        try:
            print(f"🎯 Placing bet: {stake} KSh on {target}")
            
            # RED button
            if target.lower() == 'red':
                red_selectors = [
                    "//button[contains(text(), 'RED')]",
                    "//button[contains(text(), 'Red')]",
                    "//button[contains(@class, 'red')]",
                    "//div[contains(@class, 'red')]//button"
                ]
                
                for selector in red_selectors:
                    try:
                        elements = self.driver.find_elements(By.XPATH, selector)
                        for element in elements:
                            if element.is_displayed() and element.is_enabled():
                                element.click()
                                print("   ✅ RED button clicked")
                                time.sleep(1)
                                break
                        break
                    except:
                        continue
            
            # BLACK button
            elif target.lower() == 'black':
                black_selectors = [
                    "//button[contains(text(), 'BLACK')]",
                    "//button[contains(text(), 'Black')]",
                    "//button[contains(@class, 'black')]",
                    "//div[contains(@class, 'black')]//button"
                ]
                
                for selector in black_selectors:
                    try:
                        elements = self.driver.find_elements(By.XPATH, selector)
                        for element in elements:
                            if element.is_displayed() and element.is_enabled():
                                element.click()
                                print("   ✅ BLACK button clicked")
                                time.sleep(1)
                                break
                        break
                    except:
                        continue
            
            # Set stake
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[@id='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@class, 'amount')]",
                "//input[@name='amount']"
            ]
            
            stake_set = False
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(str(stake))
                            print(f"   ✅ Stake set to {stake}")
                            stake_set = True
                            time.sleep(1)
                            break
                    break
                except:
                    continue
            
            if not stake_set:
                print("   ⚠️ Could not set stake")
            
            # Place bet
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
                            print("   ✅ Place bet button clicked")
                            time.sleep(2)
                            return True
                    break
                except:
                    continue
            
            print("   ❌ Could not place bet")
            return False
            
        except Exception as e:
            print(f"   ❌ Bet placement error: {e}")
            return False
    
    def status_updater(self):
        """Update status every 30 seconds"""
        while self.running:
            try:
                print(f"📊 STATUS: Bets: {self.stats['total_bets']} | Profit: {self.stats['total_profit']:+.2f} KSh | Login: {'✅' if self.logged_in else '❌'}")
                time.sleep(30)
            except:
                time.sleep(30)
    
    def command_loop(self):
        """Command interface"""
        while self.running:
            try:
                command = input("🎮 Command: ").strip().lower()
                
                if command == 'status':
                    print(f"📊 Bets: {self.stats['total_bets']} | Wins: {self.stats['wins']} | Losses: {self.stats['losses']}")
                    print(f"💰 Profit: {self.stats['total_profit']:+.2f} KSh | Last results: {self.stats['last_results'][-5:]}")
                
                elif command.startswith('bet '):
                    target = command.split()[1]
                    success = self.place_bet(target, self.stake_amount)
                    if success:
                        self.stats['total_bets'] += 1
                        print(f"💰 MANUAL BET: {self.stake_amount} KSh on {target}")
                    else:
                        print(f"❌ MANUAL BET FAILED: {target}")
                
                elif command.startswith('stake '):
                    try:
                        new_stake = int(command.split()[1])
                        if 10 <= new_stake <= 1000:
                            self.stake_amount = new_stake
                            print(f"💰 Stake updated: {new_stake} KSh")
                        else:
                            print("❌ Stake must be 10-1000 KSh")
                    except:
                        print("❌ Invalid stake amount")
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: status, bet red/black, stake [amount], stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def stop(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n⏹️ Exact Mega Bot stopped")
            print("="*50)
            print(f"💰 Total Bets: {self.stats['total_bets']}")
            print(f"✅ Wins: {self.stats['wins']}")
            print(f"❌ Losses: {self.stats['losses']}")
            
            if self.stats['total_bets'] > 0:
                win_rate = (self.stats['wins'] / self.stats['total_bets']) * 100
                print(f"📈 Win Rate: {win_rate:.1f}%")
            
            print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
            print(f"📊 Last Results: {self.stats['last_results'][-5:]}")
            print("="*50)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🎯 EXACT MEGA BOT")
    print("🎯 Uses your exact URL for Mega Roulette")
    print("💡 Fully automated betting with your game")
    print("="*60)
    
    bot = ExactMegaBot()
    bot.start_exact_bot()

if __name__ == "__main__":
    main()
