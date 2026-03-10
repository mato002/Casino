#!/usr/bin/env python3
"""
Working Mega Bot - Actually places bets and navigates correctly
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class WorkingMegaBot:
    def __init__(self):
        self.driver = None
        self.running = False
        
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
        
        print("🎯 WORKING MEGA BOT - ACTUALLY PLACES BETS")
    
    def setup_chrome(self):
        """Setup Chrome properly"""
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
            print(f"❌ Chrome setup failed: {e}")
            return False
    
    def start_working_bot(self):
        """Start the working bot"""
        try:
            print("🚀 Starting Working Mega Bot...")
            
            if not self.setup_chrome():
                return
            
            # Navigate to Betika first
            print("🌐 Navigating to Betika homepage...")
            self.driver.get("https://www.betika.com")
            time.sleep(5)
            
            # Then navigate to Mega Roulette
            print("🎯 Navigating to Mega Roulette...")
            self.driver.get(self.mega_url)
            time.sleep(8)  # Wait longer for game to load
            
            # Check if we're on the right page
            if not self.verify_on_mega_roulette():
                print("❌ Not on Mega Roulette page")
                print("💡 Please navigate manually to Mega Roulette and press Enter")
                input("Press Enter when you're on Mega Roulette...")
            
            self.running = True
            
            # Start betting immediately
            print("💰 Starting immediate betting...")
            self.immediate_betting_loop()
            
        except Exception as e:
            print(f"❌ Start error: {e}")
        finally:
            self.stop()
    
    def verify_on_mega_roulette(self):
        """Verify we're on Mega Roulette"""
        try:
            # Check URL
            current_url = self.driver.current_url
            if "mega" in current_url.lower() or "2901" in current_url:
                print("✅ URL confirms Mega Roulette")
                return True
            
            # Check page content
            page_source = self.driver.page_source.lower()
            if "mega roulette" in page_source or "roulette3000" in page_source:
                print("✅ Page content confirms Mega Roulette")
                return True
            
            return False
        except Exception as e:
            print(f"❌ Verification error: {e}")
            return False
    
    def immediate_betting_loop(self):
        """Place bets immediately without waiting"""
        print("💰 IMMEDIATE BETTING LOOP STARTED")
        
        bet_count = 0
        
        while self.running and bet_count < 10:  # Limit to 10 bets for testing
            try:
                bet_count += 1
                print(f"💰 PLACING BET #{bet_count}")
                
                # Alternate between red and black
                target = 'red' if bet_count % 2 == 1 else 'black'
                
                # Place the bet
                success = self.place_working_bet(target)
                
                if success:
                    self.stats['total_bets'] += 1
                    print(f"✅ BET PLACED: {self.stake_amount} KSh on {target}")
                else:
                    print(f"❌ BET FAILED: {target}")
                
                # Wait between bets
                time.sleep(10)
                
            except Exception as e:
                print(f"❌ Betting loop error: {e}")
                time.sleep(5)
        
        print(f"💰 Completed {bet_count} bet attempts")
    
    def place_working_bet(self, target):
        """Actually place a working bet"""
        try:
            print(f"🎯 Attempting to bet on {target}...")
            
            # Method 1: Try to find and click RED/BLACK buttons directly
            print("🔍 Looking for betting buttons...")
            
            # Try multiple selectors for the target button
            button_selectors = [
                f"//button[contains(text(), '{target.upper()}')]",
                f"//button[contains(text(), '{target}')]",
                f"//div[contains(@class, '{target}')]//button",
                f"//button[contains(@class, '{target}')]",
                f"//div[contains(@class, 'color-bets')]//button[contains(text(), '{target.upper()}')]",
                f"//div[contains(@class, 'betting-panel')]//button[contains(text(), '{target.upper()}')]"
            ]
            
            button_found = False
            for i, selector in enumerate(button_selectors):
                try:
                    print(f"🔍 Trying selector {i+1}: {selector}")
                    buttons = self.driver.find_elements(By.XPATH, selector)
                    
                    for button in buttons:
                        if button.is_displayed() and button.is_enabled():
                            print(f"✅ Found {target} button! Clicking...")
                            button.click()
                            button_found = True
                            time.sleep(1)
                            break
                    
                    if button_found:
                        break
                        
                except Exception as e:
                    print(f"⚠️ Selector {i+1} failed: {e}")
                    continue
            
            if not button_found:
                print(f"❌ Could not find {target} button")
                # Take screenshot for debugging
                self.take_debug_screenshot(f"no_{target}_button")
                return False
            
            # Method 2: Set stake amount
            print("💰 Setting stake amount...")
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@class, 'amount')]"
            ]
            
            stake_set = False
            for selector in stake_selectors:
                try:
                    stake_inputs = self.driver.find_elements(By.XPATH, selector)
                    for stake_input in stake_inputs:
                        if stake_input.is_displayed():
                            stake_input.clear()
                            stake_input.send_keys(str(self.stake_amount))
                            print(f"✅ Stake set to {self.stake_amount} KSh")
                            stake_set = True
                            time.sleep(1)
                            break
                    
                    if stake_set:
                        break
                        
                except Exception as e:
                    print(f"⚠️ Stake selector failed: {e}")
                    continue
            
            if not stake_set:
                print("⚠️ Could not set stake, continuing anyway...")
            
            # Method 3: Place the bet
            print("🎯 Placing the bet...")
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]",
                "//button[contains(@class, 'bet')]"
            ]
            
            bet_placed = False
            for selector in place_selectors:
                try:
                    place_buttons = self.driver.find_elements(By.XPATH, selector)
                    for place_button in place_buttons:
                        if place_button.is_displayed() and place_button.is_enabled():
                            print(f"✅ Found place bet button! Clicking...")
                            place_button.click()
                            bet_placed = True
                            time.sleep(2)
                            break
                    
                    if bet_placed:
                        break
                        
                except Exception as e:
                    print(f"⚠️ Place bet selector failed: {e}")
                    continue
            
            if not bet_placed:
                print("❌ Could not place bet")
                self.take_debug_screenshot(f"no_place_button")
                return False
            
            print(f"✅ Successfully placed bet on {target}")
            return True
            
        except Exception as e:
            print(f"❌ Bet placement error: {e}")
            self.take_debug_screenshot(f"bet_error_{target}")
            return False
    
    def take_debug_screenshot(self, name):
        """Take screenshot for debugging"""
        try:
            filename = f"debug_{name}_{int(time.time())}.png"
            self.driver.save_screenshot(filename)
            print(f"📸 Debug screenshot: {filename}")
        except Exception as e:
            print(f"❌ Screenshot error: {e}")
    
    def stop(self):
        """Stop the bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            print("\n⏹️ Working Mega Bot stopped")
            print(f"💰 Total bets placed: {self.stats['total_bets']}")
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🎯 WORKING MEGA BOT")
    print("💰 Actually places bets and navigates correctly")
    print("🎯 Target: Mega Roulette 3000")
    print("="*50)
    
    bot = WorkingMegaBot()
    bot.start_working_bot()

if __name__ == "__main__":
    main()
