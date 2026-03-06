"""
Real Betika Game Monitor
Connects to actual Betika games to get real results
"""

import requests
import time
import json
import re
from typing import Optional, Dict, Any
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import websocket
import threading

from .betika_integration import BetikaGameType, BetikaResultType, BetikaGameResult

class BetikaRealMonitor:
    """Real-time Betika game monitoring"""
    
    def __init__(self, game_type: BetikaGameType = BetikaGameType.ROULETTE):
        self.game_type = game_type
        self.driver = None
        self.is_monitoring = False
        self.last_result = None
        self.result_callback = None
        
        # Betika URLs
        self.betika_base_url = "https://www.betika.com"
        self.game_urls = {
            BetikaGameType.ROULETTE: "https://www.betika.com/en-ke/casino/live-casino/roulette",
            BetikaGameType.MEGA_ROULETTE: "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games",
            BetikaGameType.AVIATOR: "https://www.betika.com/en-ke/casino/aviator",
            BetikaGameType.CRASH: "https://www.betika.com/en-ke/casino/crash"
        }
    
    def setup_browser(self, headless: bool = True):
        """Setup Chrome browser for monitoring"""
        options = Options()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        
        try:
            self.driver = webdriver.Chrome(options=options)
            print("✅ Browser setup successful")
            return True
        except Exception as e:
            print(f"❌ Browser setup failed: {e}")
            return False
    
    def start_monitoring(self, result_callback):
        """Start real-time monitoring"""
        if not self.setup_browser():
            return False
        
        self.result_callback = result_callback
        self.is_monitoring = True
        
        if self.game_type == BetikaGameType.ROULETTE:
            return self._monitor_roulette()
        elif self.game_type == BetikaGameType.MEGA_ROULETTE:
            return self._monitor_mega_roulette()
        elif self.game_type == BetikaGameType.AVIATOR:
            return self._monitor_aviator()
        else:
            print(f"❌ Monitoring not implemented for {self.game_type.value}")
            return False
    
    def _monitor_roulette(self):
        """Monitor live roulette game"""
        try:
            url = self.game_urls[self.game_type]
            print(f"🎯 Navigating to roulette: {url}")
            self.driver.get(url)
            
            # Wait for game to load
            WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((By.CLASS_NAME, "roulette-wheel"))
            )
            
            print("✅ Roulette game loaded successfully")
            
            # Monitor for results
            last_number = None
            
            while self.is_monitoring:
                try:
                    # Look for the latest result (this will vary based on Betika's actual HTML)
                    result_elements = self.driver.find_elements(By.CLASS_NAME, "last-number")
                    
                    if result_elements:
                        current_number_text = result_elements[0].text.strip()
                        
                        # Extract number from text
                        number_match = re.search(r'\d+', current_number_text)
                        if number_match:
                            current_number = int(number_match.group())
                            
                            # Check if this is a new result
                            if current_number != last_number:
                                last_number = current_number
                                result = self._parse_roulette_result(current_number)
                                
                                if result and self.result_callback:
                                    self.result_callback(result)
                    
                    time.sleep(2)  # Check every 2 seconds
                    
                except Exception as e:
                    print(f"⚠️ Monitoring error: {e}")
                    time.sleep(5)
                    
        except TimeoutException:
            print("❌ Failed to load roulette game")
            return False
        except Exception as e:
            print(f"❌ Roulette monitoring error: {e}")
            return False
    
    def _monitor_mega_roulette(self):
        """Monitor Mega Roulette game specifically"""
        try:
            url = self.game_urls[self.game_type]
            print(f"🎯 Navigating to Mega Roulette: {url}")
            self.driver.get(url)
            
            # Wait longer for Pragmatic game to load
            print("⏳ Waiting for Mega Roulette game to load...")
            time.sleep(25)  # Increased wait time for full loading
            
            # Debug: Print page info
            print(f"📄 Page title: {self.driver.title}")
            print(f"🌐 Current URL: {self.driver.current_url}")
            
            # Check if we're on the right page
            if "betika" not in self.driver.current_url.lower():
                print("⚠️ Not on Betika website!")
                return False
            
            # Find all iframes
            print("🔍 Looking for game iframe...")
            iframes = self.driver.find_elements(By.TAG_NAME, "iframe")
            print(f"📋 Found {len(iframes)} iframes")
            
            game_iframe = None
            iframe_index = -1
            
            # Check each iframe for game content
            for i, iframe in enumerate(iframes):
                try:
                    src = iframe.get_attribute('src') or "no-src"
                    
                    # Skip obvious ad/tracking iframes
                    if any(skip in src.lower() for skip in ['doubleclick', 'google', 'facebook', 'analytics']):
                        continue
                    
                    # Switch to iframe to check content
                    self.driver.switch_to.frame(iframe)
                    time.sleep(1)
                    
                    iframe_source = self.driver.page_source.lower()
                    
                    # Check for game-related keywords
                    if any(keyword in iframe_source for keyword in ['roulette', 'pragmatic', 'casino', 'bet', 'game']):
                        print(f"🎯 Found game content in iframe {i}")
                        game_iframe = iframe
                        iframe_index = i
                        break
                    
                    self.driver.switch_to.default_content()
                    
                except Exception as e:
                    try:
                        self.driver.switch_to.default_content()
                    except:
                        pass
                    continue
            
            if not game_iframe:
                print("❌ No game iframe found!")
                return False
            
            print(f"✅ Using iframe {iframe_index} for monitoring")
            
            # Stay in the game iframe for monitoring
            print("🔍 Starting real-time monitoring...")
            
            last_number = None
            attempt_count = 0
            
            while self.is_monitoring:
                attempt_count += 1
                try:
                    if attempt_count % 20 == 1:  # Every 20 attempts, print status
                        print(f"🔍 Monitoring attempt #{attempt_count} - Looking for results...")
                    
                    # Get current iframe source
                    iframe_source = self.driver.page_source
                    
                    # Look for roulette numbers with multiple patterns
                    number_patterns = [
                        r'>([0-9]{1,2})<',           # Numbers between HTML tags
                        r'"(\d{1,2})"',              # Numbers in quotes  
                        r"'(\d{1,2})'",              # Numbers in single quotes
                        r'>(\d{1,2})\s*<\/span>',    # Numbers in spans
                        r'class="[^"]*number[^"]*"[^>]*>(\d{1,2})',  # Number classes
                        r'data-number=["\']?(\d+)["\']?',  # Data attributes
                        r'value=["\']?(\d+)["\']?',  # Value attributes
                        r'(\d{1,2})\s*\n',          # Numbers followed by newline
                    ]
                    
                    found_numbers = set()
                    for pattern in number_patterns:
                        matches = re.findall(pattern, iframe_source)
                        for match in matches:
                            try:
                                num = int(match)
                                if 0 <= num <= 36:  # Valid roulette numbers
                                    found_numbers.add(num)
                            except:
                                continue
                    
                    # Get the most recent number (use max for simplicity, could be improved)
                    if found_numbers:
                        current_number = max(found_numbers)
                        
                        # Only process if it's a new number
                        if current_number != last_number:
                            last_number = current_number
                            result = self._parse_roulette_result(current_number)
                            
                            if result and self.result_callback:
                                print(f"🎯 MEGA ROULETTE RESULT: {result}")
                                self.result_callback(result)
                    
                    time.sleep(2)  # Check every 2 seconds
                    
                except Exception as e:
                    print(f"⚠️ Mega Roulette monitoring error: {e}")
                    # Try to switch back to iframe if lost
                    try:
                        self.driver.switch_to.default_content()
                        self.driver.switch_to.frame(game_iframe)
                    except:
                        pass
                    time.sleep(3)
                    
        except Exception as e:
            print(f"❌ Mega Roulette monitoring error: {e}")
            import traceback
            traceback.print_exc()
            return False
        finally:
            # Always switch back to default content
            try:
                self.driver.switch_to.default_content()
            except:
                pass
    
    def _monitor_aviator(self):
        """Monitor Aviator game"""
        try:
            url = self.game_urls[self.game_type]
            print(f"✈️ Navigating to Aviator: {url}")
            self.driver.get(url)
            
            # Wait for game to load
            WebDriverWait(self.driver, 20).until(
                EC.presence_of_element_located((By.CLASS_NAME, "aviator-game"))
            )
            
            print("✅ Aviator game loaded successfully")
            
            last_multiplier = None
            
            while self.is_monitoring:
                try:
                    # Look for crash multiplier
                    multiplier_elements = self.driver.find_elements(By.CLASS_NAME, "crash-multiplier")
                    
                    if multiplier_elements:
                        multiplier_text = multiplier_elements[0].text.strip()
                        
                        # Extract multiplier
                        multiplier_match = re.search(r'(\d+\.?\d*)x', multiplier_text)
                        if multiplier_match:
                            current_multiplier = float(multiplier_match.group(1))
                            
                            # Check if this is a new result
                            if current_multiplier != last_multiplier:
                                last_multiplier = current_multiplier
                                result = self._parse_aviator_result(current_multiplier)
                                
                                if result and self.result_callback:
                                    self.result_callback(result)
                    
                    time.sleep(1)  # Aviator is faster, check every second
                    
                except Exception as e:
                    print(f"⚠️ Aviator monitoring error: {e}")
                    time.sleep(3)
                    
        except TimeoutException:
            print("❌ Failed to load Aviator game")
            return False
        except Exception as e:
            print(f"❌ Aviator monitoring error: {e}")
            return False
    
    def _parse_roulette_result(self, number: int) -> Optional[BetikaGameResult]:
        """Parse roulette number into BetikaGameResult"""
        try:
            if number == 0:
                result_type = BetikaResultType.ZERO
            else:
                # Determine color
                if number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
                    result_type = BetikaResultType.RED
                else:
                    result_type = BetikaResultType.BLACK
            
            return BetikaGameResult(
                game_type=BetikaGameType.ROULETTE,
                result_type=result_type,
                number=number
            )
        except Exception as e:
            print(f"❌ Error parsing roulette result: {e}")
            return None
    
    def _parse_aviator_result(self, multiplier: float) -> Optional[BetikaGameResult]:
        """Parse Aviator multiplier into BetikaGameResult"""
        try:
            if multiplier < 2.0:
                result_type = BetikaResultType.CRASH_UNDER_2X
            elif multiplier < 5.0:
                result_type = BetikaResultType.CRASH_2X_TO_5X
            elif multiplier < 10.0:
                result_type = BetikaResultType.CRASH_5X_TO_10X
            else:
                result_type = BetikaResultType.CRASH_OVER_10X
            
            return BetikaGameResult(
                game_type=BetikaGameType.AVIATOR,
                result_type=result_type,
                multiplier=multiplier
            )
        except Exception as e:
            print(f"❌ Error parsing Aviator result: {e}")
            return None
    
    def stop_monitoring(self):
        """Stop monitoring and cleanup"""
        self.is_monitoring = False
        if self.driver:
            self.driver.quit()
            self.driver = None
        print("⏹️ Monitoring stopped")

