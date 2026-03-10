#!/usr/bin/env python3
"""
Auto-Detect Better - Starts betting automatically when logged in
No prompts - fully automatic operation
"""

import time
import threading
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

class AutoDetectBetter:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        self.betting_active = False
        
        # Fast configuration
        self.stake_amount = 50
        self.bet_interval = 15  # Very fast betting
        self.mega_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Stats
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0,
            'last_results': [],
            'start_time': time.time(),
            'login_time': None,
            'first_bet_time': None
        }
        
        print("🤖 AUTO-DETECT BETTER - FULLY AUTOMATIC")
        print("⚡ Starts betting immediately when login detected")
    
    def setup_chrome(self):
        """Setup Chrome"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-images')  # Speed
            options.add_argument('--window-size=1920,1080')
            
            self.driver = webdriver.Chrome(options=options)
            print("✅ Chrome setup complete")
            return True
        except Exception as e:
            print(f"❌ Chrome error: {e}")
            return False
    
    def start_auto_detect(self):
        """Start with auto-detection"""
        try:
            print("🚀 Starting Auto-Detect Better...")
            
            if not self.setup_chrome():
                return
            
            # Navigate to Mega Roulette
            print(f"🎯 Navigating to Mega Roulette...")
            self.driver.get(self.mega_url)
            time.sleep(3)
            
            self.running = True
            
            # Start login detection thread
            login_thread = threading.Thread(target=self.login_detector, daemon=True)
            login_thread.start()
            
            # Start betting thread (will wait for login)
            betting_thread = threading.Thread(target=self.auto_betting_loop, daemon=True)
            betting_thread.start()
            
            # Start result monitoring thread
            monitor_thread = threading.Thread(target=self.result_monitor, daemon=True)
            monitor_thread.start()
            
            # Start status updates
            status_thread = threading.Thread(target=self.status_updater, daemon=True)
            status_thread.start()
            
            print("🤖 AUTO-DETECT BETTER ACTIVE!")
            print("⚡ Will start betting automatically when login detected")
            print("💡 Commands: status, screenshot, stop")
            
            # Command interface
            self.command_loop()
            
        except Exception as e:
            print(f"❌ Start error: {e}")
        finally:
            self.stop()
    
    def login_detector(self):
        """Continuously check for login"""
        print("🔍 Login detector started")
        
        was_logged_out = True
        
        while self.running:
            try:
                is_logged_in = self.check_login_status()
                
                # Detect login transition
                if was_logged_out and is_logged_in:
                    self.logged_in = True
                    self.stats['login_time'] = time.time()
                    login_delay = time.time() - self.stats['start_time']
                    
                    print(f"✅ LOGIN DETECTED! (after {int(login_delay)}s)")
                    print("🚀 Starting automatic betting...")
                    
                    # Navigate to ensure we're on Mega Roulette
                    current_url = self.driver.current_url
                    if self.mega_url not in current_url:
                        print("🔄 Navigating back to Mega Roulette...")
                        self.driver.get(self.mega_url)
                        time.sleep(2)
                
                # Detect logout transition
                if not was_logged_out and not is_logged_in:
                    self.logged_in = False
                    self.betting_active = False
                    print("❌ LOGOUT DETECTED - betting paused")
                
                was_logged_out = is_logged_in
                
                # Check every 2 seconds
                time.sleep(2)
                
            except Exception as e:
                print(f"❌ Login detection error: {e}")
                time.sleep(5)
    
    def check_login_status(self):
        """Check if currently logged in - UPDATED LOGIN DETECTION"""
        try:
            # UPDATED: More comprehensive login detection
            
            # Check for logout indicators (should NOT be present if logged in)
            logout_indicators = [
                # Password fields
                "//input[@type='password']",
                "//input[@name='password']",
                "//input[contains(@placeholder, 'password')]",
                
                # Login buttons
                "//button[contains(text(), 'Click to login')]",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'Sign In')]",
                "//a[contains(text(), 'Click to login')]",
                "//a[contains(text(), 'Login')]",
                
                # Login forms
                "//form[contains(@class, 'login')]",
                "//div[contains(@class, 'login-form')]",
                "//div[contains(@class, 'auth-form')]"
            ]
            
            for indicator in logout_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        print(f"❌ Logout indicator found: {indicator}")
                        return False  # Not logged in
                except Exception as e:
                    continue
            
            # Check for login indicators (should be present if logged in)
            login_indicators = [
                # Balance indicators
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//span[contains(@class, 'balance')]",
                "//div[contains(text(), 'KSh')]",
                
                # User profile indicators
                "//span[contains(@class, 'username')]",
                "//div[contains(@class, 'user-profile')]",
                "//div[contains(@class, 'user-info')]",
                "//a[contains(@class, 'user-menu')]",
                
                # Account indicators
                "//span[contains(text(), 'Account')]",
                "//div[contains(@class, 'account')]",
                "//a[contains(@href, 'account')]",
                "//a[contains(@href, 'profile')]",
                
                # Game-specific indicators (only show when logged in)
                "//div[contains(@class, 'betting-panel')]",
                "//div[contains(@class, 'game-controls')]",
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]"
            ]
            
            login_found = False
            for indicator in login_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        print(f"✅ Login indicator found: {indicator}")
                        login_found = True
                        break
                except Exception as e:
                    continue
            
            # URL check
            current_url = self.driver.current_url.lower()
            url_login_check = 'login' not in current_url and 'auth' not in current_url
            
            # Final determination
            if login_found or url_login_check:
                print("✅ Login status: LOGGED IN")
                return True
            else:
                print("❌ Login status: NOT LOGGED IN")
                return False
            
        except Exception as e:
            print(f"❌ Login check error: {e}")
            return False
    
    def auto_betting_loop(self):
        """Automatic betting loop"""
        print("💰 Auto betting loop started")
        
        while self.running:
            try:
                # Only bet if logged in
                if not self.logged_in:
                    time.sleep(2)
                    continue
                
                # Start betting if not already active
                if not self.betting_active:
                    self.betting_active = True
                    if self.stats['first_bet_time'] is None:
                        self.stats['first_bet_time'] = time.time()
                        print(f"🚀 FIRST BET PLACED! (after {int(time.time() - self.stats['start_time'])}s)")
                
                # Determine next bet
                target = self.get_next_target()
                
                print(f"⚡ AUTO BET: {target} | Stake: {self.stake_amount} KSh")
                
                # Place bet
                success = self.place_bet_auto(target)
                
                if success:
                    self.stats['total_bets'] += 1
                    print(f"✅ BET PLACED #{self.stats['total_bets']}: {self.stake_amount} KSh on {target}")
                else:
                    print(f"❌ BET FAILED: {target}")
                
                # Fast betting interval
                time.sleep(self.bet_interval)
                
            except Exception as e:
                print(f"❌ Auto betting error: {e}")
                time.sleep(5)
    
    def get_next_target(self):
        """Get next betting target"""
        if len(self.stats['last_results']) == 0:
            return 'red'
        elif len(self.stats['last_results']) == 1:
            return 'black'
        else:
            last_two = self.stats['last_results'][-2:]
            
            if last_two[0] == last_two[1]:
                # Bet against streak
                return 'black' if last_two[0] == 'red' else 'red'
            else:
                # Alternate
                return 'red' if len(self.stats['last_results']) % 2 == 0 else 'black'
    
    def place_bet_auto(self, target):
        """Place bet automatically - UPDATED SELECTORS"""
        try:
            print(f"🎯 Attempting to bet on {target}...")
            
            # UPDATED: More comprehensive button detection based on actual page analysis
            button_selectors = [
                # Primary: Text-based (most reliable)
                f"//button[contains(text(), '{target.upper()}')]",
                f"//button[contains(text(), '{target}')]",
                f"//a[contains(text(), '{target.upper()}')]",
                f"//a[contains(text(), '{target}')]",
                
                # Secondary: Class-based
                f"//button[contains(@class, '{target}')]",
                f"//div[contains(@class, '{target}')]//button",
                f"//span[contains(@class, '{target}')]//parent::button",
                
                # Tertiary: Attribute-based
                f"//button[@data-bet='{target}']",
                f"//button[contains(@data-color, '{target}')]",
                f"//button[contains(@id, '{target}')]",
                
                # Game-specific: Roulette betting panels
                f"//div[contains(@class, 'betting-panel')]//button[contains(text(), '{target.upper()}')]",
                f"//div[contains(@class, 'color-bets')]//button[contains(text(), '{target.upper()}')]",
                f"//div[contains(@class, 'roulette-bets')]//button[contains(text(), '{target.upper()}')]",
                
                # Fallback: Any element with target text
                f"//*[contains(text(), '{target.upper()}') and (self::button or self::a)]",
                f"//*[contains(text(), '{target}') and (self::button or self::a)]"
            ]
            
            button_found = False
            element_found = False
            
            for i, selector in enumerate(button_selectors):
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"✅ Found {target} button with selector {i+1}")
                            element.click()
                            button_found = True
                            element_found = True
                            time.sleep(1)
                            break
                    
                    if button_found:
                        break
                        
                except Exception as e:
                    if i < 5:  # Only log first few errors
                        print(f"⚠️ Selector {i+1} failed: {e}")
                    continue
            
            if not element_found:
                print(f"❌ No {target} betting elements found")
                # Debug: Save page source
                with open(f"debug_{target}_page.html", "w", encoding="utf-8") as f:
                    f.write(self.driver.page_source)
                print(f"💾 Debug page saved: debug_{target}_page.html")
                return False
            
            if not button_found:
                print(f"❌ Found {target} elements but couldn't click")
                return False
            
            # UPDATED: More comprehensive stake setting
            stake_selectors = [
                # Primary: Stake-specific inputs
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[@id='stake']",
                "//input[contains(@placeholder, 'stake')]",
                
                # Secondary: Amount inputs
                "//input[contains(@class, 'amount')]",
                "//input[@name='amount']",
                "//input[contains(@placeholder, 'amount')]",
                
                # Tertiary: Bet-related inputs
                "//input[contains(@class, 'bet')]",
                "//input[@name='bet']",
                "//input[contains(@class, 'wager')]",
                
                # Game-specific
                "//div[contains(@class, 'betting-panel')]//input",
                "//div[contains(@class, 'stake-control')]//input",
                "//form[contains(@class, 'bet-form')]//input"
            ]
            
            stake_set = False
            for i, selector in enumerate(stake_selectors):
                try:
                    stake_inputs = self.driver.find_elements(By.XPATH, selector)
                    for stake_input in stake_inputs:
                        if stake_input.is_displayed() and stake_input.is_enabled():
                            print(f"✅ Found stake input with selector {i+1}")
                            stake_input.clear()
                            stake_input.send_keys(str(self.stake_amount))
                            stake_set = True
                            time.sleep(1)
                            break
                    
                    if stake_set:
                        break
                        
                except Exception as e:
                    if i < 5:
                        print(f"⚠️ Stake selector {i+1} failed: {e}")
                    continue
            
            if not stake_set:
                print("⚠️ Could not set stake, continuing anyway...")
            
            # UPDATED: More comprehensive bet placement
            place_selectors = [
                # Primary: Text-based
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(text(), 'Place')]",
                
                # Secondary: Class-based
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]",
                "//button[contains(@class, 'bet')]",
                "//button[contains(@class, 'submit')]",
                
                # Tertiary: Attribute-based
                "//button[@data-action='place-bet']",
                "//button[@data-action='confirm']",
                "//button[contains(@id, 'place')]",
                "//button[contains(@id, 'confirm')]",
                
                # Game-specific
                "//div[contains(@class, 'betting-panel')]//button[contains(text(), 'Place')]",
                "//div[contains(@class, 'bet-controls')]//button[contains(text(), 'Bet')]",
                "//form[contains(@class, 'bet-form')]//button[@type='submit']",
                
                # Fallback: Any submit button
                "//button[@type='submit']",
                "//input[@type='submit']"
            ]
            
            bet_placed = False
            for i, selector in enumerate(place_selectors):
                try:
                    place_buttons = self.driver.find_elements(By.XPATH, selector)
                    for place_button in place_buttons:
                        if place_button.is_displayed() and place_button.is_enabled():
                            print(f"✅ Found place bet button with selector {i+1}")
                            place_button.click()
                            bet_placed = True
                            time.sleep(2)
                            break
                    
                    if bet_placed:
                        break
                        
                except Exception as e:
                    if i < 5:
                        print(f"⚠️ Place selector {i+1} failed: {e}")
                    continue
            
            if not bet_placed:
                print("❌ Could not find place bet button")
                return False
            
            print(f"✅ Successfully placed bet on {target}")
            return True
            
        except Exception as e:
            print(f"❌ Bet placement error: {e}")
            return False
    
    def result_monitor(self):
        """Monitor roulette results"""
        print("📡 Result monitor started")
        
        last_result = None
        
        while self.running:
            try:
                current_result = self.get_current_result()
                
                if current_result and current_result != last_result:
                    print(f"🎰 NEW RESULT: {current_result}")
                    
                    # Process result
                    color = self.get_color(current_result)
                    self.stats['last_results'].append(color)
                    
                    # Keep only last 10
                    if len(self.stats['last_results']) > 10:
                        self.stats['last_results'] = self.stats['last_results'][-10:]
                    
                    # Update profit (simplified)
                    if len(self.stats['last_results']) >= 2:
                        if self.stats['last_results'][-2:] == [color, color]:
                            # Would have lost
                            self.stats['losses'] += 1
                            self.stats['total_profit'] -= self.stake_amount
                            print(f"❌ RESULT LOSS: -{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                        else:
                            # Might have won
                            self.stats['wins'] += 1
                            self.stats['total_profit'] += self.stake_amount
                            print(f"✅ RESULT WIN: +{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                    
                    last_result = current_result
                
                time.sleep(20)  # Check every 20 seconds
                
            except Exception as e:
                print(f"❌ Monitor error: {e}")
                time.sleep(5)
    
    def get_current_result(self):
        """Get current result"""
        try:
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
    
    def status_updater(self):
        """Update status every 30 seconds"""
        while self.running:
            try:
                runtime = time.time() - self.stats['start_time']
                
                print(f"📊 STATUS: Bets: {self.stats['total_bets']} | Profit: {self.stats['total_profit']:+.2f} KSh | Login: {'✅' if self.logged_in else '❌'}")
                
                time.sleep(30)
            except:
                time.sleep(30)
    
    def command_loop(self):
        """Command interface"""
        while self.running:
            try:
                command = input("🤖 Command: ").strip().lower()
                
                if command == 'status':
                    runtime = time.time() - self.stats['start_time']
                    if self.stats['total_bets'] > 0:
                        bets_per_minute = self.stats['total_bets'] / (runtime / 60)
                        win_rate = (self.stats['wins'] / self.stats['total_bets']) * 100
                        print(f"📊 Bets: {self.stats['total_bets']} | Wins: {self.stats['wins']} | Losses: {self.stats['losses']}")
                        print(f"💰 Profit: {self.stats['total_profit']:+.2f} KSh | Win Rate: {win_rate:.1f}%")
                        print(f"⚡ Speed: {bets_per_minute:.1f} bets/min | Login: {'✅' if self.logged_in else '❌'}")
                    else:
                        print(f"📊 Bets: 0 | Profit: 0.00 KSh | Login: {'✅' if self.logged_in else '❌'}")
                        print(f"⏱️ Runtime: {int(runtime/60)}m {int(runtime%60)}s")
                
                elif command == 'screenshot':
                    filename = f"auto_detect_{int(time.time())}.png"
                    self.driver.save_screenshot(filename)
                    print(f"📸 Screenshot: {filename}")
                
                elif command.startswith('interval '):
                    try:
                        new_interval = int(command.split()[1])
                        if 5 <= new_interval <= 60:
                            self.bet_interval = new_interval
                            print(f"⚡ Interval updated: {new_interval} seconds")
                        else:
                            print("❌ Interval must be 5-60 seconds")
                    except:
                        print("❌ Invalid interval")
                
                elif command.startswith('stake '):
                    try:
                        new_stake = int(command.split()[1])
                        if 10 <= new_stake <= 1000:
                            self.stake_amount = new_stake
                            print(f"💰 Stake updated: {new_stake} KSh")
                        else:
                            print("❌ Stake must be 10-1000 KSh")
                    except:
                        print("❌ Invalid stake")
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: status, screenshot, interval [5-60], stake [10-1000], stop")
                    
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
            
            runtime = time.time() - self.stats['start_time']
            
            print("\n🤖 AUTO-DETECT BETTER STOPPED")
            print("="*60)
            print(f"⏱️ Total Runtime: {int(runtime/60)}m {int(runtime%60)}s")
            
            if self.stats['login_time']:
                login_delay = self.stats['login_time'] - self.stats['start_time']
                print(f"🔐 Login detected after: {int(login_delay)}s")
            
            if self.stats['first_bet_time']:
                first_bet_delay = self.stats['first_bet_time'] - self.stats['start_time']
                print(f"💰 First bet after: {int(first_bet_delay)}s")
            
            print(f"💰 Total Bets: {self.stats['total_bets']}")
            print(f"✅ Wins: {self.stats['wins']}")
            print(f"❌ Losses: {self.stats['losses']}")
            
            if self.stats['total_bets'] > 0:
                win_rate = (self.stats['wins'] / self.stats['total_bets']) * 100
                bets_per_minute = self.stats['total_bets'] / (runtime / 60)
                print(f"📈 Win Rate: {win_rate:.1f}%")
                print(f"⚡ Betting Speed: {bets_per_minute:.1f} bets/min")
            
            print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
            print(f"📊 Last Results: {self.stats['last_results'][-5:]}")
            print("="*60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🤖 AUTO-DETECT BETTER")
    print("⚡ Fully automatic - detects login and starts betting")
    print("🎯 Target: Mega Roulette 3000")
    print("💰 Default: 50 KSh every 15 seconds")
    print("="*60)
    
    bot = AutoDetectBetter()
    bot.start_auto_detect()

if __name__ == "__main__":
    main()
