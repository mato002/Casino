#!/usr/bin/env python3
"""
Direct Browser Monitor for Betika Mega Roulette
Shows the actual Chrome browser where the bot operates
"""

import time
import threading
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import re

class DirectBetikaMonitor:
    def __init__(self):
        self.driver = None
        self.monitoring = False
        self.credentials = self.load_credentials()
        
    def load_credentials(self):
        """Load Betika login credentials"""
        try:
            with open('betika_credentials.json', 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print("❌ Credentials file not found: betika_credentials.json")
            print("📝 Please create credentials file with format:")
            print("{")
            print("  \"phone\": \"2547XXXXXXXXX\",")
            print("  \"password\": \"your_password\"")
            print("}")
            return None
        except Exception as e:
            print(f"❌ Error loading credentials: {e}")
            return None
    
    def auto_login(self):
        """Automatically log into Betika"""
        if not self.credentials:
            print("❌ No credentials available for login")
            return False
        
        try:
            print("🔐 Starting automatic login...")
            
            # Navigate to login page first
            login_url = "https://www.betika.com/en-ke/login"
            self.driver.get(login_url)
            time.sleep(5)
            
            print(f"📱 Phone: {self.credentials['phone'][:7]}****")
            
            # Wait for login form to load
            try:
                # Look for phone input field
                phone_input = WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.NAME, "phone"))
                )
                phone_input.clear()
                phone_input.send_keys(self.credentials['phone'])
                print("✅ Phone number entered")
                
                # Look for password input field
                password_input = self.driver.find_element(By.NAME, "password")
                password_input.clear()
                password_input.send_keys(self.credentials['password'])
                print("✅ Password entered")
                
                # Click login button
                login_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
                login_button.click()
                print("🔑 Login button clicked")
                
                # Wait for login to complete
                time.sleep(10)
                
                # Check if login was successful
                if "dashboard" in self.driver.current_url.lower() or "casino" in self.driver.current_url.lower():
                    print("✅ Login successful!")
                    return True
                else:
                    print("❌ Login may have failed - checking for errors...")
                    print(f"Current URL: {self.driver.current_url}")
                    return False
                    
            except TimeoutException:
                print("❌ Login form not found within timeout")
                return False
                
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False
        
    def setup_browser(self):
        """Setup Chrome browser with visible window"""
        options = Options()
        # Don't use headless - show the browser window
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1400,900")
        options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        
        try:
            self.driver = webdriver.Chrome(options=options)
            print("✅ Chrome browser opened successfully!")
            return True
        except Exception as e:
            print(f"❌ Failed to open Chrome: {e}")
            return False
    
    def navigate_to_mega_roulette(self):
        """Navigate to Betika Mega Roulette"""
        try:
            print("🌐 Navigating to Betika Mega Roulette...")
            url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
            self.driver.get(url)
            
            print("⏳ Waiting for page to load...")
            time.sleep(10)  # Wait for initial page load
            
            print(f"📄 Page title: {self.driver.title}")
            print(f"🌐 Current URL: {self.driver.current_url}")
            
            return True
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def start_monitoring(self):
        """Start monitoring the live game with auto-login"""
        if not self.setup_browser():
            return False
        
        # Auto-login first
        if not self.auto_login():
            print("❌ Failed to login, continuing without login...")
        
        if not self.navigate_to_mega_roulette():
            return False
        
        self.monitoring = True
        print("🎯 STARTING LIVE MONITORING...")
        print("👁️ Watching for roulette results...")
        print("🤖 Bot will detect results automatically")
        print("⏹️  Close browser window to stop monitoring")
        print()
        
        last_number = None
        attempt_count = 0
        
        try:
            while self.monitoring:
                attempt_count += 1
                
                if attempt_count % 10 == 1:
                    print(f"🔍 Monitoring attempt #{attempt_count} - Scanning for results...")
                
                # Try to find game elements
                try:
                    # Look for any numbers on the page
                    page_source = self.driver.page_source
                    
                    # Find roulette numbers using multiple patterns
                    number_patterns = [
                        r'>([0-9]{1,2})<',
                        r'"(\d{1,2})"',
                        r"'(\d{1,2})'",
                        r'>(\d{1,2})\s*<\/span>',
                        r'class="[^"]*number[^"]*"[^>]*>(\d{1,2})',
                        r'data-number=["\']?(\d+)["\']?',
                        r'value=["\']?(\d+)["\']?',
                    ]
                    
                    found_numbers = set()
                    for pattern in number_patterns:
                        matches = re.findall(pattern, page_source)
                        for match in matches:
                            try:
                                num = int(match)
                                if 0 <= num <= 36:
                                    found_numbers.add(num)
                            except:
                                continue
                    
                    if found_numbers:
                        # Get the most recent number
                        current_number = max(found_numbers)
                        
                        if current_number != last_number:
                            last_number = current_number
                            
                            # Determine color
                            if current_number == 0:
                                color = "ZERO"
                            elif current_number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
                                color = "RED"
                            else:
                                color = "BLACK"
                            
                            print(f"🎯 RESULT DETECTED: {current_number} ({color})")
                            print(f"⏰ Time: {time.strftime('%H:%M:%S')}")
                            print("-" * 40)
                    
                    time.sleep(2)  # Check every 2 seconds
                    
                except Exception as e:
                    print(f"⚠️ Monitoring error: {e}")
                    time.sleep(3)
                    
        except KeyboardInterrupt:
            print("\n⏹️  Monitoring stopped by user")
            
        except Exception as e:
            print(f"❌ Monitoring error: {e}")
            
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        self.monitoring = False
        if self.driver:
            print("🧹 Cleaning up...")
            time.sleep(2)  # Give user time to see final state
            self.driver.quit()
            print("✅ Browser closed")

if __name__ == "__main__":
    print("🚀 DIRECT BETIKA MEGA ROULETTE MONITOR")
    print("=" * 50)
    print("🌐 This will open Chrome and navigate to Betika")
    print("👁️ You will see the actual browser window")
    print("🤖 The bot will monitor live results")
    print("⏹️  Close the browser window to stop")
    print()
    
    monitor = DirectBetikaMonitor()
    monitor.start_monitoring()
