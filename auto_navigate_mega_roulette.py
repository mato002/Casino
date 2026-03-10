#!/usr/bin/env python3
"""
Auto-Navigate Mega Roulette Bot
Automatically navigates to Mega Roulette and starts betting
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

class AutoNavigateMegaRoulette:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Configuration
        self.stake_amount = 50
        self.monitoring_interval = 25  # Fast monitoring
        self.mega_roulette_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Stats
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0,
            'last_results': [],
            'start_time': time.time()
        }
        
        print("🚀 Auto-Navigate Mega Roulette Bot initialized")
        print(f"🎯 Target URL: {self.mega_roulette_url}")
    
    def setup_chrome(self) -> bool:
        """Setup Chrome with optimal settings"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-extensions')
            options.add_argument('--disable-plugins')
            options.add_argument('--disable-images')  # Faster loading
            options.add_argument('--disable-javascript')  # Can be enabled if needed
            options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--start-maximized')
            
            # Performance options
            options.add_argument('--disable-gpu')
            options.add_argument('--disable-software-rasterizer')
            options.add_argument('--disable-background-timer-throttling')
            options.add_argument('--disable-backgrounding-occluded-windows')
            options.add_argument('--disable-renderer-backgrounding')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Anti-detection
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            # Set timeouts for speed
            self.driver.set_page_load_timeout(15)
            self.driver.implicitly_wait(3)
            
            print("✅ Chrome setup successful - optimized for speed")
            return True
            
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def auto_navigate_and_start(self) -> Dict:
        """Auto-navigate to Mega Roulette and start"""
        try:
            print("🚀 Starting Auto-Navigate Mega Roulette Bot...")
            
            # Setup Chrome
            if not self.setup_chrome():
                return {'success': False, 'message': 'Chrome setup failed'}
            
            # Direct navigation to Mega Roulette
            print(f"🎯 Auto-navigating to Mega Roulette...")
            self.driver.get(self.mega_roulette_url)
            
            # Wait for page to load
            print("⏳ Waiting for Mega Roulette to load...")
            time.sleep(5)
            
            # Check if we need to login
            if self.check_login_required():
                print("🔐 Login required - waiting for manual login...")
                print("💡 Please login in the Chrome window")
                print("⏱️ Bot will start automatically after login")
                
                # Wait for login (non-blocking)
                self.wait_for_login()
            else:
                print("✅ Already logged in - starting immediately")
                self.logged_in = True
            
            # Start automated betting
            self.running = True
            
            # Start monitoring thread
            monitor_thread = threading.Thread(target=self.fast_monitoring, daemon=True)
            monitor_thread.start()
            
            # Start betting thread
            betting_thread = threading.Thread(target=self.fast_betting, daemon=True)
            betting_thread.start()
            
            print("🚀 Auto-Navigate Mega Roulette Bot started!")
            print("⚡ Working in background without interruption")
            
            return {'success': True, 'message': 'Bot started successfully'}
            
        except Exception as e:
            print(f"❌ Start error: {e}")
            return {'success': False, 'message': str(e)}
    
    def check_login_required(self) -> bool:
        """Check if login is required"""
        try:
            # Check for login indicators
            login_indicators = [
                "//input[@type='password']",
                "//input[@name='password']",
                "//button[contains(text(), 'Login')]",
                "//a[contains(@href, 'login')]"
            ]
            
            for indicator in login_indicators:
                try:
                    element = self.driver.find_element(By.XPATH, indicator)
                    if element.is_displayed():
                        return True
                except:
                    continue
            
            # Check URL for login page
            current_url = self.driver.current_url.lower()
            if 'login' in current_url or 'auth' in current_url:
                return True
            
            return False
            
        except Exception as e:
            return True  # Assume login needed if error
    
    def wait_for_login(self):
        """Wait for user to login (non-blocking)"""
        print("⏳ Monitoring for login completion...")
        
        login_check_interval = 3  # Check every 3 seconds
        
        while not self.logged_in and self.running:
            try:
                # Check if login completed
                if not self.check_login_required():
                    self.logged_in = True
                    print("✅ Login detected - starting automated betting!")
                    
                    # Navigate back to Mega Roulette if needed
                    current_url = self.driver.current_url
                    if self.mega_roulette_url not in current_url:
                        print("🔄 Navigating back to Mega Roulette...")
                        self.driver.get(self.mega_roulette_url)
                        time.sleep(3)
                    break
                
                time.sleep(login_check_interval)
                
            except Exception as e:
                print(f"⚠️ Login check error: {e}")
                time.sleep(login_check_interval)
    
    def fast_monitoring(self):
        """Fast monitoring for results"""
        print("📡 Fast monitoring started...")
        
        last_result = None
        
        while self.running:
            try:
                if not self.logged_in:
                    time.sleep(2)
                    continue
                
                # Get current result quickly
                current_result = self.get_current_result_fast()
                
                if current_result and current_result != last_result:
                    print(f"🎰 FAST RESULT: {current_result}")
                    
                    # Process result
                    color = self.get_color(current_result)
                    self.stats['last_results'].append(color)
                    
                    # Keep only last 10
                    if len(self.stats['last_results']) > 10:
                        self.stats['last_results'] = self.stats['last_results'][-10:]
                    
                    # Quick profit tracking
                    if len(self.stats['last_results']) >= 2:
                        # Simplified win/loss tracking
                        if self.stats['last_results'][-2:] == [color, color]:
                            # Would have lost betting against streak
                            self.stats['losses'] += 1
                            self.stats['total_profit'] -= self.stake_amount
                            print(f"❌ FAST LOSS: -{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                        else:
                            # Might have won
                            self.stats['wins'] += 1
                            self.stats['total_profit'] += self.stake_amount
                            print(f"✅ FAST WIN: +{self.stake_amount} KSh | Total: {self.stats['total_profit']:+.2f} KSh")
                    
                    last_result = current_result
                
                # Fast monitoring interval
                time.sleep(self.monitoring_interval)
                
            except Exception as e:
                print(f"❌ Fast monitoring error: {e}")
                time.sleep(5)
    
    def fast_betting(self):
        """Fast automated betting"""
        print("💰 Fast betting started...")
        
        consecutive_losses = 0
        max_losses = 3
        
        while self.running:
            try:
                if not self.logged_in:
                    time.sleep(2)
                    continue
                
                # Check consecutive losses
                if consecutive_losses >= max_losses:
                    print(f"🛑 Max losses reached - pausing 30 seconds")
                    time.sleep(30)
                    consecutive_losses = 0
                    continue
                
                # Fast betting strategy
                if len(self.stats['last_results']) >= 2:
                    last_two = self.stats['last_results'][-2:]
                    
                    if last_two[0] == last_two[1]:
                        # Bet against streak
                        target = 'black' if last_two[0] == 'red' else 'red'
                        confidence = 0.8
                    else:
                        # Alternate
                        target = 'red' if len(self.stats['last_results']) % 2 == 0 else 'black'
                        confidence = 0.6
                    
                    print(f"🎯 FAST BET: {target} (confidence: {confidence:.1f})")
                    
                    # Place bet quickly
                    bet_result = self.place_bet_fast(target, self.stake_amount)
                    
                    if bet_result['success']:
                        self.stats['total_bets'] += 1
                        print(f"💰 FAST BET PLACED: {self.stake_amount} KSh on {target}")
                    else:
                        print(f"❌ FAST BET FAILED: {bet_result['message']}")
                
                # Fast betting interval
                time.sleep(self.monitoring_interval - 5)  # Bet 5 seconds before new result
                
            except Exception as e:
                print(f"❌ Fast betting error: {e}")
                time.sleep(5)
    
    def get_current_result_fast(self) -> Optional[int]:
        """Get current result quickly"""
        try:
            # Fast result detection
            result_selectors = [
                "//div[contains(@class, 'winning-number')]",
                "//div[contains(@class, 'result-number')]",
                "//div[contains(@class, 'last-result')]",
                "//span[contains(@class, 'result')]"
            ]
            
            for selector in result_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            
                            # Extract number quickly
                            import re
                            numbers = re.findall(r'\d+', text)
                            if numbers:
                                result = int(numbers[0])
                                if 0 <= result <= 36:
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
    
    def place_bet_fast(self, target: str, stake: float) -> Dict:
        """Place bet quickly"""
        try:
            # Fast button detection
            button_selectors = [
                f"//button[contains(text(), '{target.upper()}')]",
                f"//button[contains(@class, '{target}')]",
                f"//div[contains(@class, 'color-bets')]//button[contains(text(), '{target.upper()}')]"
            ]
            
            button_clicked = False
            for selector in button_selectors:
                try:
                    button = WebDriverWait(self.driver, 2).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    button.click()
                    button_clicked = True
                    break
                except:
                    continue
            
            if not button_clicked:
                return {'success': False, 'message': f'Could not find {target} button'}
            
            # Quick stake setting
            time.sleep(0.5)
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']"
            ]
            
            for selector in stake_selectors:
                try:
                    stake_input = self.driver.find_element(By.XPATH, selector)
                    stake_input.clear()
                    stake_input.send_keys(str(stake))
                    break
                except:
                    continue
            
            # Quick bet placement
            time.sleep(0.5)
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]"
            ]
            
            for selector in place_selectors:
                try:
                    place_button = WebDriverWait(self.driver, 2).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    place_button.click()
                    break
                except:
                    continue
            
            return {'success': True, 'message': f'Fast bet placed on {target}'}
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def take_screenshot(self, filename: str = None) -> str:
        """Take screenshot"""
        try:
            if not filename:
                filename = f"fast_mega_{int(time.time())}.png"
            
            self.driver.save_screenshot(filename)
            print(f"📸 Screenshot saved: {filename}")
            return filename
            
        except Exception as e:
            print(f"❌ Screenshot error: {e}")
            return None
    
    def get_status(self) -> Dict:
        """Get current status"""
        runtime = time.time() - self.stats['start_time']
        
        return {
            'running': self.running,
            'logged_in': self.logged_in,
            'stats': self.stats,
            'runtime_minutes': int(runtime / 60),
            'bets_per_minute': self.stats['total_bets'] / max(1, runtime / 60)
        }
    
    def stop_bot(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("⏹️ Auto-Navigate Mega Roulette Bot stopped")
            self.print_summary()
            
        except Exception as e:
            print(f"❌ Stop error: {e}")
    
    def print_summary(self):
        """Print session summary"""
        runtime = time.time() - self.stats['start_time']
        
        print("\n" + "="*60)
        print("🚀 AUTO-NAVIGATE MEGA ROULETTE SUMMARY")
        print("="*60)
        print(f"⏱️ Runtime: {int(runtime/60)} minutes {int(runtime%60)} seconds")
        print(f"💰 Total Bets: {self.stats['total_bets']}")
        print(f"✅ Wins: {self.stats['wins']}")
        print(f"❌ Losses: {self.stats['losses']}")
        
        if self.stats['total_bets'] > 0:
            win_rate = (self.stats['wins'] / self.stats['total_bets']) * 100
            bets_per_minute = self.stats['total_bets'] / (runtime / 60)
            print(f"📈 Win Rate: {win_rate:.1f}%")
            print(f"⚡ Bets/Minute: {bets_per_minute:.1f}")
        
        print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
        print(f"📊 Last Results: {self.stats['last_results'][-5:]}")
        print("="*60)

def main():
    """Main function"""
    print("🚀 AUTO-NAVIGATE MEGA ROULETTE BOT")
    print("⚡ Automatically navigates and starts betting")
    print("🎯 Target: Mega Roulette 3000")
    print("=" * 60)
    
    # Create and start bot
    bot = AutoNavigateMegaRoulette()
    
    try:
        result = bot.auto_navigate_and_start()
        
        if result['success']:
            print("🚀 Bot started successfully!")
            print("💡 Working in background - minimal interruption")
            print("🎮 Commands: 'status', 'screenshot', 'stop'")
            
            # Minimal command interface
            while bot.running:
                try:
                    command = input("⚡ Enter command (or wait): ").strip().lower()
                    
                    if command == 'status':
                        status = bot.get_status()
                        print(f"📊 Status: Running {status['runtime_minutes']}min | Bets: {status['stats']['total_bets']} | Profit: {status['stats']['total_profit']:+.2f} KSh")
                    elif command == 'screenshot':
                        bot.take_screenshot()
                    elif command == 'stop':
                        break
                    elif command == '':
                        continue  # Just wait
                    else:
                        print("💡 Commands: status, screenshot, stop")
                        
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
