#!/usr/bin/env python3
"""
Simple Bet Placer for Mega Roulette
Direct betting without complex automation
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

class SimpleBetPlacer:
    def __init__(self):
        self.driver = None
        print("🎰 Simple Bet Placer initialized")
    
    def setup_chrome(self):
        """Setup Chrome"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--window-size=1920,1080')
            
            # Use local chromedriver
            self.driver = webdriver.Chrome(options=options)
            print("✅ Chrome setup successful")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def attach_to_existing_session(self):
        """Attach to existing Chrome session"""
        try:
            # Navigate to Betika
            self.driver.get("https://www.betika.com")
            time.sleep(3)
            
            print("🌐 Opened Betika - please ensure you're logged in")
            return True
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def place_bet(self, target, stake=50):
        """Place a bet"""
        try:
            print(f"💰 Placing bet: {stake} KSh on {target}")
            
            # Find betting button
            button_selectors = [
                f"//button[contains(text(), '{target.upper()}')]",
                f"//button[contains(@class, '{target}')]",
                f"//div[contains(@class, 'color-bets')]//button[contains(text(), '{target.upper()}')]"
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
                print(f"❌ Could not find {target} button")
                return False
            
            time.sleep(1)
            
            # Set stake
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]"
            ]
            
            stake_set = False
            for selector in stake_selectors:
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
                print("⚠️ Could not set stake")
            
            time.sleep(1)
            
            # Place bet
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]"
            ]
            
            bet_placed = False
            for selector in place_selectors:
                try:
                    place_button = WebDriverWait(self.driver, 5).until(
                        EC.element_to_be_clickable((By.XPATH, selector))
                    )
                    place_button.click()
                    bet_placed = True
                    print(f"✅ Placed bet on {target}")
                    break
                except:
                    continue
            
            if not bet_placed:
                print("❌ Could not place bet")
                return False
            
            print(f"✅ Bet placed successfully: {stake} KSh on {target}")
            return True
            
        except Exception as e:
            print(f"❌ Bet placement error: {e}")
            return False
    
    def take_screenshot(self, filename=None):
        """Take screenshot"""
        try:
            if not filename:
                filename = f"bet_screenshot_{int(time.time())}.png"
            
            self.driver.save_screenshot(filename)
            print(f"📸 Screenshot saved: {filename}")
            return filename
        except Exception as e:
            print(f"❌ Screenshot error: {e}")
            return None
    
    def close(self):
        """Close browser"""
        if self.driver:
            self.driver.quit()
            print("🔒 Browser closed")

def main():
    """Main function"""
    print("🎰 SIMPLE BET PLACER")
    print("💡 Manual betting tool for Mega Roulette")
    print("=" * 40)
    
    # Create bet placer
    placer = SimpleBetPlacer()
    
    try:
        # Setup Chrome
        if not placer.setup_chrome():
            return
        
        # Attach to existing session
        if not placer.attach_to_existing_session():
            return
        
        print("\n💡 Commands:")
        print("  bet red [amount]  - Bet on red")
        print("  bet black [amount] - Bet on black")
        print("  bet green [amount] - Bet on green")
        print("  screenshot          - Take screenshot")
        print("  quit               - Exit")
        
        # Command loop
        while True:
            try:
                command = input("\n🎮 Enter command: ").strip().lower()
                
                if command.startswith('bet '):
                    parts = command.split()
                    target = parts[1]
                    stake = int(parts[2]) if len(parts) > 2 else 50
                    placer.place_bet(target, stake)
                
                elif command == 'screenshot':
                    placer.take_screenshot()
                
                elif command == 'quit':
                    break
                
                else:
                    print("💡 Available: bet red/black/green [amount], screenshot, quit")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
        
    finally:
        placer.close()
        print("👋 Goodbye!")

if __name__ == "__main__":
    main()
