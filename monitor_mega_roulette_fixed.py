"""
Fixed Mega Roulette Monitor
Specifically targets the iframe containing the Pragmatic game
"""

import time
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def monitor_mega_roulette_fixed():
    """Monitor Mega Roulette with iframe targeting"""
    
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
        print("⏳ Waiting 20 seconds for game to fully load...")
        time.sleep(20)
        
        # Look for the game iframe
        print("🔍 Looking for game iframe...")
        
        # Try different iframe selectors
        iframe_selectors = [
            "iframe[src*='pragmatic']",
            "iframe[src*='casino']",
            "iframe[src*='game']",
            "iframe:not([src*='doubleclick'])",
            "iframe:not([src*='google'])",
            "iframe:not([src*='facebook'])",
            "iframe:not([src*='analytics'])",
            "iframe[src]",
            "iframe"
        ]
        
        game_iframe = None
        
        for selector in iframe_selectors:
            try:
                iframes = driver.find_elements(By.CSS_SELECTOR, selector)
                print(f"   Testing selector '{selector}': {len(iframes)} iframes found")
                
                for i, iframe in enumerate(iframes):
                    src = iframe.get_attribute('src') or "no-src"
                    width = iframe.get_attribute('width') or "no-width"
                    height = iframe.get_attribute('height') or "no-height"
                    
                    # Skip obvious ad/tracking iframes
                    if any(skip in src.lower() for skip in ['doubleclick', 'google', 'facebook', 'analytics']):
                        print(f"     Skipping iframe {i}: {src[:50]}... (tracking/ad)")
                        continue
                    
                    print(f"     Iframe {i}: src={src[:80]}..., width={width}, height={height}")
                    
                    # This might be our game iframe
                    if (src == "about:blank" or src == "javascript:\"\"" or 
                        'pragmatic' in src.lower() or 'casino' in src.lower() or
                        (width and height and int(width) > 400 and int(height) > 300)):
                        
                        game_iframe = iframe
                        print(f"     🎯 Found potential game iframe: {i}")
                        break
                
                if game_iframe:
                    break
                    
            except Exception as e:
                print(f"   Error with selector '{selector}': {e}")
                continue
        
        if not game_iframe:
            print("❌ No game iframe found, trying all iframes...")
            all_iframes = driver.find_elements(By.TAG_NAME, "iframe")
            print(f"Found {len(all_iframes)} total iframes")
            
            for i, iframe in enumerate(all_iframes):
                try:
                    driver.switch_to.frame(iframe)
                    time.sleep(2)
                    
                    # Check if this iframe contains game content
                    page_source = driver.page_source.lower()
                    if any(keyword in page_source for keyword in ['roulette', 'pragmatic', 'casino', 'game', 'bet']):
                        print(f"🎯 Iframe {i} contains game content!")
                        game_iframe = iframe
                        break
                    
                    driver.switch_to.default_content()
                    
                except Exception as e:
                    driver.switch_to.default_content()
                    continue
        
        if not game_iframe:
            print("❌ Could not find game iframe. Exiting.")
            return
        
        # Switch to the game iframe
        print("🎮 Switching to game iframe...")
        driver.switch_to.frame(game_iframe)
        time.sleep(3)
        
        # Monitor for results in the iframe
        print("🔍 Starting to monitor for roulette results...")
        last_number = None
        
        for attempt in range(100):  # Monitor for 100 attempts
            try:
                # Get iframe page source
                iframe_source = driver.page_source
                
                # Look for roulette numbers using multiple patterns
                number_patterns = [
                    r'>([0-9]{1,2})<',           # Numbers between HTML tags
                    r'"(\d{1,2})"',              # Numbers in quotes
                    r"'(\d{1,2})'",              # Numbers in single quotes
                    r'class="[^"]*number[^"]*"[^>]*>(\d{1,2})',  # Number classes
                    r'data-number=["\']?(\d+)["\']?',  # Data attributes
                    r'value=["\']?(\d+)["\']?',  # Value attributes
                    r'(\d{1,2})\s*<\/span>',     # Numbers in spans
                ]
                
                found_numbers = set()
                for pattern in number_patterns:
                    matches = re.findall(pattern, iframe_source)
                    for match in matches:
                        num = int(match)
                        if 0 <= num <= 36:  # Valid roulette numbers
                            found_numbers.add(num)
                
                if found_numbers:
                    # Get the most recent number (just use max for now)
                    current_number = max(found_numbers)
                    
                    if current_number != last_number:
                        last_number = current_number
                        print(f"🎯 ROULETTE RESULT: {current_number}")
                        
                        # Determine color
                        if current_number == 0:
                            color = "GREEN"
                        elif current_number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
                            color = "RED"
                        else:
                            color = "BLACK"
                        
                        print(f"   Color: {color}")
                        print(f"   Time: {time.strftime('%H:%M:%S')}")
                        print("-" * 40)
                
                if attempt % 10 == 0:
                    print(f"🔍 Monitoring attempt {attempt}/100...")
                
                time.sleep(3)  # Wait 3 seconds between checks
                
            except Exception as e:
                print(f"⚠️ Error on attempt {attempt}: {e}")
                try:
                    driver.switch_to.default_content()
                    driver.switch_to.frame(game_iframe)
                except:
                    pass
                time.sleep(2)
        
        print("✅ Monitoring completed!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        try:
            driver.switch_to.default_content()
        except:
            pass
        driver.quit()

if __name__ == "__main__":
    monitor_mega_roulette_fixed()
