"""
Real Betika API Integration
Live connection to Betika betting platform
"""

import requests
import time
import json
import hashlib
import hmac
from typing import Optional, Dict, List
from datetime import datetime, timedelta
from dataclasses import dataclass
import asyncio
import aiohttp
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import undetected_chromedriver as uc

@dataclass
class BetikaGame:
    id: str
    name: str
    type: str  # roulette, mega_roulette, aviator
    status: str  # open, closed, suspended
    min_stake: float
    max_stake: float
    current_odds: Dict
    last_results: List[int]
    next_result_time: datetime

@dataclass
class BetikaBet:
    id: str
    game_id: str
    stake: float
    selection: str
    odds: float
    status: str
    placed_at: datetime
    result: Optional[int]
    profit: float

class RealBetikaAPI:
    def __init__(self):
        self.base_url = "https://www.betika.com"
        self.api_url = "https://api.betika.com/v1"
        self.session = requests.Session()
        
        # Authentication
        self.username = None
        self.password = None
        self.auth_token = None
        self.logged_in = False
        
        # Selenium for web scraping
        self.driver = None
        self.use_selenium = True
        
        # Rate limiting
        self.requests_per_minute = 30
        self.last_request_time = 0
        
        # Game tracking
        self.active_games = {}
        self.game_history = {}
        
        # Real-time monitoring
        self.monitoring_active = False
        self.monitoring_thread = None
        
        # WebSocket connection (if available)
        self.websocket_url = "wss://ws.betika.com/realtime"
        self.websocket_connected = False
        
        print("🌐 Real Betika API integration initialized")
    
    def setup_selenium(self):
        """Setup Selenium WebDriver for web scraping"""
        try:
            options = uc.ChromeOptions()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
            
            self.driver = uc.Chrome(options=options)
            self.driver.set_page_load_timeout(30)
            
            print("🚀 Selenium WebDriver setup complete")
            return True
            
        except Exception as e:
            print(f"❌ Selenium setup error: {e}")
            return False
    
    def login(self, username: str, password: str) -> Dict:
        """Login to Betika platform"""
        try:
            self.username = username
            self.password = password
            
            if self.use_selenium:
                return self._login_selenium()
            else:
                return self._login_api()
                
        except Exception as e:
            print(f"❌ Login error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _login_selenium(self) -> Dict:
        """Login using Selenium WebDriver"""
        try:
            if not self.driver:
                self.setup_selenium()
            
            # Navigate to Betika
            self.driver.get(f"{self.base_url}/login")
            time.sleep(2)
            
            # Find login elements
            username_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.NAME, "username"))
            )
            password_field = self.driver.find_element(By.NAME, "password")
            login_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
            
            # Enter credentials
            username_field.clear()
            username_field.send_keys(self.username)
            password_field.clear()
            password_field.send_keys(self.password)
            
            # Click login
            login_button.click()
            time.sleep(3)
            
            # Check if login successful
            if "dashboard" in self.driver.current_url.lower() or "home" in self.driver.current_url.lower():
                self.logged_in = True
                
                # Get auth token from cookies/local storage
                self._extract_auth_token()
                
                print(f"✅ Successfully logged in as {self.username}")
                return {'success': True, 'message': 'Login successful'}
            else:
                error_msg = "Login failed - check credentials"
                print(f"❌ {error_msg}")
                return {'success': False, 'message': error_msg}
                
        except Exception as e:
            print(f"❌ Selenium login error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _login_api(self) -> Dict:
        """Login using API"""
        try:
            # Rate limiting
            self._rate_limit()
            
            login_data = {
                'username': self.username,
                'password': self.password,
                'device_id': self._generate_device_id(),
                'timestamp': int(time.time())
            }
            
            response = self.session.post(
                f"{self.api_url}/auth/login",
                json=login_data,
                headers=self._get_headers()
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    self.auth_token = data.get('token')
                    self.logged_in = True
                    
                    # Set auth header
                    self.session.headers.update({
                        'Authorization': f'Bearer {self.auth_token}'
                    })
                    
                    print(f"✅ API login successful as {self.username}")
                    return {'success': True, 'message': 'API login successful'}
                else:
                    return {'success': False, 'message': data.get('message', 'Login failed')}
            else:
                return {'success': False, 'message': f'HTTP {response.status_code}'}
                
        except Exception as e:
            print(f"❌ API login error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _extract_auth_token(self):
        """Extract authentication token from browser"""
        try:
            # Get from localStorage
            auth_token = self.driver.execute_script("return localStorage.getItem('auth_token');")
            if auth_token:
                self.auth_token = auth_token
                return
            
            # Get from cookies
            cookies = self.driver.get_cookies()
            for cookie in cookies:
                if cookie['name'] in ['auth_token', 'token', 'session']:
                    self.auth_token = cookie['value']
                    break
                    
        except Exception as e:
            print(f"⚠️ Could not extract auth token: {e}")
    
    def get_active_games(self) -> List[BetikaGame]:
        """Get active betting games"""
        try:
            if self.use_selenium:
                return self._get_games_selenium()
            else:
                return self._get_games_api()
                
        except Exception as e:
            print(f"❌ Get games error: {e}")
            return []
    
    def _get_games_selenium(self) -> List[BetikaGame]:
        """Get games using Selenium"""
        try:
            # Navigate to roulette section
            self.driver.get(f"{self.base_url}/casino/roulette")
            time.sleep(3)
            
            games = []
            
            # Find game elements
            game_elements = self.driver.find_elements(By.CLASS_NAME, "game-card")
            
            for element in game_elements:
                try:
                    game_id = element.get_attribute('data-game-id')
                    game_name = element.find_element(By.CLASS_NAME, "game-name").text
                    game_type = self._extract_game_type(game_name)
                    
                    # Check if game is active
                    status_element = element.find_element(By.CLASS_NAME, "game-status")
                    status = status_element.text.lower()
                    
                    if status in ['open', 'active']:
                        # Get betting limits
                        limits_text = element.find_element(By.CLASS_NAME, "bet-limits").text
                        min_stake, max_stake = self._parse_betting_limits(limits_text)
                        
                        # Get recent results
                        results = self._get_recent_results(element)
                        
                        game = BetikaGame(
                            id=game_id,
                            name=game_name,
                            type=game_type,
                            status=status,
                            min_stake=min_stake,
                            max_stake=max_stake,
                            current_odds={'red': 2.0, 'black': 2.0, 'green': 35.0},  # Standard roulette odds
                            last_results=results,
                            next_result_time=datetime.now() + timedelta(seconds=30)
                        )
                        
                        games.append(game)
                        self.active_games[game_id] = game
                        
                except Exception as e:
                    print(f"⚠️ Error parsing game element: {e}")
                    continue
            
            print(f"🎮 Found {len(games)} active games")
            return games
            
        except Exception as e:
            print(f"❌ Selenium get games error: {e}")
            return []
    
    def _get_games_api(self) -> List[BetikaGame]:
        """Get games using API"""
        try:
            self._rate_limit()
            
            response = self.session.get(
                f"{self.api_url}/games/active",
                headers=self._get_headers()
            )
            
            if response.status_code == 200:
                data = response.json()
                games = []
                
                for game_data in data.get('games', []):
                    game = BetikaGame(
                        id=game_data['id'],
                        name=game_data['name'],
                        type=game_data['type'],
                        status=game_data['status'],
                        min_stake=game_data['min_stake'],
                        max_stake=game_data['max_stake'],
                        current_odds=game_data['odds'],
                        last_results=game_data.get('last_results', []),
                        next_result_time=datetime.fromisoformat(game_data['next_result'])
                    )
                    
                    games.append(game)
                    self.active_games[game.id] = game
                
                return games
            else:
                print(f"❌ API get games error: HTTP {response.status_code}")
                return []
                
        except Exception as e:
            print(f"❌ API get games error: {e}")
            return []
    
    def place_bet(self, game_id: str, stake: float, selection: str) -> Dict:
        """Place bet on specific game"""
        try:
            if not self.logged_in:
                return {'success': False, 'message': 'Not logged in'}
            
            game = self.active_games.get(game_id)
            if not game:
                return {'success': False, 'message': 'Game not found'}
            
            # Validate stake
            if stake < game.min_stake or stake > game.max_stake:
                return {
                    'success': False, 
                    'message': f'Sake must be between {game.min_stake} and {game.max_stake}'
                }
            
            if self.use_selenium:
                return self._place_bet_selenium(game, stake, selection)
            else:
                return self._place_bet_api(game, stake, selection)
                
        except Exception as e:
            print(f"❌ Place bet error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _place_bet_selenium(self, game: BetikaGame, stake: float, selection: str) -> Dict:
        """Place bet using Selenium"""
        try:
            # Navigate to game page
            self.driver.get(f"{self.base_url}/casino/game/{game.id}")
            time.sleep(2)
            
            # Find betting interface
            bet_interface = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "betting-interface"))
            )
            
            # Select betting option
            selection_map = {
                'red': 'bet-red',
                'black': 'bet-black',
                'green': 'bet-green',
                'odd': 'bet-odd',
                'even': 'bet-even',
                'low': 'bet-low',
                'high': 'bet-high'
            }
            
            bet_button = bet_interface.find_element(By.ID, selection_map.get(selection, selection))
            bet_button.click()
            time.sleep(1)
            
            # Set stake amount
            stake_input = bet_interface.find_element(By.CLASS_NAME, "stake-input")
            stake_input.clear()
            stake_input.send_keys(str(stake))
            
            # Place bet
            place_button = bet_interface.find_element(By.CLASS_NAME, "place-bet-button")
            place_button.click()
            time.sleep(2)
            
            # Check for confirmation
            confirmation = self._check_bet_confirmation()
            
            if confirmation['success']:
                print(f"💰 Bet placed: {stake} on {selection} in {game.name}")
                return confirmation
            else:
                return confirmation
                
        except Exception as e:
            print(f"❌ Selenium place bet error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _place_bet_api(self, game: BetikaGame, stake: float, selection: str) -> Dict:
        """Place bet using API"""
        try:
            self._rate_limit()
            
            bet_data = {
                'game_id': game.id,
                'stake': stake,
                'selection': selection,
                'odds': game.current_odds.get(selection, 2.0),
                'timestamp': int(time.time())
            }
            
            response = self.session.post(
                f"{self.api_url}/bets/place",
                json=bet_data,
                headers=self._get_headers()
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    bet_id = data.get('bet_id')
                    print(f"💰 Bet placed via API: {stake} on {selection} (ID: {bet_id})")
                    return {
                        'success': True,
                        'bet_id': bet_id,
                        'message': 'Bet placed successfully'
                    }
                else:
                    return {'success': False, 'message': data.get('message', 'Bet placement failed')}
            else:
                return {'success': False, 'message': f'HTTP {response.status_code}'}
                
        except Exception as e:
            print(f"❌ API place bet error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _check_bet_confirmation(self) -> Dict:
        """Check if bet was placed successfully"""
        try:
            # Look for confirmation message
            confirmation_elements = self.driver.find_elements(By.CLASS_NAME, "bet-confirmation")
            
            if confirmation_elements:
                confirmation = confirmation_elements[0]
                bet_id = confirmation.get_attribute('data-bet-id')
                message = confirmation.text
                
                return {
                    'success': True,
                    'bet_id': bet_id,
                    'message': message
                }
            else:
                # Check for error messages
                error_elements = self.driver.find_elements(By.CLASS_NAME, "bet-error")
                if error_elements:
                    error_msg = error_elements[0].text
                    return {'success': False, 'message': error_msg}
                else:
                    return {'success': False, 'message': 'No confirmation received'}
                    
        except Exception as e:
            return {'success': False, 'message': f'Confirmation check error: {e}'}
    
    def get_game_results(self, game_id: str) -> List[int]:
        """Get recent results for a game"""
        try:
            game = self.active_games.get(game_id)
            if not game:
                return []
            
            if self.use_selenium:
                return self._get_results_selenium(game)
            else:
                return self._get_results_api(game)
                
        except Exception as e:
            print(f"❌ Get results error: {e}")
            return []
    
    def _get_results_selenium(self, game: BetikaGame) -> List[int]:
        """Get results using Selenium"""
        try:
            # Navigate to game page
            self.driver.get(f"{self.base_url}/casino/game/{game.id}")
            time.sleep(2)
            
            # Find results display
            results_element = self.driver.find_element(By.CLASS_NAME, "recent-results")
            result_numbers = results_element.find_elements(By.CLASS_NAME, "result-number")
            
            results = []
            for number_element in result_numbers:
                number_text = number_element.text.strip()
                if number_text.isdigit():
                    results.append(int(number_text))
            
            # Update game
            game.last_results = results
            self.game_history[game.id] = results
            
            return results
            
        except Exception as e:
            print(f"❌ Selenium get results error: {e}")
            return []
    
    def _get_results_api(self, game: BetikaGame) -> List[int]:
        """Get results using API"""
        try:
            self._rate_limit()
            
            response = self.session.get(
                f"{self.api_url}/games/{game.id}/results",
                headers=self._get_headers()
            )
            
            if response.status_code == 200:
                data = response.json()
                results = data.get('results', [])
                
                # Update game
                game.last_results = results
                self.game_history[game.id] = results
                
                return results
            else:
                print(f"❌ API get results error: HTTP {response.status_code}")
                return []
                
        except Exception as e:
            print(f"❌ API get results error: {e}")
            return []
    
    def start_real_time_monitoring(self, callback=None):
        """Start real-time monitoring of games and results"""
        if self.monitoring_active:
            return {'success': False, 'message': 'Monitoring already active'}
        
        self.monitoring_active = True
        self.monitoring_thread = threading.Thread(
            target=self._monitoring_loop, 
            args=(callback,),
            daemon=True
        )
        self.monitoring_thread.start()
        
        print("📡 Real-time monitoring started")
        return {'success': True, 'message': 'Monitoring started'}
    
    def _monitoring_loop(self, callback):
        """Main monitoring loop"""
        while self.monitoring_active:
            try:
                # Update active games
                games = self.get_active_games()
                
                # Check for new results
                for game in games:
                    old_results = self.game_history.get(game.id, [])
                    new_results = self.get_game_results(game.id)
                    
                    if new_results != old_results and len(new_results) > len(old_results):
                        # New result detected
                        latest_result = new_results[0] if new_results else None
                        
                        if callback:
                            callback({
                                'game_id': game.id,
                                'game_name': game.name,
                                'result': latest_result,
                                'timestamp': datetime.now(),
                                'all_results': new_results
                            })
                        
                        print(f"🎰 New result in {game.name}: {latest_result}")
                
                # Check bet statuses
                self._check_bet_statuses()
                
                time.sleep(5)  # Check every 5 seconds
                
            except Exception as e:
                print(f"❌ Monitoring error: {e}")
                time.sleep(10)
    
    def _check_bet_statuses(self):
        """Check statuses of active bets"""
        # This would check if any bets have been settled
        pass
    
    def stop_monitoring(self):
        """Stop real-time monitoring"""
        self.monitoring_active = False
        if self.monitoring_thread:
            self.monitoring_thread.join(timeout=5)
        
        print("⏹️ Real-time monitoring stopped")
    
    def get_account_balance(self) -> Dict:
        """Get account balance"""
        try:
            if self.use_selenium:
                return self._get_balance_selenium()
            else:
                return self._get_balance_api()
                
        except Exception as e:
            print(f"❌ Get balance error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _get_balance_selenium(self) -> Dict:
        """Get balance using Selenium"""
        try:
            # Navigate to account page
            self.driver.get(f"{self.base_url}/account")
            time.sleep(2)
            
            # Find balance element
            balance_element = self.driver.find_element(By.CLASS_NAME, "account-balance")
            balance_text = balance_element.text.strip()
            
            # Extract numeric value
            balance = float(balance_text.replace('KSh', '').replace(',', '').strip())
            
            return {'success': True, 'balance': balance, 'currency': 'KSh'}
            
        except Exception as e:
            print(f"❌ Selenium get balance error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _get_balance_api(self) -> Dict:
        """Get balance using API"""
        try:
            self._rate_limit()
            
            response = self.session.get(
                f"{self.api_url}/account/balance",
                headers=self._get_headers()
            )
            
            if response.status_code == 200:
                data = response.json()
                return {
                    'success': True,
                    'balance': data.get('balance', 0),
                    'currency': data.get('currency', 'KSh')
                }
            else:
                return {'success': False, 'message': f'HTTP {response.status_code}'}
                
        except Exception as e:
            print(f"❌ API get balance error: {e}")
            return {'success': False, 'message': str(e)}
    
    def _rate_limit(self):
        """Implement rate limiting"""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        
        min_interval = 60 / self.requests_per_minute
        if time_since_last < min_interval:
            time.sleep(min_interval - time_since_last)
        
        self.last_request_time = time.time()
    
    def _get_headers(self) -> Dict:
        """Get API headers"""
        headers = {
            'Content-Type': 'application/json',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'application/json',
            'X-Device-ID': self._generate_device_id()
        }
        
        if self.auth_token:
            headers['Authorization'] = f'Bearer {self.auth_token}'
        
        return headers
    
    def _generate_device_id(self) -> str:
        """Generate device ID"""
        import uuid
        return str(uuid.uuid4())
    
    def _extract_game_type(self, game_name: str) -> str:
        """Extract game type from name"""
        name_lower = game_name.lower()
        if 'roulette' in name_lower:
            return 'roulette'
        elif 'mega' in name_lower:
            return 'mega_roulette'
        elif 'aviator' in name_lower:
            return 'aviator'
        else:
            return 'other'
    
    def _parse_betting_limits(self, limits_text: str) -> tuple:
        """Parse betting limits from text"""
        try:
            # Extract numbers from text like "Min: 10 KSh, Max: 1000 KSh"
            import re
            numbers = re.findall(r'\d+', limits_text)
            if len(numbers) >= 2:
                return float(numbers[0]), float(numbers[1])
            else:
                return 10.0, 1000.0  # Default limits
        except:
            return 10.0, 1000.0
    
    def _get_recent_results(self, game_element) -> List[int]:
        """Get recent results from game element"""
        try:
            results_element = game_element.find_element(By.CLASS_NAME, "recent-results")
            result_numbers = results_element.find_elements(By.CLASS_NAME, "result-number")
            
            results = []
            for number_element in result_numbers:
                number_text = number_element.text.strip()
                if number_text.isdigit():
                    results.append(int(number_text))
            
            return results
            
        except:
            return []
    
    def logout(self):
        """Logout from Betika"""
        try:
            if self.driver:
                self.driver.quit()
                self.driver = None
            
            self.session.close()
            self.logged_in = False
            self.auth_token = None
            
            print("✅ Logged out from Betika")
            return {'success': True, 'message': 'Logged out successfully'}
            
        except Exception as e:
            print(f"❌ Logout error: {e}")
            return {'success': False, 'message': str(e)}
    
    def get_status(self) -> Dict:
        """Get API status"""
        return {
            'logged_in': self.logged_in,
            'username': self.username,
            'active_games': len(self.active_games),
            'monitoring_active': self.monitoring_active,
            'use_selenium': self.use_selenium,
            'last_request': self.last_request_time
        }
