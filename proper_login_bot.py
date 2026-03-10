#!/usr/bin/env python3
"""
Proper Login Bot - Handles login flow correctly
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def proper_login_bot():
    options = Options()
    options.add_argument('--window-size=1920,1080')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        print("🚀 Starting Proper Login Bot...")
        
        # Step 1: Go to Betika homepage
        print("🌐 Loading Betika homepage...")
        driver.get("https://www.betika.com")
        time.sleep(5)
        
        print("📄 Homepage title:", driver.title)
        print("🌐 Homepage URL:", driver.current_url)
        
        # Step 2: Check if login is needed
        password_fields = driver.find_elements(By.XPATH, "//input[@type='password']")
        
        if password_fields:
            print("🔐 Login required - proceeding with login...")
            
            # Look for username input
            username_selectors = [
                "//input[@name='username']",
                "//input[@name='email']",
                "//input[@type='text']",
                "//input[contains(@placeholder, 'username')]",
                "//input[contains(@placeholder, 'email')]"
            ]
            
            username_found = False
            for selector in username_selectors:
                try:
                    username_input = driver.find_element(By.XPATH, selector)
                    if username_input.is_displayed():
                        username = input("👤 Enter your Betika username: ").strip()
                        username_input.clear()
                        username_input.send_keys(username)
                        username_found = True
                        print(f"✅ Username entered: {username}")
                        break
                except:
                    continue
            
            if not username_found:
                print("❌ Could not find username input")
                return
            
            # Look for password input
            password_selectors = [
                "//input[@name='password']",
                "//input[@type='password']",
                "//input[contains(@placeholder, 'password')]"
            ]
            
            password_found = False
            for selector in password_selectors:
                try:
                    password_input = driver.find_element(By.XPATH, selector)
                    if password_input.is_displayed():
                        password = input("🔑 Enter your Betika password: ").strip()
                        password_input.clear()
                        password_input.send_keys(password)
                        password_found = True
                        print("✅ Password entered")
                        break
                except:
                    continue
            
            if not password_found:
                print("❌ Could not find password input")
                return
            
            # Look for login button
            login_selectors = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'Sign In')]",
                "//button[contains(text(), 'Log In')]"
            ]
            
            login_clicked = False
            for selector in login_selectors:
                try:
                    login_button = driver.find_element(By.XPATH, selector)
                    if login_button.is_displayed() and login_button.is_enabled():
                        login_button.click()
                        login_clicked = True
                        print("✅ Login button clicked")
                        break
                except:
                    continue
            
            if not login_clicked:
                print("❌ Could not find login button")
                return
            
            # Wait for login to complete
            print("⏳ Waiting for login to complete...")
            time.sleep(10)
            
            # Check if login successful
            current_url = driver.current_url
            if 'login' not in current_url.lower():
                print("✅ Login appears successful!")
            else:
                print("❌ Login may have failed - still on login page")
                return
        
        else:
            print("✅ Already logged in!")
        
        # Step 3: Navigate to Mega Roulette
        print("🎯 Navigating to Mega Roulette...")
        mega_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        driver.get(mega_url)
        
        print("⏳ Waiting 15 seconds for game to load...")
        time.sleep(15)
        
        print("📄 Mega Roulette title:", driver.title)
        print("🌐 Mega Roulette URL:", driver.current_url)
        
        # Step 4: Check if game loaded properly
        page_text = driver.page_source.lower()
        
        if "mega roulette" in page_text or "roulette3000" in page_text:
            print("✅ Mega Roulette game detected!")
        else:
            print("⚠️ Mega Roulette game not clearly detected")
        
        # Check for login requirement again
        if "password" in page_text.lower():
            print("❌ Login required for Mega Roulette - may need separate login")
            print("💡 The game might require separate authentication")
        
        # Step 5: Look for betting elements
        print("🔍 Looking for betting elements...")
        
        # Look for RED button
        red_selectors = [
            "//button[contains(text(), 'RED')]",
            "//button[contains(text(), 'Red')]",
            "//button[contains(@class, 'red')]"
        ]
        
        red_found = False
        for i, selector in enumerate(red_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ Found RED button with selector {i+1}")
                        red_found = True
                        break
            except:
                continue
        
        if not red_found:
            print("❌ RED button not found")
        
        # Look for BLACK button
        black_selectors = [
            "//button[contains(text(), 'BLACK')]",
            "//button[contains(text(), 'Black')]",
            "//button[contains(@class, 'black')]"
        ]
        
        black_found = False
        for i, selector in enumerate(black_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ Found BLACK button with selector {i+1}")
                        black_found = True
                        break
            except:
                continue
        
        if not black_found:
            print("❌ BLACK button not found")
        
        # Look for stake input
        stake_selectors = [
            "//input[contains(@class, 'stake')]",
            "//input[@name='stake']",
            "//input[contains(@placeholder, 'stake')]"
        ]
        
        stake_found = False
        for i, selector in enumerate(stake_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ Found stake input with selector {i+1}")
                        stake_found = True
                        break
            except:
                continue
        
        if not stake_found:
            print("❌ Stake input not found")
        
        # Look for place bet button
        place_selectors = [
            "//button[contains(text(), 'Place Bet')]",
            "//button[contains(text(), 'Bet')]",
            "//button[contains(text(), 'Confirm')]"
        ]
        
        place_found = False
        for i, selector in enumerate(place_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ Found place bet button with selector {i+1}")
                        place_found = True
                        break
            except:
                continue
        
        if not place_found:
            print("❌ Place bet button not found")
        
        # Summary
        print("\n📊 ELEMENT DETECTION SUMMARY:")
        print(f"   RED button: {'✅ Found' if red_found else '❌ Not found'}")
        print(f"   BLACK button: {'✅ Found' if black_found else '❌ Not found'}")
        print(f"   Stake input: {'✅ Found' if stake_found else '❌ Not found'}")
        print(f"   Place bet button: {'✅ Found' if place_found else '❌ Not found'}")
        
        if red_found and black_found and stake_found and place_found:
            print("🎉 ALL BETTING ELEMENTS FOUND - READY TO BET!")
            
            # Test placing a bet
            print("\n💰 Testing bet placement...")
            test_bet_success = test_place_bet(driver)
            
            if test_bet_success:
                print("✅ BET PLACEMENT TEST SUCCESSFUL!")
            else:
                print("❌ BET PLACEMENT TEST FAILED")
        else:
            print("⚠️ Some betting elements missing - cannot place bets")
        
        # Save page for debugging
        with open("proper_login_page.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("💾 Page saved to: proper_login_page.html")
        
        # Take screenshot
        driver.save_screenshot("proper_login_page.png")
        print("📸 Screenshot saved to: proper_login_page.png")
        
        print("\n🔒 Browser will stay open for 60 seconds...")
        time.sleep(60)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        try:
            driver.quit()
        except:
            pass

def test_place_bet(driver):
    """Test placing a bet"""
    try:
        print("🎯 Testing RED button click...")
        
        # Try to click RED
        red_selectors = [
            "//button[contains(text(), 'RED')]",
            "//button[contains(text(), 'Red')]"
        ]
        
        for selector in red_selectors:
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed() and element.is_enabled():
                        element.click()
                        print("✅ RED button clicked")
                        time.sleep(1)
                        break
            except:
                continue
        
        # Try to set stake
        print("💰 Testing stake input...")
        stake_selectors = [
            "//input[contains(@class, 'stake')]",
            "//input[@name='stake']"
        ]
        
        for selector in stake_selectors:
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        element.clear()
                        element.send_keys("50")
                        print("✅ Stake set to 50")
                        time.sleep(1)
                        break
            except:
                continue
        
        # Try to place bet
        print("🎯 Testing place bet button...")
        place_selectors = [
            "//button[contains(text(), 'Place Bet')]",
            "//button[contains(text(), 'Bet')]"
        ]
        
        for selector in place_selectors:
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed() and element.is_enabled():
                        element.click()
                        print("✅ Place bet button clicked")
                        time.sleep(2)
                        return True
            except:
                continue
        
        return False
        
    except Exception as e:
        print(f"❌ Test bet error: {e}")
        return False

if __name__ == "__main__":
    print("🔐 PROPER LOGIN BOT")
    print("🎯 Handles login flow correctly")
    print("="*50)
    
    proper_login_bot()
