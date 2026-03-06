#!/usr/bin/env python3
"""
Inspect Betika page to find actual betting elements
This will help us get the correct CSS selectors
"""

import time
import sys
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException

def inspect_betika_page():
    """Inspect Betika roulette page to find actual elements"""
    print("🔍 Inspecting Betika roulette page...")
    
    # Setup browser
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    
    driver = webdriver.Chrome(options=options)
    
    try:
        # Navigate to roulette page
        url = "https://www.betika.com/en-ke/casino/live-casino/roulette"
        print(f"🌐 Navigating to: {url}")
        driver.get(url)
        time.sleep(10)  # Wait for page to fully load
        
        print(f"✅ Current URL: {driver.current_url}")
        print(f"✅ Page title: {driver.title}")
        
        # Save screenshot
        driver.save_screenshot("betika_page_full.png")
        print("📸 Full page screenshot saved: betika_page_full.png")
        
        # Get page source for analysis
        page_source = driver.page_source
        with open("betika_page_source.html", "w", encoding="utf-8") as f:
            f.write(page_source)
        print("📄 Page source saved: betika_page_source.html")
        
        # Look for common betting-related elements
        print("\n🔍 Searching for betting-related elements...")
        
        # Search for buttons with betting-related text
        betting_keywords = ['red', 'black', 'odd', 'even', 'bet', 'place', 'confirm', 'stake']
        found_elements = []
        
        for keyword in betting_keywords:
            print(f"\n   🔍 Searching for elements containing '{keyword}'...")
            
            # Search by text content
            xpath_by_text = f"//*[contains(text(), '{keyword}')]"
            try:
                elements = driver.find_elements(By.XPATH, xpath_by_text)
                for i, element in enumerate(elements[:3]):  # Limit to first 3
                    if element.is_displayed():
                        tag = element.tag_name
                        text = element.text.strip()[:50]  # Limit text length
                        class_attr = element.get_attribute('class') or ''
                        id_attr = element.get_attribute('id') or ''
                        
                        print(f"      ✅ Found: <{tag}> text='{text}' class='{class_attr}' id='{id_attr}'")
                        found_elements.append({
                            'keyword': keyword,
                            'tag': tag,
                            'text': text,
                            'class': class_attr,
                            'id': id_attr,
                            'xpath': xpath_by_text + f"[{i+1}]"
                        })
            except Exception as e:
                print(f"      ❌ Error searching for '{keyword}': {e}")
        
        # Look for input fields (stake inputs)
        print("\n💰 Searching for input fields...")
        try:
            inputs = driver.find_elements(By.TAG_NAME, "input")
            for i, inp in enumerate(inputs[:5]):  # Limit to first 5
                if inp.is_displayed():
                    inp_type = inp.get_attribute('type') or ''
                    inp_name = inp.get_attribute('name') or ''
                    inp_class = inp.get_attribute('class') or ''
                    inp_placeholder = inp.get_attribute('placeholder') or ''
                    
                    print(f"      📝 Input {i+1}: type='{inp_type}' name='{inp_name}' class='{inp_class}' placeholder='{inp_placeholder}'")
                    
                    if any(keyword in (inp_name + inp_class + inp_placeholder).lower() for keyword in ['stake', 'bet', 'amount']):
                        found_elements.append({
                            'type': 'input',
                            'input_type': inp_type,
                            'name': inp_name,
                            'class': inp_class,
                            'placeholder': inp_placeholder,
                            'index': i+1
                        })
        except Exception as e:
            print(f"      ❌ Error finding inputs: {e}")
        
                if button.is_displayed():
                    btn_text = button.text.strip()[:30]
                    btn_class = button.get_attribute('class') or ''
                    btn_id = button.get_attribute('id') or ''
                    
                    print(f"      🔘 Button {i+1}: text='{btn_text}' class='{btn_class}' id='{btn_id}'")
                    
                    if any(keyword in (btn_text + btn_class + btn_id).lower() for keyword in betting_keywords):
                        found_elements.append({
                            'type': 'button',
                            'text': btn_text,
                            'class': btn_class,
                            'id': btn_id,
                            'index': i+1
                        })
        except Exception as e:
            print(f"      ❌ Error finding buttons: {e}")
        
        # Look for divs with betting-related content
        print("\n📦 Searching for betting containers...")
        try:
            divs = driver.find_elements(By.TAG_NAME, "div")
            betting_divs = []
            for i, div in enumerate(divs):
                if div.is_displayed():
                    div_class = div.get_attribute('class') or ''
                    div_id = div.get_attribute('id') or ''
                    div_text = div.text.strip()[:50]
                    
                    if any(keyword in (div_class + div_id + div_text).lower() for keyword in betting_keywords):
                        betting_divs.append({
                            'index': i,
                            'class': div_class,
                            'id': div_id,
                            'text': div_text
                        })
            
            print(f"      📦 Found {len(betting_divs)} betting-related divs")
            for div in betting_divs[:5]:  # Show first 5
                print(f"         Div {div['index']}: class='{div['class'][:50]}' id='{div['id'][:30]}' text='{div['text']}'")
        
        # Generate updated selectors based on findings
        print("\n🎯 RECOMMENDED SELECTORS:")
        print("=" * 50)
        
        if found_elements:
            for element in found_elements:
                if element.get('keyword') in ['red', 'black', 'odd', 'even']:
                    print(f"🔴 {element['keyword'].upper()}:")
                    if element.get('class'):
                        print(f"   CSS: .{element['class'].replace(' ', '.')}")
                    if element.get('id'):
                        print(f"   CSS: #{element['id']}")
                    if element.get('xpath'):
                        print(f"   XPath: {element['xpath']}")
                    print()
                
                if element.get('type') == 'input':
                    print(f"💰 STAKE INPUT:")
                    if element.get('class'):
                        print(f"   CSS: .{element['class'].replace(' ', '.')}")
                    if element.get('name'):
                        print(f"   CSS: input[name='{element['name']}']")
                    if element.get('placeholder'):
                        print(f"   CSS: input[placeholder*='{element['placeholder']}']")
                    print()
        
        print(f"\n📊 Summary: Found {len(found_elements)} relevant elements")
        print("📸 Check betika_page_full.png for visual reference")
        print("📄 Check betika_page_source.html for HTML structure")
        
        return found_elements
        
    except Exception as e:
        print(f"❌ Error during inspection: {e}")
        return []
    
    finally:
        print("\n🌐 Browser will stay open for manual inspection...")
        print("Press Enter to close browser...")
        input()
        driver.quit()
        print("👋 Browser closed")

if __name__ == "__main__":
    inspect_betika_page()
