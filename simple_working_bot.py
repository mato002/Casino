#!/usr/bin/env python3
"""
Simple Working Bot - Minimal setup, maximum reliability
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class SimpleWorkingBot:
    def __init__(self):
        self.driver = None
        self.stake_amount = 50
        self.bet_count = 0
        
        print("🎯 SIMPLE WORKING BOT")
    
    def start_simple(self):
        """Start simple bot"""
        try:
            print("🚀 Starting Simple Working Bot...")
            
            # Minimal Chrome setup
            options = Options()
            options.add_argument('--window-size=1920,1080')
            
            self.driver = webdriver.Chrome(options=options)
            print("✅ Chrome started")
            
            # Navigate directly to Mega Roulette
            mega_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
            
            print(f"🎯 Going to: {mega_url}")
            self.driver.get(mega_url)
            
            print("⏳ Waiting for page to load...")
            time.sleep(10)  # Wait for page to fully load
            
            print("🔍 Looking for betting elements...")
            
            # Test finding betting buttons
            self.test_betting_elements()
            
            # Try to place a few test bets
            self.place_test_bets()
            
            # Keep browser open for manual inspection
            print("🔒 Browser will stay open for 30 seconds...")
            time.sleep(30)
            
        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()
        finally:
            if self.driver:
                # Don't close immediately - let user see
                input("Press Enter to close browser...")
                self.driver.quit()
    
    def test_betting_elements(self):
        """Test finding betting elements"""
        print("🔍 Testing betting elements...")
        
        # Test RED button
        red_selectors = [
            "//button[contains(text(), 'RED')]",
            "//button[contains(text(), 'Red')]",
            "//button[contains(@class, 'red')]"
        ]
        
        for i, selector in enumerate(red_selectors):
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements:
                    print(f"✅ Found {len(elements)} RED elements with selector {i+1}")
                    for j, elem in enumerate(elements):
                        if elem.is_displayed():
                            print(f"   Element {j+1}: visible = {elem.is_displayed()}, enabled = {elem.is_enabled()}")
                            print(f"   Text: '{elem.text}'")
                else:
                    print(f"❌ No RED elements with selector {i+1}")
            except Exception as e:
                print(f"❌ RED selector {i+1} error: {e}")
        
        # Test BLACK button
        black_selectors = [
            "//button[contains(text(), 'BLACK')]",
            "//button[contains(text(), 'Black')]",
            "//button[contains(@class, 'black')]"
        ]
        
        for i, selector in enumerate(black_selectors):
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements:
                    print(f"✅ Found {len(elements)} BLACK elements with selector {i+1}")
                    for j, elem in enumerate(elements):
                        if elem.is_displayed():
                            print(f"   Element {j+1}: visible = {elem.is_displayed()}, enabled = {elem.is_enabled()}")
                            print(f"   Text: '{elem.text}'")
                else:
                    print(f"❌ No BLACK elements with selector {i+1}")
            except Exception as e:
                print(f"❌ BLACK selector {i+1} error: {e}")
        
        # Test stake input
        stake_selectors = [
            "//input[contains(@class, 'stake')]",
            "//input[@name='stake']",
            "//input[contains(@placeholder, 'stake')]"
        ]
        
        for i, selector in enumerate(stake_selectors):
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements:
                    print(f"✅ Found {len(elements)} stake inputs with selector {i+1}")
                    for j, elem in enumerate(elements):
                        if elem.is_displayed():
                            print(f"   Stake input {j+1}: visible = {elem.is_displayed()}")
                            print(f"   Placeholder: '{elem.get_attribute('placeholder')}'")
                else:
                    print(f"❌ No stake inputs with selector {i+1}")
            except Exception as e:
                print(f"❌ Stake selector {i+1} error: {e}")
        
        # Test place bet button
        place_selectors = [
            "//button[contains(text(), 'Place Bet')]",
            "//button[contains(text(), 'Bet')]",
            "//button[contains(text(), 'Confirm')]"
        ]
        
        for i, selector in enumerate(place_selectors):
            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                if elements:
                    print(f"✅ Found {len(elements)} place bet buttons with selector {i+1}")
                    for j, elem in enumerate(elements):
                        if elem.is_displayed():
                            print(f"   Place button {j+1}: visible = {elem.is_displayed()}, enabled = {elem.is_enabled()}")
                            print(f"   Text: '{elem.text}'")
                else:
                    print(f"❌ No place bet buttons with selector {i+1}")
            except Exception as e:
                print(f"❌ Place bet selector {i+1} error: {e}")
    
    def place_test_bets(self):
        """Try to place test bets"""
        print("💰 Attempting to place test bets...")
        
        for i in range(3):  # Try 3 bets
            try:
                self.bet_count += 1
                target = 'red' if i % 2 == 0 else 'black'
                
                print(f"💰 BET #{self.bet_count}: {target}")
                
                # Try to click target button
                target_selectors = [
                    f"//button[contains(text(), '{target.upper()}')]",
                    f"//button[contains(text(), '{target}')]",
                    f"//button[contains(@class, '{target}')]"
                ]
                
                button_clicked = False
                for selector in target_selectors:
                    try:
                        elements = self.driver.find_elements(By.XPATH, selector)
                        for element in elements:
                            if element.is_displayed() and element.is_enabled():
                                print(f"   Clicking {target} button...")
                                element.click()
                                button_clicked = True
                                time.sleep(1)
                                break
                        if button_clicked:
                            break
                    except:
                        continue
                
                if not button_clicked:
                    print(f"   ❌ Could not click {target} button")
                    continue
                
                # Try to set stake
                stake_selectors = [
                    "//input[contains(@class, 'stake')]",
                    "//input[@name='stake']"
                ]
                
                for selector in stake_selectors:
                    try:
                        stake_inputs = self.driver.find_elements(By.XPATH, selector)
                        for stake_input in stake_inputs:
                            if stake_input.is_displayed():
                                print(f"   Setting stake to {self.stake_amount}...")
                                stake_input.clear()
                                stake_input.send_keys(str(self.stake_amount))
                                time.sleep(1)
                                break
                        break
                    except:
                        continue
                
                # Try to place bet
                place_selectors = [
                    "//button[contains(text(), 'Place Bet')]",
                    "//button[contains(text(), 'Bet')]"
                ]
                
                bet_placed = False
                for selector in place_selectors:
                    try:
                        place_buttons = self.driver.find_elements(By.XPATH, selector)
                        for place_button in place_buttons:
                            if place_button.is_displayed() and place_button.is_enabled():
                                print(f"   Clicking place bet button...")
                                place_button.click()
                                bet_placed = True
                                time.sleep(2)
                                break
                        if bet_placed:
                            break
                    except:
                        continue
                
                if bet_placed:
                    print(f"   ✅ BET PLACED: {self.stake_amount} KSh on {target}")
                else:
                    print(f"   ❌ Could not place bet on {target}")
                
                # Wait between bets
                time.sleep(5)
                
            except Exception as e:
                print(f"   ❌ BET ERROR: {e}")
                import traceback
                traceback.print_exc()
        
        print(f"💰 Completed {self.bet_count} bet attempts")

def main():
    print("🎯 SIMPLE WORKING BOT")
    print("💰 Minimal setup, maximum testing")
    print("🎯 Will test all betting elements")
    print("="*50)
    
    bot = SimpleWorkingBot()
    bot.start_simple()

if __name__ == "__main__":
    main()
