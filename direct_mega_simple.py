#!/usr/bin/env python3
"""
Direct Mega Roulette - Simple & Fast
Minimal setup, maximum reliability
"""

import time
import threading
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

class DirectMegaSimple:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Configuration
        self.stake_amount = 50
        self.mega_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Stats
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0,
            'last_results': []
        }
        
        print("🎯 Direct Mega Roulette - Simple & Fast")
    
    def setup_chrome(self):
        """Simple Chrome setup"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--window-size=1920,1080')
            
            self.driver = webdriver.Chrome(options=options)
            print("✅ Chrome setup complete")
            return True
        except Exception as e:
            print(f"❌ Chrome error: {e}")
            return False
    
    def start(self):
        """Start the bot"""
        try:
            print("🚀 Starting Direct Mega Roulette...")
            
            if not self.setup_chrome():
                return
            
            # Navigate directly to Mega Roulette
            print(f"🎯 Navigating to Mega Roulette...")
            self.driver.get(self.mega_url)
            
            print("⏳ Loading Mega Roulette...")
            time.sleep(5)
            
            # Check if login needed
            if self.needs_login():
                print("🔐 Login required - please login in the browser")
                print("⏱️ Bot will start automatically after login")
                self.wait_for_login()
            else:
                print("✅ Already logged in")
                self.logged_in = True
            
            self.running = True
            
            # Start threads
            threading.Thread(target=self.monitor_results, daemon=True).start()
            threading.Thread(target=self.auto_bet, daemon=True).start()
            
            print("🚀 Bot started - working in background!")
            self.command_loop()
            
        except Exception as e:
            print(f"❌ Start error: {e}")
        finally:
            self.stop()
    
    def needs_login(self):
        """Check if login is needed"""
        try:
            # Look for password field
            password_fields = self.driver.find_elements(By.XPATH, "//input[@type='password']")
            return len(password_fields) > 0
        except:
            return True
    
    def wait_for_login(self):
        """Wait for user to login"""
        print("⏳ Waiting for login...")
        
        while not self.logged_in and self.running:
            try:
                if not self.needs_login():
                    self.logged_in = True
                    print("✅ Login detected!")
                    
                    # Make sure we're on Mega Roulette
                    if self.mega_url not in self.driver.current_url:
                        self.driver.get(self.mega_url)
                        time.sleep(3)
                    break
                
                time.sleep(3)
            except:
                time.sleep(3)
    
    def monitor_results(self):
        """Monitor for new results"""
        print("📡 Result monitoring started")
        
        last_result = None
        
        while self.running:
            try:
                if not self.logged_in:
                    time.sleep(2)
                    continue
                
                # Get result
                current_result = self.get_result()
                
                if current_result and current_result != last_result:
                    print(f"🎰 NEW RESULT: {current_result}")
                    
                    color = self.get_color(current_result)
                    self.stats['last_results'].append(color)
                    
                    if len(self.stats['last_results']) > 10:
                        self.stats['last_results'] = self.stats['last_results'][-10:]
                    
                    # Simple tracking
                    if len(self.stats['last_results']) >= 2:
                        if self.stats['last_results'][-2:] == [color, color]:
                            self.stats['losses'] += 1
                            self.stats['total_profit'] -= self.stake_amount
                            print(f"❌ Loss: -{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f}")
                        else:
                            self.stats['wins'] += 1
                            self.stats['total_profit'] += self.stake_amount
                            print(f"✅ Win: +{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f}")
                    
                    last_result = current_result
                
                time.sleep(25)  # Wait for next result
                
            except Exception as e:
                print(f"❌ Monitor error: {e}")
                time.sleep(5)
    
    def auto_bet(self):
        """Automatic betting"""
        print("💰 Auto betting started")
        
        while self.running:
            try:
                if not self.logged_in:
                    time.sleep(2)
                    continue
                
                if len(self.stats['last_results']) >= 2:
                    last_two = self.stats['last_results'][-2:]
                    
                    if last_two[0] == last_two[1]:
                        target = 'black' if last_two[0] == 'red' else 'red'
                    else:
                        target = 'red' if len(self.stats['last_results']) % 2 == 0 else 'black'
                    
                    print(f"🎯 Auto bet: {target}")
                    self.place_bet(target)
                
                time.sleep(20)  # Bet every 20 seconds
                
            except Exception as e:
                print(f"❌ Auto bet error: {e}")
                time.sleep(5)
    
    def get_result(self):
        """Get current result"""
        try:
            # Try multiple selectors
            selectors = [
                "//div[contains(@class, 'winning-number')]",
                "//div[contains(@class, 'result-number')]",
                "//div[contains(@class, 'last-result')]"
            ]
            
            for selector in selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            import re
                            numbers = re.findall(r'\d+', text)
                            if numbers:
                                return int(numbers[0])
                except:
                    continue
            
            return None
        except:
            return None
    
    def get_color(self, number):
        """Get color"""
        if number == 0:
            return 'green'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def place_bet(self, target):
        """Place a bet"""
        try:
            # Find button
            button_selectors = [
                f"//button[contains(text(), '{target.upper()}')]",
                f"//button[contains(@class, '{target}')]"
            ]
            
            for selector in button_selectors:
                try:
                    button = self.driver.find_element(By.XPATH, selector)
                    button.click()
                    print(f"✅ Clicked {target}")
                    break
                except:
                    continue
            
            time.sleep(1)
            
            # Set stake
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']"
            ]
            
            for selector in stake_selectors:
                try:
                    stake_input = self.driver.find_element(By.XPATH, selector)
                    stake_input.clear()
                    stake_input.send_keys(str(self.stake_amount))
                    break
                except:
                    continue
            
            time.sleep(1)
            
            # Place bet
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]"
            ]
            
            for selector in place_selectors:
                try:
                    place_button = self.driver.find_element(By.XPATH, selector)
                    place_button.click()
                    self.stats['total_bets'] += 1
                    print(f"💰 Bet placed: {self.stake_amount} KSh on {target}")
                    return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Bet error: {e}")
            return False
    
    def command_loop(self):
        """Command interface"""
        print("💡 Commands: status, screenshot, bet red/black/green, stop")
        
        while self.running:
            try:
                command = input("🎮 Command: ").strip().lower()
                
                if command == 'status':
                    print(f"📊 Bets: {self.stats['total_bets']} | Profit: {self.stats['total_profit']:+.2f} KSh")
                    print(f"📊 Wins: {self.stats['wins']} | Losses: {self.stats['losses']}")
                elif command == 'screenshot':
                    filename = f"mega_{int(time.time())}.png"
                    self.driver.save_screenshot(filename)
                    print(f"📸 Screenshot: {filename}")
                elif command.startswith('bet '):
                    target = command.split()[1]
                    self.place_bet(target)
                elif command == 'stop':
                    break
                elif command == '':
                    continue
                else:
                    print("💡 Commands: status, screenshot, bet red/black/green, stop")
                    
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
            
            print("\n⏹️ Bot stopped")
            print(f"💰 Final profit: {self.stats['total_profit']:+.2f} KSh")
            print(f"📊 Total bets: {self.stats['total_bets']}")
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🎯 DIRECT MEGA ROULETTE - SIMPLE & FAST")
    print("🚀 Auto-navigation to Mega Roulette")
    print("=" * 50)
    
    bot = DirectMegaSimple()
    bot.start()

if __name__ == "__main__":
    main()
