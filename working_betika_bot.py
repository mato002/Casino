#!/usr/bin/env python3
"""
Working Betika Bot - Uses actual available games
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def working_betika_bot():
    options = Options()
    options.add_argument('--window-size=1920,1080')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        print("🎰 WORKING BETIKA BOT")
        print("🎯 Uses actual available games")
        print("="*50)
        
        # Step 1: Go to Betika homepage
        print("🌐 Loading Betika homepage...")
        driver.get("https://www.betika.com")
        time.sleep(5)
        
        print("📄 Homepage title:", driver.title)
        print("🌐 Homepage URL:", driver.current_url)
        
        # Step 2: Check if logged in
        password_fields = driver.find_elements(By.XPATH, "//input[@type='password']")
        
        if password_fields:
            print("🔐 Login required - please login manually")
            print("💡 After login, the bot will work with available games")
            
            # Wait for manual login
            input("🔑 Press Enter after you've logged in...")
            
            # Refresh page after login
            driver.refresh()
            time.sleep(5)
        
        # Step 3: Look for available games
        print("🔍 Looking for available games...")
        
        # Check for Betika Fasta
        fasta_selectors = [
            "//a[contains(text(), 'Betika Fasta')]",
            "//a[contains(@href, 'betika-fasta')]",
            "//div[contains(text(), 'Betika Fasta')]"
        ]
        
        fasta_found = False
        for selector in fasta_selectors:
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ Found Betika Fasta: {selector}")
                        fasta_found = True
                        break
            except:
                continue
        
        # Check for Crash Games
        crash_selectors = [
            "//a[contains(text(), 'Crash Games')]",
            "//a[contains(@href, 'crash-games')]",
            "//div[contains(text(), 'Crash Games')]"
        ]
        
        crash_found = False
        for selector in crash_selectors:
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ Found Crash Games: {selector}")
                        crash_found = True
                        break
            except:
                continue
        
        # Check for any Roulette games
        roulette_selectors = [
            "//a[contains(text(), 'Roulette')]",
            "//a[contains(@href, 'roulette')]",
            "//div[contains(text(), 'Roulette')]"
        ]
        
        roulette_found = False
        for selector in roulette_selectors:
            try:
                elements = driver.find_elements(By.XPATH, selector)
                for element in elements:
                    if element.is_displayed():
                        print(f"✅ Found Roulette: {selector}")
                        roulette_found = True
                        break
            except:
                continue
        
        print("\n📊 AVAILABLE GAMES:")
        print(f"   Betika Fasta: {'✅' if fasta_found else '❌'}")
        print(f"   Crash Games: {'✅' if crash_found else '❌'}")
        print(f"   Roulette: {'✅' if roulette_found else '❌'}")
        
        # Step 4: Try to access a working game
        if fasta_found:
            print("\n🎯 Trying Betika Fasta...")
            try:
                for selector in fasta_selectors:
                    elements = driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print("✅ Clicked Betika Fasta")
                            time.sleep(5)
                            
                            # Check if game loaded
                            if "betika-fasta" in driver.current_url.lower():
                                print("✅ Betika Fasta loaded successfully!")
                                test_betting_elements(driver, "Betika Fasta")
                            else:
                                print("⚠️ Betika Fasta may not have loaded properly")
                            break
                    break
            except Exception as e:
                print(f"❌ Error accessing Betika Fasta: {e}")
        
        elif crash_found:
            print("\n🎯 Trying Crash Games...")
            try:
                for selector in crash_selectors:
                    elements = driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print("✅ Clicked Crash Games")
                            time.sleep(5)
                            
                            # Check if game loaded
                            if "crash-games" in driver.current_url.lower():
                                print("✅ Crash Games loaded successfully!")
                                test_betting_elements(driver, "Crash Games")
                            else:
                                print("⚠️ Crash Games may not have loaded properly")
                            break
                    break
            except Exception as e:
                print(f"❌ Error accessing Crash Games: {e}")
        
        elif roulette_found:
            print("\n🎯 Trying Roulette...")
            try:
                for selector in roulette_selectors:
                    elements = driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            print("✅ Clicked Roulette")
                            time.sleep(5)
                            
                            # Check if game loaded
                            if "roulette" in driver.current_url.lower():
                                print("✅ Roulette loaded successfully!")
                                test_betting_elements(driver, "Roulette")
                            else:
                                print("⚠️ Roulette may not have loaded properly")
                            break
                    break
            except Exception as e:
                print(f"❌ Error accessing Roulette: {e}")
        
        else:
            print("\n❌ No accessible games found")
            print("💡 The page may still be loading or requires different navigation")
        
        # Save current page for debugging
        with open("working_betika_page.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("💾 Current page saved to: working_betika_page.html")
        
        # Take screenshot
        driver.save_screenshot("working_betika_page.png")
        print("📸 Screenshot saved to: working_betika_page.png")
        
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

def test_betting_elements(driver, game_name):
    """Test for betting elements in the loaded game"""
    try:
        print(f"\n🔍 Testing betting elements in {game_name}...")
        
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
                        print(f"   ✅ RED button found with selector {i+1}")
                        red_found = True
                        break
            except:
                continue
        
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
                        print(f"   ✅ BLACK button found with selector {i+1}")
                        black_found = True
                        break
            except:
                continue
        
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
                        print(f"   ✅ Stake input found with selector {i+1}")
                        stake_found = True
                        break
            except:
                continue
        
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
                        print(f"   ✅ Place bet button found with selector {i+1}")
                        place_found = True
                        break
            except:
                continue
        
        print(f"\n📊 {game_name} BETTING ELEMENTS:")
        print(f"   RED button: {'✅' if red_found else '❌'}")
        print(f"   BLACK button: {'✅' if black_found else '❌'}")
        print(f"   Stake input: {'✅' if stake_found else '❌'}")
        print(f"   Place bet button: {'✅' if place_found else '❌'}")
        
        if red_found and black_found and stake_found and place_found:
            print(f"🎉 {game_name} has all betting elements - READY FOR AUTOMATION!")
        else:
            print(f"⚠️ {game_name} missing some betting elements")
        
    except Exception as e:
        print(f"❌ Error testing betting elements: {e}")

if __name__ == "__main__":
    print("🎰 WORKING BETIKA BOT")
    print("🎯 Uses actual available games from Betika")
    print("💡 Will find accessible games and test betting")
    print("="*60)
    
    working_betika_bot()
