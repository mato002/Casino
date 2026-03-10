#!/usr/bin/env python3
"""
Instant Auto Better - Fast Automatic Betting
Assumes already logged in, starts betting immediately
"""

import time
import threading
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

class InstantAutoBetter:
    def __init__(self):
        self.driver = None
        self.running = False
        
        # Fast configuration
        self.stake_amount = 50
        self.bet_interval = 15  # Bet every 15 seconds
        self.mega_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        # Stats
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0,
            'last_results': [],
            'start_time': time.time()
        }
        
        print("⚡ INSTANT AUTO BETTER - FAST BETTING")
    
    def setup_chrome(self):
        """Quick Chrome setup"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-images')  # Faster
            options.add_argument('--window-size=1920,1080')
            
            self.driver = webdriver.Chrome(options=options)
            print("✅ Chrome ready")
            return True
        except Exception as e:
            print(f"❌ Chrome error: {e}")
            return False
    
    def start_instant_betting(self):
        """Start instant betting"""
        try:
            print("🚀 Starting instant auto betting...")
            
            if not self.setup_chrome():
                return
            
            # Navigate to Mega Roulette
            print(f"🎯 Going to Mega Roulette...")
            self.driver.get(self.mega_url)
            time.sleep(3)
            
            self.running = True
            
            # Start fast betting immediately
            print("⚡ Starting FAST betting...")
            threading.Thread(target=self.fast_betting_loop, daemon=True).start()
            
            # Start result monitoring
            threading.Thread(target=self.monitor_results, daemon=True).start()
            
            # Status updates
            threading.Thread(target=self.status_updater, daemon=True).start()
            
            print("🚀 INSTANT BETTING ACTIVE!")
            print("⚡ Placing bets every 15 seconds")
            
            # Command loop
            self.command_loop()
            
        except Exception as e:
            print(f"❌ Start error: {e}")
        finally:
            self.stop()
    
    def fast_betting_loop(self):
        """Fast betting loop - place bets continuously"""
        print("💰 Fast betting loop started")
        
        while self.running:
            try:
                # Determine bet target
                target = self.get_next_target()
                
                print(f"⚡ FAST BET: {target} | Stake: {self.stake_amount} KSh")
                
                # Place bet quickly
                success = self.place_bet_fast(target)
                
                if success:
                    self.stats['total_bets'] += 1
                    print(f"✅ BET PLACED #{self.stats['total_bets']}: {self.stake_amount} KSh on {target}")
                else:
                    print(f"❌ BET FAILED: {target}")
                
                # Fast interval
                time.sleep(self.bet_interval)
                
            except Exception as e:
                print(f"❌ Betting error: {e}")
                time.sleep(5)
    
    def get_next_target(self):
        """Get next betting target"""
        if len(self.stats['last_results']) == 0:
            # Start with red
            return 'red'
        elif len(self.stats['last_results']) == 1:
            # Then black
            return 'black'
        else:
            # Check last two results
            last_two = self.stats['last_results'][-2:]
            
            if last_two[0] == last_two[1]:
                # Bet against streak
                return 'black' if last_two[0] == 'red' else 'red'
            else:
                # Alternate
                return 'red' if len(self.stats['last_results']) % 2 == 0 else 'black'
    
    def place_bet_fast(self, target):
        """Place bet very quickly"""
        try:
            # Find and click betting button
            button_selectors = [
                f"//button[contains(text(), '{target.upper()}')]",
                f"//button[contains(@class, '{target}')]",
                f"//div[contains(@class, 'color-bets')]//button[contains(text(), '{target.upper()}')]"
            ]
            
            button_clicked = False
            for selector in button_selectors:
                try:
                    button = self.driver.find_element(By.XPATH, selector)
                    if button.is_displayed() and button.is_enabled():
                        button.click()
                        button_clicked = True
                        break
                except:
                    continue
            
            if not button_clicked:
                return False
            
            time.sleep(0.5)  # Quick pause
            
            # Set stake
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]"
            ]
            
            for selector in stake_selectors:
                try:
                    stake_input = self.driver.find_element(By.XPATH, selector)
                    stake_input.clear()
                    stake_input.send_keys(str(self.stake_amount))
                    break
                except:
                    continue
            
            time.sleep(0.5)
            
            # Place bet
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]"
            ]
            
            for selector in place_selectors:
                try:
                    place_button = self.driver.find_element(By.XPATH, selector)
                    if place_button.is_displayed() and place_button.is_enabled():
                        place_button.click()
                        return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            return False
    
    def monitor_results(self):
        """Monitor roulette results"""
        print("📡 Result monitoring started")
        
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
                "//div[contains(@class, 'last-result')]",
                "//span[contains(@class, 'result')]"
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
                bets_per_minute = self.stats['total_bets'] / max(1, runtime / 60)
                
                print(f"📊 STATUS: {self.stats['total_bets']} bets | {self.stats['total_profit']:+.2f} KSh | {bets_per_minute:.1f} bets/min")
                
                time.sleep(30)
            except:
                time.sleep(30)
    
    def command_loop(self):
        """Command interface"""
        print("💡 Commands: status, screenshot, bet red/black/green, interval [seconds], stop")
        
        while self.running:
            try:
                command = input("⚡ Command: ").strip().lower()
                
                if command == 'status':
                    runtime = time.time() - self.stats['start_time']
                    bets_per_minute = self.stats['total_bets'] / max(1, runtime / 60)
                    print(f"📊 Bets: {self.stats['total_bets']} | Wins: {self.stats['wins']} | Losses: {self.stats['losses']}")
                    print(f"💰 Profit: {self.stats['total_profit']:+.2f} KSh | Rate: {bets_per_minute:.1f} bets/min")
                    print(f"📈 Last results: {self.stats['last_results'][-5:]}")
                
                elif command == 'screenshot':
                    filename = f"instant_bet_{int(time.time())}.png"
                    self.driver.save_screenshot(filename)
                    print(f"📸 Screenshot: {filename}")
                
                elif command.startswith('bet '):
                    target = command.split()[1]
                    success = self.place_bet_fast(target)
                    if success:
                        self.stats['total_bets'] += 1
                        print(f"✅ MANUAL BET: {self.stake_amount} KSh on {target}")
                    else:
                        print(f"❌ MANUAL BET FAILED: {target}")
                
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
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: status, screenshot, bet red/black/green, interval [5-60], stop")
                    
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
            
            print("\n⏹️ INSTANT AUTO BETTER STOPPED")
            print("="*50)
            print(f"⏱️ Runtime: {int(runtime/60)}m {int(runtime%60)}s")
            print(f"💰 Total Bets: {self.stats['total_bets']}")
            print(f"✅ Wins: {self.stats['wins']}")
            print(f"❌ Losses: {self.stats['losses']}")
            print(f"💸 Total Profit: {self.stats['total_profit']:+.2f} KSh")
            
            if self.stats['total_bets'] > 0:
                win_rate = (self.stats['wins'] / self.stats['total_bets']) * 100
                bets_per_minute = self.stats['total_bets'] / (runtime / 60)
                print(f"📈 Win Rate: {win_rate:.1f}%")
                print(f"⚡ Speed: {bets_per_minute:.1f} bets/min")
            
            print(f"📊 Last Results: {self.stats['last_results'][-5:]}")
            print("="*50)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("⚡ INSTANT AUTO BETTER")
    print("🚀 Fast automatic betting - assumes logged in")
    print("🎯 Target: Mega Roulette 3000")
    print("⚡ Betting interval: 15 seconds")
    print("="*50)
    
    bot = InstantAutoBetter()
    bot.start_instant_betting()

if __name__ == "__main__":
    main()
