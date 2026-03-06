"""
Simple Mega Roulette Monitor
Manual approach to find the game and monitor results
"""

import time
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def simple_roulette_monitor():
    """Simple monitor with manual inspection"""
    
    # Setup browser with visible window
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1400,900")
    # Don't use headless so we can see what's happening
    
    driver = webdriver.Chrome(options=options)
    
    try:
        # Navigate to Mega Roulette
        url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
        print(f"🎯 Opening: {url}")
        driver.get(url)
        
        print("⏳ Please wait 25 seconds for the game to load completely...")
        print("👀 You should see the Betika page open in Chrome")
        print("🎮 Make sure you're logged into Betika!")
        
        # Wait longer for manual loading
        time.sleep(25)
        
        # Check if we're still on the page
        try:
            current_url = driver.current_url
            print(f"📍 Current URL: {current_url}")
            title = driver.title
            print(f"📄 Page title: {title}")
        except:
            print("❌ Browser window closed!")
            return
        
        # Look for iframes
        print("\n🔍 Looking for iframes...")
        try:
            iframes = driver.find_elements(By.TAG_NAME, "iframe")
            print(f"📋 Found {len(iframes)} iframes")
            
            for i, iframe in enumerate(iframes):
                try:
                    src = iframe.get_attribute('src') or "no-src"
                    width = iframe.get_attribute('width') or "no-width"
                    height = iframe.get_attribute('height') or "no-height"
                    
                    print(f"   Iframe {i}:")
                    print(f"     src: {src[:100]}...")
                    print(f"     size: {width}x{height}")
                    
                except Exception as e:
                    print(f"   Iframe {i}: Error getting info - {e}")
        except Exception as e:
            print(f"❌ Error finding iframes: {e}")
        
        # Try to find game content by checking each iframe
        print("\n🎮 Checking iframes for game content...")
        
        for i, iframe in enumerate(iframes):
            try:
                print(f"\n🔍 Checking iframe {i}...")
                driver.switch_to.frame(iframe)
                time.sleep(2)
                
                # Get iframe content
                iframe_source = driver.page_source
                
                # Check for game-related keywords
                keywords = ['roulette', 'pragmatic', 'casino', 'bet', 'game', 'wheel', 'number']
                found_keywords = []
                for keyword in keywords:
                    if keyword.lower() in iframe_source.lower():
                        found_keywords.append(keyword)
                
                if found_keywords:
                    print(f"   🎯 FOUND GAME CONTENT! Keywords: {found_keywords}")
                    
                    # Look for numbers in this iframe
                    number_patterns = [
                        r'>([0-9]{1,2})<',
                        r'"(\d{1,2})"',
                        r"'(\d{1,2})'",
                        r'(\d{1,2})\s*<\/span>',
                    ]
                    
                    found_numbers = set()
                    for pattern in number_patterns:
                        matches = re.findall(pattern, iframe_source)
                        for match in matches:
                            num = int(match)
                            if 0 <= num <= 36:
                                found_numbers.add(num)
                    
                    if found_numbers:
                        print(f"   🎲 Found numbers: {sorted(found_numbers)}")
                        
                        # This is likely our game iframe - start monitoring
                        print(f"   🚀 Starting monitoring on iframe {i}...")
                        print("   ⏱️  Monitoring for 60 seconds...")
                        
                        last_number = None
                        for attempt in range(20):  # 20 attempts = ~60 seconds
                            try:
                                # Get fresh content
                                current_source = driver.page_source
                                
                                # Look for current numbers
                                current_numbers = set()
                                for pattern in number_patterns:
                                    matches = re.findall(pattern, current_source)
                                    for match in matches:
                                        num = int(match)
                                        if 0 <= num <= 36:
                                            current_numbers.add(num)
                                
                                if current_numbers:
                                    current_number = max(current_numbers)  # Get highest number
                                    
                                    if current_number != last_number:
                                        last_number = current_number
                                        color = "GREEN" if current_number == 0 else ("RED" if current_number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36] else "BLACK")
                                        print(f"   🎯 RESULT #{attempt}: {current_number} ({color}) at {time.strftime('%H:%M:%S')}")
                                
                                if attempt % 5 == 0:
                                    print(f"   🔍 Monitoring... attempt {attempt}/20")
                                
                                time.sleep(3)
                                
                            except Exception as e:
                                print(f"   ⚠️ Monitoring error: {e}")
                                time.sleep(2)
                        
                        print("   ✅ Monitoring completed!")
                        break  # Found and monitored our game
                    else:
                        print(f"   ❌ No numbers found in this iframe")
                else:
                    print(f"   ❌ No game content in this iframe")
                
                # Switch back to main content
                driver.switch_to.default_content()
                
            except Exception as e:
                print(f"   ⚠️ Error checking iframe {i}: {e}")
                try:
                    driver.switch_to.default_content()
                except:
                    pass
        
        print("\n✅ Process completed! Browser will stay open for 30 seconds for manual inspection...")
        time.sleep(30)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        print("👋 Closing browser...")
        driver.quit()

if __name__ == "__main__":
    print("🎲 Simple Mega Roulette Monitor")
    print("=" * 50)
    print("This will:")
    print("1. Open Chrome to the Mega Roulette page")
    print("2. Wait for you to login (if needed)")
    print("3. Find the game iframe")
    print("4. Monitor for roulette results")
    print("=" * 50)
    
    input("Press Enter to start...")
    simple_roulette_monitor()
