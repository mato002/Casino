#!/usr/bin/env python3
"""
Login and Bet - Handles login then starts betting
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def login_and_bet():
    options = Options()
    options.add_argument('--window-size=1920,1080')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        # Navigate to Mega Roulette
        mega_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        print(f"🎯 Loading: {mega_url}")
        driver.get(mega_url)
        time.sleep(8)
        
        print("🔍 Looking for login button...")
        
        # Look for "Click to login" button
        login_selectors = [
            "//button[contains(text(), 'Click to login')]",
            "//a[contains(text(), 'Click to login')]",
            "//button[contains(@class, 'login')]",
            "//a[contains(@href, 'login')]"
        ]
        
        login_clicked = False
        for selector in login_selectors:
            try:
                login_elements = driver.find_elements(By.XPATH, selector)
                for elem in login_elements:
                    if elem.is_displayed() and elem.is_enabled():
                        print(f"✅ Found login button! Clicking...")
                        elem.click()
                        login_clicked = True
                        time.sleep(3)
                        break
                if login_clicked:
                    break
            except:
                continue
        
        if not login_clicked:
            print("❌ Could not find login button")
            print("🔒 You may need to login manually")
        else:
            print("✅ Login button clicked!")
            print("🔐 Please login in the browser window")
        
        # Wait for login to complete
        print("⏳ Waiting for you to login...")
        print("💡 Type 'ready' in this terminal when you're logged in and on Mega Roulette")
        
        while True:
            user_input = input("🔑 Type 'ready' when logged in: ").strip().lower()
            
            if user_input == 'ready':
                # Check if we're actually logged in
                if not check_if_logged_in(driver):
                    print("❌ Please complete login first")
                    continue
                
                print("✅ Login confirmed! Starting betting...")
                break
            elif user_input == 'quit':
                print("👋 Quitting...")
                return
        
        # Start betting
        print("💰 Starting betting...")
        
        for i in range(5):  # Test 5 bets
            try:
                target = 'red' if i % 2 == 0 else 'black'
                print(f"💰 BET #{i+1}: {target}")
                
                success = place_bet(driver, target, 50)
                
                if success:
                    print(f"✅ BET PLACED: 50 KSh on {target}")
                else:
                    print(f"❌ BET FAILED: {target}")
                
                time.sleep(10)  # Wait between bets
                
            except Exception as e:
                print(f"❌ Betting error: {e}")
                time.sleep(5)
        
        print("💰 Betting test completed")
        
        # Keep browser open
        input("🔒 Press Enter to close browser...")
        
    finally:
        driver.quit()

def check_if_logged_in(driver):
    """Check if user is logged in"""
    try:
        # Look for login indicators (should NOT be present if logged in)
        logout_indicators = [
            "//input[@type='password']",
            "//button[contains(text(), 'Click to login')]"
        ]
        
        for indicator in logout_indicators:
            elements = driver.find_elements(By.XPATH, indicator)
            if elements and any(elem.is_displayed() for elem in elements):
                return False  # Not logged in
        
        return True  # Logged in
        
    except:
        return False

def place_bet(driver, target, stake):
    """Place a bet - UPDATED WITH COMPREHENSIVE SELECTORS"""
    try:
        print(f"🎯 Placing bet on {target}...")
        
        # UPDATED: Comprehensive button detection
        button_selectors = [
            # Primary: Text-based (most reliable)
            f"//button[contains(text(), '{target.upper()}')]",
            f"//button[contains(text(), '{target}')]",
            f"//a[contains(text(), '{target.upper()}')]",
            f"//a[contains(text(), '{target}')",
            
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
                elements = driver.find_elements(By.XPATH, selector)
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
                f.write(driver.page_source)
            print(f"💾 Debug page saved: debug_{target}_page.html")
            return False
        
        if not button_found:
            print(f"❌ Found {target} elements but couldn't click")
            return False
        
        # UPDATED: Comprehensive stake setting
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
                stake_inputs = driver.find_elements(By.XPATH, selector)
                for stake_input in stake_inputs:
                    if stake_input.is_displayed() and stake_input.is_enabled():
                        print(f"✅ Found stake input with selector {i+1}")
                        stake_input.clear()
                        stake_input.send_keys(str(stake))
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
        
        # UPDATED: Comprehensive bet placement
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
                place_buttons = driver.find_elements(By.XPATH, selector)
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

if __name__ == "__main__":
    print("🔐 LOGIN AND BET")
    print("🎯 Will handle login then start betting")
    print("="*50)
    
    login_and_bet()
