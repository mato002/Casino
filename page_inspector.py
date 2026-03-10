#!/usr/bin/env python3
"""
Page Inspector - Shows exactly what's on the page
"""

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def inspect_page():
    options = Options()
    options.add_argument('--window-size=1920,1080')
    
    driver = webdriver.Chrome(options=options)
    
    try:
        mega_url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        
        print(f"🎯 Loading: {mega_url}")
        driver.get(mega_url)
        time.sleep(10)
        
        print("📄 PAGE TITLE:", driver.title)
        print("🌐 CURRENT URL:", driver.current_url)
        
        print("\n🔍 ALL BUTTONS ON PAGE:")
        buttons = driver.find_elements(By.TAG_NAME, "button")
        for i, btn in enumerate(buttons[:10]):  # First 10 buttons
            try:
                text = btn.text.strip()
                visible = btn.is_displayed()
                enabled = btn.is_enabled()
                print(f"   Button {i+1}: '{text}' | Visible: {visible} | Enabled: {enabled}")
            except:
                print(f"   Button {i+1}: Error getting info")
        
        print("\n🔍 ALL INPUTS ON PAGE:")
        inputs = driver.find_elements(By.TAG_NAME, "input")
        for i, inp in enumerate(inputs[:10]):  # First 10 inputs
            try:
                input_type = inp.get_attribute('type')
                placeholder = inp.get_attribute('placeholder')
                name = inp.get_attribute('name')
                visible = inp.is_displayed()
                print(f"   Input {i+1}: type='{input_type}' name='{name}' placeholder='{placeholder}' | Visible: {visible}")
            except:
                print(f"   Input {i+1}: Error getting info")
        
        print("\n🔍 ELEMENTS CONTAINING 'RED':")
        red_elements = driver.find_elements(By.XPATH, "//*[contains(text(), 'RED') or contains(text(), 'Red') or contains(@class, 'red')]")
        for i, elem in enumerate(red_elements[:5]):
            try:
                tag = elem.tag_name
                text = elem.text.strip()[:50]
                visible = elem.is_displayed()
                print(f"   Red Element {i+1}: <{tag}> '{text}' | Visible: {visible}")
            except:
                print(f"   Red Element {i+1}: Error")
        
        print("\n🔍 ELEMENTS CONTAINING 'BLACK':")
        black_elements = driver.find_elements(By.XPATH, "//*[contains(text(), 'BLACK') or contains(text(), 'Black') or contains(@class, 'black')]")
        for i, elem in enumerate(black_elements[:5]):
            try:
                tag = elem.tag_name
                text = elem.text.strip()[:50]
                visible = elem.is_displayed()
                print(f"   Black Element {i+1}: <{tag}> '{text}' | Visible: {visible}")
            except:
                print(f"   Black Element {i+1}: Error")
        
        # Save page source for inspection
        with open("page_source.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("\n💾 Page source saved to: page_source.html")
        
        # Take screenshot
        driver.save_screenshot("page_inspection.png")
        print("📸 Screenshot saved to: page_inspection.png")
        
        input("\n🔒 Press Enter to close browser...")
        
    finally:
        driver.quit()

if __name__ == "__main__":
    inspect_page()
