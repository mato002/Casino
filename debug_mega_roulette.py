"""
Debug Mega Roulette Connection
Test script to see what the bot can find on the page
"""

import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def debug_mega_roulette():
    """Debug the Mega Roulette page to see what elements are available"""
    
    # Setup browser
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    
    driver = webdriver.Chrome(options=options)
    
    try:
        # Navigate to Mega Roulette
        url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        print(f"🎯 Navigating to: {url}")
        driver.get(url)
        
        # Wait for page to load
        print("⏳ Waiting 15 seconds for page to load...")
        time.sleep(15)
        
        # Basic page info
        print(f"📄 Page title: {driver.title}")
        print(f"🌐 Current URL: {driver.current_url}")
        
        # Look for iframes
        iframes = driver.find_elements(By.TAG_NAME, "iframe")
        print(f"📋 Found {len(iframes)} iframes")
        
        for i, iframe in enumerate(iframes):
            try:
                src = iframe.get_attribute('src')
                print(f"   Iframe {i}: {src}")
            except:
                print(f"   Iframe {i}: Could not get src")
        
        # Look for common game elements
        selectors_to_check = [
            "iframe",
            ".game-container",
            ".pragmatic-game", 
            ".roulette-wheel",
            ".casino-game",
            "[data-game-id]",
            "script",
            ".number-display",
            ".result"
        ]
        
        print("\n🔍 Checking for game elements:")
        for selector in selectors_to_check:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                if elements:
                    print(f"   ✅ {selector}: {len(elements)} found")
                else:
                    print(f"   ❌ {selector}: 0 found")
            except Exception as e:
                print(f"   ⚠️ {selector}: Error - {e}")
        
        # Save page source for inspection
        with open('debug_page_source.html', 'w', encoding='utf-8') as f:
            f.write(driver.page_source)
        print(f"\n💾 Page source saved to debug_page_source.html")
        
        # Look for any text that might contain numbers
        print("\n🔍 Looking for number patterns in page text...")
        page_text = driver.page_source
        
        import re
        # Look for patterns that might be roulette numbers
        patterns = [
            r'>([0-9]{1,2})<',  # Numbers between tags
            r'"(\d{1,2})"',     # Numbers in quotes
            r'number["\']?\s*[:=]\s*["\']?(\d+)["\']?',  # Number fields
        ]
        
        found_numbers = set()
        for pattern in patterns:
            matches = re.findall(pattern, page_text)
            for match in matches:
                num = int(match)
                if 0 <= num <= 36:  # Valid roulette numbers
                    found_numbers.add(num)
        
        if found_numbers:
            print(f"   🎯 Found possible roulette numbers: {sorted(found_numbers)}")
        else:
            print("   ❌ No roulette numbers found in page source")
        
        # Check iframes content
        print("\n🔍 Checking iframe content...")
        for i, iframe in enumerate(iframes[:3]):  # Check first 3 iframes
            try:
                driver.switch_to.frame(iframe)
                iframe_text = driver.page_source
                
                # Look for numbers in iframe
                iframe_numbers = set()
                for pattern in patterns:
                    matches = re.findall(pattern, iframe_text)
                    for match in matches:
                        num = int(match)
                        if 0 <= num <= 36:
                            iframe_numbers.add(num)
                
                if iframe_numbers:
                    print(f"   🎯 Iframe {i} contains numbers: {sorted(iframe_numbers)}")
                else:
                    print(f"   ❌ Iframe {i}: No numbers found")
                
                driver.switch_to.default_content()
                
            except Exception as e:
                print(f"   ⚠️ Could not check iframe {i}: {e}")
                try:
                    driver.switch_to.default_content()
                except:
                    pass
        
        print("\n✅ Debug completed! Check the generated files for more info.")
        print("💡 Keep the browser open for 30 seconds to inspect manually...")
        time.sleep(30)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        driver.quit()

if __name__ == "__main__":
    debug_mega_roulette()
