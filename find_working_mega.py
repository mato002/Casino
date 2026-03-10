#!/usr/bin/env python3
"""
Find Working Mega - Finds correct Mega Roulette game
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def find_working_mega():
    options = Options()
    options.add_argument('--window-size=1920,1080')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        print("🔍 FINDING WORKING MEGA ROULETTE")
        print("="*50)
        
        # Step 1: Go to Betika homepage
        print("🌐 Loading Betika homepage...")
        driver.get("https://www.betika.com")
        time.sleep(5)
        
        # Step 2: Go to Casino section
        print("🎰 Navigating to Casino...")
        casino_selectors = [
            "//a[contains(text(), 'Casino')]",
            "//a[contains(@href, 'casino')]",
            "//div[contains(@class, 'casino')]//a",
            "//button[contains(text(), 'Casino')]"
        ]
        
        casino_clicked = False
        for selector in casino_selectors:
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed() and element.is_enabled():
                        element.click()
                        casino_clicked = True
                        print(f"✅ Casino link clicked with selector: {selector}")
                        time.sleep(3)
                        break
            except:
                continue
        
        if not casino_clicked:
            print("❌ Could not find Casino link")
            # Try direct URL
            print("🎯 Trying direct casino URL...")
            driver.get("https://www.betika.com/en-ke/casino")
            time.sleep(5)
        
        # Step 3: Look for Mega Roulette in casino lobby
        print("🔍 Searching for Mega Roulette in casino lobby...")
        
        # Multiple search terms for Mega Roulette
        mega_search_terms = [
            "Mega Roulette",
            "MegaRoulette",
            "Mega Roulette 3000",
            "Roulette3000"
        ]
        
        mega_found = False
        mega_element = None
        
        for term in mega_search_terms:
            print(f"🔍 Searching for: {term}")
            
            # Try different selectors for the game
            game_selectors = [
                f"//div[contains(text(), '{term}')]",
                f"//a[contains(text(), '{term}')]",
                f"//button[contains(text(), '{term}')]",
                f"//span[contains(text(), '{term}')]",
                f"//h3[contains(text(), '{term}')]",
                f"//h4[contains(text(), '{term}')]",
                f"//*[contains(text(), '{term}')]"
            ]
            
            for selector in game_selectors:
                try:
                    elements = driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            print(f"✅ Found '{term}' with selector: {selector}")
                            mega_found = True
                            mega_element = element
                            break
                except:
                    continue
            
            if mega_found:
                break
        
        if not mega_found:
            print("❌ Mega Roulette not found in casino lobby")
            
            # Try to find any roulette game
            print("🔍 Searching for any Roulette game...")
            roulette_selectors = [
                "//div[contains(text(), 'Roulette')]",
                "//a[contains(text(), 'Roulette')]",
                "//button[contains(text(), 'Roulette')]",
                "//span[contains(text(), 'Roulette')]"
            ]
            
            for selector in roulette_selectors:
                try:
                    elements = driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            print(f"✅ Found Roulette game with selector: {selector}")
                            mega_found = True
                            mega_element = element
                            break
                except:
                    continue
        
        if not mega_found:
            print("❌ No Roulette games found")
            
            # Save current page for debugging
            with open("casino_lobby_debug.html", "w", encoding="utf-8") as f:
                f.write(driver.page_source)
            print("💾 Casino lobby saved to: casino_lobby_debug.html")
            
            driver.save_screenshot("casino_lobby.png")
            print("📸 Casino lobby screenshot saved")
            
            print("\n⏹️ Could not find Mega Roulette - keeping browser open for inspection")
            time.sleep(60)
            return
        
        # Step 4: Click on Mega Roulette
        print("🎯 Clicking on Mega Roulette...")
        try:
            mega_element.click()
            print("✅ Mega Roulette clicked!")
            time.sleep(5)
        except Exception as e:
            print(f"❌ Could not click Mega Roulette: {e}")
            return
        
        # Step 5: Wait for game to load
        print("⏳ Waiting for Mega Roulette to load...")
        time.sleep(10)
        
        # Step 6: Check if game loaded properly
        print("📄 Current page title:", driver.title)
        print("🌐 Current URL:", driver.current_url)
        
        page_text = driver.page_source.lower()
        
        # Check for game indicators
        game_indicators = [
            "roulette",
            "bet",
            "place bet",
            "stake",
            "red",
            "black",
            "green"
        ]
        
        found_indicators = []
        for indicator in game_indicators:
            if indicator in page_text:
                found_indicators.append(indicator)
        
        print(f"🎮 Game indicators found: {found_indicators}")
        
        # Step 7: Look for betting elements
        print("🔍 Looking for betting elements...")
        
        # RED button
        red_found = False
        red_selectors = [
            "//button[contains(text(), 'RED')]",
            "//button[contains(text(), 'Red')]",
            "//button[contains(@class, 'red')]",
            "//div[contains(@class, 'red')]//button"
        ]
        
        for i, selector in enumerate(red_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ RED button found with selector {i+1}: {selector}")
                        red_found = True
                        break
            except:
                continue
        
        # BLACK button
        black_found = False
        black_selectors = [
            "//button[contains(text(), 'BLACK')]",
            "//button[contains(text(), 'Black')]",
            "//button[contains(@class, 'black')]",
            "//div[contains(@class, 'black')]//button"
        ]
        
        for i, selector in enumerate(black_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ BLACK button found with selector {i+1}: {selector}")
                        black_found = True
                        break
            except:
                continue
        
        # Stake input
        stake_found = False
        stake_selectors = [
            "//input[contains(@class, 'stake')]",
            "//input[@name='stake']",
            "//input[contains(@placeholder, 'stake')]"
        ]
        
        for i, selector in enumerate(stake_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ Stake input found with selector {i+1}: {selector}")
                        stake_found = True
                        break
            except:
                continue
        
        # Place bet button
        place_found = False
        place_selectors = [
            "//button[contains(text(), 'Place Bet')]",
            "//button[contains(text(), 'Bet')]",
            "//button[contains(text(), 'Confirm')]"
        ]
        
        for i, selector in enumerate(place_selectors):
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ Place bet button found with selector {i+1}: {selector}")
                        place_found = True
                        break
            except:
                continue
        
        # Step 8: Summary
        print("\n📊 BETTING ELEMENTS SUMMARY:")
        print(f"   RED button: {'✅ Found' if red_found else '❌ Not found'}")
        print(f"   BLACK button: {'✅ Found' if black_found else '❌ Not found'}")
        print(f"   Stake input: {'✅ Found' if stake_found else '❌ Not found'}")
        print(f"   Place bet button: {'✅ Found' if place_found else '❌ Not found'}")
        
        if red_found and black_found and stake_found and place_found:
            print("🎉 ALL BETTING ELEMENTS FOUND! READY TO AUTOMATE!")
            
            # Test actual betting
            print("\n💰 Testing actual bet placement...")
            test_bet(driver)
        else:
            print("⚠️ Some elements missing - need to investigate")
        
        # Save final page
        with open("working_mega_final.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("💾 Final page saved to: working_mega_final.html")
        
        driver.save_screenshot("working_mega_final.png")
        print("📸 Final screenshot saved to: working_mega_final.png")
        
        print("\n🔒 Browser will stay open for 60 seconds for inspection...")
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

def test_bet(driver):
    """Test placing an actual bet"""
    try:
        print("🎯 Testing RED bet...")
        
        # Click RED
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
        
        # Set stake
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
        
        # Place bet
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
        
        print("❌ Test bet failed")
        return False
        
    except Exception as e:
        print(f"❌ Test bet error: {e}")
        return False

if __name__ == "__main__":
    print("🔍 FIND WORKING MEGA ROULETTE")
    print("🎯 Finds correct game and tests betting")
    print("="*50)
    
    find_working_mega()
