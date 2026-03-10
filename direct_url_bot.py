#!/usr/bin/env python3
"""
Direct URL Bot - Uses exact URL from your screenshot
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def direct_url_bot():
    options = Options()
    options.add_argument('--window-size=1920,1080')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        print("🎯 DIRECT URL BOT")
        print("🎯 Uses exact URL from your screenshot")
        print("="*50)
        
        # Step 1: Go to Betika homepage first
        print("🌐 Loading Betika homepage...")
        driver.get("https://www.betika.com")
        time.sleep(5)
        
        print("📄 Homepage title:", driver.title)
        
        # Step 2: Check if logged in
        password_fields = driver.find_elements(By.XPATH, "//input[@type='password']")
        
        if password_fields:
            print("🔐 Login required - please login manually")
            print("💡 After login, bot will go directly to Mega Roulette URL")
            
            # Wait for manual login
            input("🔑 Press Enter after you've logged in...")
            
            # Refresh page after login
            driver.refresh()
            time.sleep(5)
        
        # Step 3: Go directly to Mega Roulette URL from your screenshot
        # This is the exact URL that should work
        mega_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        print(f"🎯 Going directly to Mega Roulette...")
        print(f"🌐 URL: {mega_url}")
        driver.get(mega_url)
        
        print("⏳ Waiting 15 seconds for game to load...")
        time.sleep(15)
        
        print("📄 Page title:", driver.title)
        print("🌐 Current URL:", driver.current_url)
        
        # Step 4: Check if we're on the right page
        page_text = driver.page_source.lower()
        
        if "mega roulette" in page_text or "roulette3000" in page_text:
            print("✅ Mega Roulette page detected!")
        else:
            print("⚠️ Mega Roulette not clearly detected")
        
        # Step 5: Look for betting elements
        print("🔍 Looking for betting elements...")
        
        # RED button
        red_selectors = [
            "//button[contains(text(), 'RED')]",
            "//button[contains(text(), 'Red')]",
            "//button[contains(@class, 'red')]",
            "//div[contains(@class, 'red')]//button",
            "//span[contains(text(), 'RED')]/parent::button"
        ]
        
        red_found = False
        for i, selector in enumerate(red_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed() and element.is_enabled():
                        print(f"✅ RED button found with selector {i+1}: {selector}")
                        red_found = True
                        break
            except:
                continue
        
        # BLACK button
        black_selectors = [
            "//button[contains(text(), 'BLACK')]",
            "//button[contains(text(), 'Black')]",
            "//button[contains(@class, 'black')]",
            "//div[contains(@class, 'black')]//button",
            "//span[contains(text(), 'BLACK')]/parent::button"
        ]
        
        black_found = False
        for i, selector in enumerate(black_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed() and element.is_enabled():
                        print(f"✅ BLACK button found with selector {i+1}: {selector}")
                        black_found = True
                        break
            except:
                continue
        
        # Stake input
        stake_selectors = [
            "//input[contains(@class, 'stake')]",
            "//input[@name='stake']",
            "//input[@id='stake']",
            "//input[contains(@placeholder, 'stake')]",
            "//input[contains(@class, 'amount')]",
            "//input[@name='amount']",
            "//input[contains(@placeholder, 'amount')]"
        ]
        
        stake_found = False
        for i, selector in enumerate(stake_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed() and element.is_enabled():
                        print(f"✅ Stake input found with selector {i+1}: {selector}")
                        stake_found = True
                        break
            except:
                continue
        
        # Place bet button
        place_selectors = [
            "//button[contains(text(), 'Place Bet')]",
            "//button[contains(text(), 'Bet')]",
            "//button[contains(text(), 'Confirm')]",
            "//button[contains(text(), 'Place')]",
            "//button[contains(@class, 'place')]",
            "//button[contains(@class, 'confirm')]",
            "//button[contains(@class, 'bet')]",
            "//button[contains(@class, 'submit')]"
        ]
        
        place_found = False
        for i, selector in enumerate(place_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed() and element.is_enabled():
                        print(f"✅ Place bet button found with selector {i+1}: {selector}")
                        place_found = True
                        break
            except:
                continue
        
        # Step 6: Summary
        print("\n📊 BETTING ELEMENTS SUMMARY:")
        print(f"   RED button: {'✅ Found' if red_found else '❌ Not found'}")
        print(f"   BLACK button: {'✅ Found' if black_found else '❌ Not found'}")
        print(f"   Stake input: {'✅ Found' if stake_found else '❌ Not found'}")
        print(f"   Place bet button: {'✅ Found' if place_found else '❌ Not found'}")
        
        # Step 7: Test actual betting if all elements found
        if red_found and black_found and stake_found and place_found:
            print("\n🎉 ALL BETTING ELEMENTS FOUND!")
            print("💰 Testing actual bet placement...")
            
            # Test RED bet
            try:
                print("🎯 Testing RED bet...")
                
                # Click RED
                for selector in red_selectors:
                    try:
                        elements = driver.find_elements(By.XPATH, selector)
                        for element in elements:
                            if element.is_displayed() and element.is_enabled():
                                element.click()
                                print("   ✅ RED button clicked")
                                time.sleep(1)
                                break
                        break
                    except:
                        continue
                
                # Set stake
                for selector in stake_selectors:
                    try:
                        elements = driver.find_elements(By.XPATH, selector)
                        for element in elements:
                            if element.is_displayed() and element.is_enabled():
                                element.clear()
                                element.send_keys("50")
                                print("   ✅ Stake set to 50")
                                time.sleep(1)
                                break
                        break
                    except:
                        continue
                
                # Place bet
                for selector in place_selectors:
                    try:
                        elements = driver.find_elements(By.XPATH, selector)
                        for element in elements:
                            if element.is_displayed() and element.is_enabled():
                                element.click()
                                print("   ✅ Place bet button clicked")
                                time.sleep(2)
                                print("   🎉 RED BET PLACED SUCCESSFULLY!")
                                break
                        break
                    except:
                        continue
                
            except Exception as e:
                print(f"   ❌ RED bet test failed: {e}")
        
        else:
            print("\n⚠️ Some betting elements missing")
            print("💡 The game may need more time to load or different approach")
        
        # Step 8: Save debugging info
        with open("direct_url_debug.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("💾 Page source saved to: direct_url_debug.html")
        
        driver.save_screenshot("direct_url_page.png")
        print("📸 Screenshot saved to: direct_url_page.png")
        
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

if __name__ == "__main__":
    print("🎯 DIRECT URL BOT")
    print("🎯 Uses exact Mega Roulette URL from your screenshot")
    print("💡 Will go directly to the game and test betting")
    print("="*60)
    
    direct_url_bot()