class BetikaAPIMonitor:
    """Alternative: Monitor Betika via API endpoints (if available)"""
    
    def __init__(self, game_type: BetikaGameType):
        self.game_type = game_type
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        # API endpoints (these would need to be discovered/reverse-engineered)
        self.api_endpoints = {
            BetikaGameType.ROULETTE: "https://api.betika.com/v1/roulette/results",
            BetikaGameType.AVIATOR: "https://api.betika.com/v1/aviator/results"
        }
    
    def get_latest_results(self, limit: int = 10) -> list:
        """Get latest results from API"""
        try:
            url = self.api_endpoints.get(self.game_type)
            if not url:
                return []
            
            response = self.session.get(url, params={'limit': limit})
            response.raise_for_status()
            
            data = response.json()
            return self._parse_api_response(data)
            
        except Exception as e:
            print(f"❌ API error: {e}")
            return []
    
    def _parse_api_response(self, data: Dict[Any, Any]) -> list:
        """Parse API response into BetikaGameResult objects"""
        results = []
        
        try:
            for item in data.get('results', []):
                if self.game_type == BetikaGameType.ROULETTE:
                    number = item.get('number')
                    if number is not None:
                        result = self._parse_roulette_result(number)
                        if result:
                            results.append(result)
                
                elif self.game_type == BetikaGameType.AVIATOR:
                    multiplier = item.get('multiplier')
                    if multiplier is not None:
                        result = self._parse_aviator_result(multiplier)
                        if result:
                            results.append(result)
        
        except Exception as e:
            print(f"❌ Error parsing API response: {e}")
        
        return results

# Usage example and integration helper
def create_betika_monitor(game_type: BetikaGameType, use_browser: bool = True) -> BetikaRealMonitor:
    """Factory function to create appropriate monitor"""
    if use_browser:
        return BetikaRealMonitor(game_type)
    else:
        return BetikaAPIMonitor(game_type)
