#!/usr/bin/env python3
"""
Simple Page Test - Check what's actually on the page
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def test_page():
    options = Options()
    options.add_argument('--window-size=1920,1080')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        print("🌐 Loading Betika homepage first...")
        driver.get("https://www.betika.com")
        time.sleep(5)
        
        print("📄 Homepage title:", driver.title)
        print("🌐 Homepage URL:", driver.current_url)
        
        # Check if login needed
        password_fields = driver.find_elements(By.XPATH, "//input[@type='password']")
        if password_fields:
            print("❌ Login required on homepage")
        else:
            print("✅ Already logged in or no password field found")
        
        print("\n🎯 Now loading Mega Roulette...")
        mega_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        driver.get(mega_url)
        
        print("⏳ Waiting 10 seconds for page to load...")
        time.sleep(10)
        
        print("📄 Mega Roulette title:", driver.title)
        print("🌐 Mega Roulette URL:", driver.current_url)
        
        # Check page content
        page_text = driver.page_source.lower()
        
        if "mega roulette" in page_text:
            print("✅ Found 'mega roulette' in page")
        else:
            print("❌ No 'mega roulette' found")
        
        if "click to login" in page_text:
            print("❌ 'click to login' found - need to login")
        else:
            print("✅ No 'click to login' found")
        
        if "password" in page_text:
            print("❌ 'password' found - login required")
        else:
            print("✅ No 'password' found")
        
        # Look for any buttons
        all_buttons = driver.find_elements(By.TAG_NAME, "button")
        print(f"🔍 Found {len(all_buttons)} buttons total")
        
        visible_buttons = [btn for btn in all_buttons if btn.is_displayed()]
        print(f"👁 Found {len(visible_buttons)} visible buttons")
        
        # Show first few buttons
        for i, btn in enumerate(visible_buttons[:5]):
            try:
                text = btn.text.strip()
                print(f"   Button {i+1}: '{text}'")
            except:
                print(f"   Button {i+1}: [error getting text]")
        
        # Look for any inputs
        all_inputs = driver.find_elements(By.TAG_NAME, "input")
        print(f"🔍 Found {len(all_inputs)} inputs total")
        
        visible_inputs = [inp for inp in all_inputs if inp.is_displayed()]
        print(f"👁 Found {len(visible_inputs)} visible inputs")
        
        # Show first few inputs
        for i, inp in enumerate(visible_inputs[:5]):
            try:
                input_type = inp.get_attribute('type')
                placeholder = inp.get_attribute('placeholder')
                name = inp.get_attribute('name')
                print(f"   Input {i+1}: type='{input_type}' name='{name}' placeholder='{placeholder}'")
            except:
                print(f"   Input {i+1}: [error getting attributes]")
        
        # Save page source for inspection
        with open("mega_page_test.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("💾 Page saved to: mega_page_test.html")
        
        # Take screenshot
        driver.save_screenshot("mega_page_test.png")
        print("📸 Screenshot saved to: mega_page_test.png")
        
        print("\n🔒 Keeping browser open for 30 seconds for inspection...")
        time.sleep(30)
        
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
    print("🎯 SIMPLE PAGE TEST")
    print("🔍 Check what's actually on the page")
    print("="*50)
    
    test_page()
