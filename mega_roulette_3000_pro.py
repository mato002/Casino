#!/usr/bin/env python3
"""
Mega Roulette 3000 Professional Bot
Based on comprehensive game understanding and advanced strategies
"""

import time
import threading
import json
import re
from collections import deque, Counter
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class MegaRoulette3000Pro:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Game Knowledge (Mega Roulette 3000 Specific)
        self.game_knowledge = {
            'provider': 'Pragmatic Play',
            'max_multiplier': 3000,
            'multipliers_per_round': 8,
            'straight_up_payout': 19,  # 19:1 (not 35:1!)
            'rtp_straight_up': 97.50,   # Higher than standard
            'rtp_other_bets': 97.30,
            'multiplier_range': [50, 100, 150, 200, 250, 300, 500, 1000, 2000, 3000],
            'multiplier_tax': 16,       # 35-19=16 units taken off standard payout
            'volatility': 'extreme'
        }
        
        # Wheel Layout (European)
        self.wheel_layout = {
            'voisins_du_zero': [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10],
            'tiers_du_cylindre': [5, 8, 10, 11, 23, 24, 27, 30, 33, 36],
            'orphelins_a': [1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26],
            'orphelins_b': [17, 34, 6],
            'red_numbers': [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36],
            'black_numbers': [2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35],
            'green_number': 0
        }
        
        # Bot Configuration
        self.config = {
            'target_url': "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games",
            'base_stake': 50,
            'max_stake': 500,
            'bankroll': 10000,
            'max_risk_per_spin': 0.02,  # 2% of bankroll max
            'session_target': 500,       # 500 units profit target
            'loss_limit': 0.15,          # 15% bankroll loss limit
            'strategy': 'market_analysis',  # market_analysis, multiplier_hunter, hedging
            'risk_level': 'medium'
        }
        
        # Market Analysis
        self.market_analysis = {
            'provider_state': 'unknown',      # hot, cold, normal
            'table_volume': 0,                # Total stakes per spin
            'multiplier_saturation': 0,        # Average multiplier over 100 spins
            'market_heat': 0,                  # Overall market temperature
            'crowding_analysis': {},          # Where other players are betting
            'entry_conditions': False
        }
        
        # Game State
        self.game_state = {
            'phase': 'initializing',
            'current_multipliers': {},        # Numbers with their multipliers
            'winning_number': None,
            'result_history': deque(maxlen=500),
            'multiplier_history': deque(maxlen=100),
            'sector_tracking': {
                'voisins': 0,
                'tiers': 0,
                'orphelins': 0
            },
            'hot_numbers': Counter(),
            'cold_numbers': Counter(),
            'multiplier_gap': 0               # Spins since last 100x+ multiplier
        }
        
        # Bot Strategy
        self.strategy_state = {
            'target_numbers': [],             # Numbers to bet on
            'bet_allocation': {},              # How much to bet on each number
            'hedge_ratio': 0.7,               # 70% on outside, 30% on straight up
            'coverage_mode': 'focused',       # focused, wide, sniper
            'last_analysis_time': 0
        }
        
        # Statistics
        self.statistics = {
            'total_spins': 0,
            'total_bets': 0,
            'straight_up_bets': 0,
            'outside_bets': 0,
            'multiplier_hits': 0,
            'big_multipliers': Counter(),      # Track 500x+ hits
            'total_profit': 0.0,
            'highest_profit': 0.0,
            'lowest_profit': 0.0,
            'multiplier_roi': 0.0,
            'start_time': None
        }
        
        print("🎰 MEGA ROULETTE 3000 PROFESSIONAL BOT")
        print("🎯 Based on comprehensive game understanding")
        print("📈 Advanced market analysis and strategy")
        print("💰 Optimized for 3000x multiplier hunting")
    
    def setup_chrome(self):
        """Setup Chrome with maximum stealth for Pragmatic Play"""
        try:
            print("🔧 Setting up Chrome for Pragmatic Play...")
            
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-web-security')
            options.add_argument('--allow-running-insecure-content')
            options.add_argument('--disable-plugins-discovery')
            options.add_argument('--disable-extensions')
            options.add_argument('--no-first-run')
            options.add_argument('--disable-default-browser-check')
            
            # Pragmatic Play specific user agent
            options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0.0 Safari/537.36')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Advanced stealth for live casino
            stealth_scripts = [
                "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})",
                "Object.defineProperty(navigator, 'plugins', {get: () => [1,2,3,4,5,6,7,8,9,10]})",
                "Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en', 'en-GB']})",
                "Object.defineProperty(navigator, 'platform', {get: () => 'Win32'})",
                "window.chrome = {runtime: {onConnect: undefined}}",
                "Object.defineProperty(navigator, 'permissions', {get: () => []})",
                "window.navigator.chrome = {runtime: {}}",
                "delete window.cdc_adoQpoasnfa76pfc6AmsjQcW_0",
                "delete window.cdc_adoQpoasnfa76pfc6AmsjQcW_1",
                "delete window.cdc_adoQpoasnfa76pfc6AmsjQcW_2",
                "delete window.cdc_adoQpoasnfa76pfc6AmsjQcW_3"
            ]
            
            for script in stealth_scripts:
                try:
                    self.driver.execute_script(script)
                except:
                    pass
            
            print("✅ Chrome setup complete for Pragmatic Play")
            return True
            
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def comprehensive_login(self):
        """Login with credentials management"""
        try:
            print("🔐 COMPREHENSIVE LOGIN PROCESS")
            
            # Load or get credentials
            credentials = self.load_credentials()
            if not credentials:
                credentials = self.get_manual_credentials()
                self.save_credentials(credentials)
            
            # Navigate to Betika
            print("🌐 Navigating to Betika...")
            self.driver.get("https://www.betika.com")
            time.sleep(5)
            
            # Check login status
            if self.check_login_status():
                print("✅ Already logged in")
                self.logged_in = True
                return True
            
            # Navigate to login page
            print("🔗 Navigating to login page...")
            self.driver.get("https://www.betika.com/en-ke/login")
            time.sleep(3)
            
            # Fill login form
            if self.fill_login_form(credentials['username'], credentials['password']):
                # Wait for login completion
                if self.wait_for_login():
                    print("✅ Login successful")
                    self.logged_in = True
                    return True
            
            print("❌ Login failed")
            return False
            
        except Exception as e:
            print(f"❌ Login error: {e}")
            return False
    
    def load_credentials(self):
        """Load saved credentials"""
        try:
            with open("betika_credentials.json", "r") as f:
                return json.load(f)
        except:
            return None
    
    def save_credentials(self, credentials):
        """Save credentials"""
        try:
            with open("betika_credentials.json", "w") as f:
                json.dump(credentials, f, indent=2)
        except:
            pass
    
    def get_manual_credentials(self):
        """Get manual credentials"""
        print("\n📝 BETIKA CREDENTIALS:")
        username = input("👤 Username: ").strip()
        password = input("🔑 Password: ").strip()
        return {'username': username, 'password': password}
    
    def check_login_status(self):
        """Check if logged in"""
        try:
            login_indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]",
                "//button[contains(text(), 'Logout')]"
            ]
            
            for indicator in login_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            return False
            
        except:
            return False
    
    def fill_login_form(self, username, password):
        """Fill login form"""
        try:
            # Username
            username_selectors = [
                "//input[@name='username']",
                "//input[@name='email']",
                "//input[@type='text']",
                "//input[contains(@placeholder, 'username')]"
            ]
            
            for selector in username_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.clear()
                            element.send_keys(username)
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Password
            password_selectors = [
                "//input[@name='password']",
                "//input[@type='password']",
                "//input[contains(@placeholder, 'password')]"
            ]
            
            for selector in password_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.clear()
                            element.send_keys(password)
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Submit
            submit_selectors = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Login')]",
                "//button[contains(text(), 'Sign In')]"
            ]
            
            for selector in submit_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            element.click()
                            time.sleep(2)
                            return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Form fill error: {e}")
            return False
    
    def wait_for_login(self):
        """Wait for login to complete"""
        try:
            for i in range(15):
                time.sleep(1)
                if self.check_login_status():
                    print(f"✅ Login verified in {i+1} seconds")
                    return True
            return False
        except:
            return False
    
    def navigate_to_mega_roulette_3000(self):
        """Navigate to Mega Roulette 3000"""
        try:
            print("🎯 NAVIGATING TO MEGA ROULETTE 3000")
            
            # Navigate to target URL
            print(f"🌐 Loading: {self.config['target_url']}")
            self.driver.get(self.config['target_url'])
            time.sleep(10)
            
            # Verify game loaded
            if self.verify_mega_roulette_3000():
                print("✅ Mega Roulette 3000 loaded successfully")
                return True
            else:
                print("❌ Mega Roulette 3000 verification failed")
                return False
                
        except Exception as e:
            print(f"❌ Navigation error: {e}")
            return False
    
    def verify_mega_roulette_3000(self):
        """Verify Mega Roulette 3000 is loaded"""
        try:
            page_text = self.driver.page_source.lower()
            
            # Check for Mega Roulette 3000 indicators
            indicators = [
                'mega roulette',
                'roulette3000',
                'pragmatic',
                'multiplier',
                '3000x'
            ]
            
            found_indicators = [ind for ind in indicators if ind in page_text]
            
            if len(found_indicators) >= 3:
                print(f"📊 Game indicators found: {found_indicators}")
                return True
            
            return False
            
        except Exception as e:
            print(f"❌ Verification error: {e}")
            return False
    
    def market_analysis_phase(self):
        """Phase 1: Provider Meta-Analysis"""
        try:
            print("📈 MARKET ANALYSIS PHASE")
            print("🔍 Analyzing Pragmatic Play ecosystem...")
            
            # Check table volume
            self.analyze_table_volume()
            
            # Check multiplier saturation
            self.analyze_multiplier_saturation()
            
            # Check crowding
            self.analyze_crowding()
            
            # Calculate market heat
            self.calculate_market_heat()
            
            # Determine entry conditions
            self.determine_entry_conditions()
            
            print(f"📊 Market Analysis Results:")
            print(f"   Table Volume: {self.market_analysis['table_volume']}")
            print(f"   Multiplier Saturation: {self.market_analysis['multiplier_saturation']:.1f}")
            print(f"   Market Heat: {self.market_analysis['market_heat']:.2f}")
            print(f"   Entry Conditions: {'✅' if self.market_analysis['entry_conditions'] else '❌'}")
            
            return self.market_analysis['entry_conditions']
            
        except Exception as e:
            print(f"❌ Market analysis error: {e}")
            return False
    
    def analyze_table_volume(self):
        """Analyze table volume and liquidity"""
        try:
            # Look for total stakes or win list
            volume_indicators = [
                "//div[contains(@class, 'total-stake')]",
                "//div[contains(@class, 'win-list')]",
                "//div[contains(text(), 'players')]",
                "//div[contains(text(), 'total')]"
            ]
            
            volume_found = False
            for indicator in volume_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            # Extract numbers
                            numbers = re.findall(r'[\d,]+', text)
                            if numbers:
                                volume = int(numbers[0].replace(',', ''))
                                self.market_analysis['table_volume'] = volume
                                volume_found = True
                                print(f"📊 Table volume: {volume}")
                                break
                except:
                    continue
            
            if not volume_found:
                # Default to medium volume
                self.market_analysis['table_volume'] = 5000
                print("📊 Table volume: Default (5000)")
            
        except Exception as e:
            print(f"❌ Volume analysis error: {e}")
    
    def analyze_multiplier_saturation(self):
        """Analyze multiplier saturation"""
        try:
            if len(self.game_state['multiplier_history']) < 10:
                # Not enough data
                self.market_analysis['multiplier_saturation'] = 150
                return
            
            # Calculate average multiplier over last 100 spins
            recent_multipliers = list(self.game_state['multiplier_history'])[-100:]
            
            if recent_multipliers:
                avg_multiplier = sum(recent_multipliers) / len(recent_multipliers)
                self.market_analysis['multiplier_saturation'] = avg_multiplier
                print(f"📊 Average multiplier (last 100): {avg_multiplier:.1f}")
            else:
                self.market_analysis['multiplier_saturation'] = 150
            
        except Exception as e:
            print(f"❌ Saturation analysis error: {e}")
    
    def analyze_crowding(self):
        """Analyze where other players are betting"""
        try:
            # Look for hot numbers or popular bets
            crowding_indicators = [
                "//div[contains(@class, 'hot-numbers')]",
                "//div[contains(@class, 'popular-bets')]",
                "//div[contains(text(), 'hot')]"
            ]
            
            hot_numbers = []
            for indicator in crowding_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            # Extract numbers
                            numbers = re.findall(r'\d+', text)
                            hot_numbers.extend([int(n) for n in numbers if 0 <= int(n) <= 36])
                except:
                    continue
            
            self.market_analysis['crowding_analysis']['hot_numbers'] = hot_numbers
            print(f"📊 Hot numbers (crowded): {hot_numbers}")
            
        except Exception as e:
            print(f"❌ Crowding analysis error: {e}")
    
    def calculate_market_heat(self):
        """Calculate overall market heat"""
        try:
            volume_score = 0
            saturation_score = 0
            
            # Volume score (0-1)
            if self.market_analysis['table_volume'] > 10000:
                volume_score = 1.0
            elif self.market_analysis['table_volume'] > 5000:
                volume_score = 0.7
            elif self.market_analysis['table_volume'] > 2000:
                volume_score = 0.4
            else:
                volume_score = 0.1
            
            # Saturation score (inverted - lower is better for entry)
            saturation = self.market_analysis['multiplier_saturation']
            if saturation < 150:
                saturation_score = 1.0
            elif saturation < 250:
                saturation_score = 0.7
            elif saturation < 400:
                saturation_score = 0.4
            else:
                saturation_score = 0.1
            
            # Overall market heat
            self.market_analysis['market_heat'] = (volume_score + saturation_score) / 2
            
        except Exception as e:
            print(f"❌ Market heat calculation error: {e}")
    
    def determine_entry_conditions(self):
        """Determine if conditions are right for betting"""
        try:
            # Entry conditions:
            # 1. High volume (5000+)
            # 2. Low saturation (<250x average)
            # 3. Market heat > 0.5
            
            volume_ok = self.market_analysis['table_volume'] >= 5000
            saturation_ok = self.market_analysis['multiplier_saturation'] < 250
            heat_ok = self.market_analysis['market_heat'] > 0.5
            
            self.market_analysis['entry_conditions'] = volume_ok and saturation_ok and heat_ok
            
            print(f"📊 Entry Conditions:")
            print(f"   Volume OK: {'✅' if volume_ok else '❌'}")
            print(f"   Saturation OK: {'✅' if saturation_ok else '❌'}")
            print(f"   Heat OK: {'✅' if heat_ok else '❌'}")
            
        except Exception as e:
            print(f"❌ Entry conditions error: {e}")
    
    def sector_tracking_analysis(self):
        """Phase 2: Sector Tracking Analysis"""
        try:
            print("🎯 SECTOR TRACKING ANALYSIS")
            
            if len(self.game_state['result_history']) < 15:
                print("⏳ Insufficient data for sector analysis")
                return
            
            recent_results = list(self.game_state['result_history'])[-15:]
            
            # Reset sector counts
            self.game_state['sector_tracking'] = {'voisins': 0, 'tiers': 0, 'orphelins': 0}
            
            # Count sectors
            for result in recent_results:
                if isinstance(result, int):
                    if result in self.wheel_layout['voisins_du_zero']:
                        self.game_state['sector_tracking']['voisins'] += 1
                    elif result in self.wheel_layout['tiers_du_cylindre']:
                        self.game_state['sector_tracking']['tiers'] += 1
                    elif result in self.wheel_layout['orphelins_a'] or result in self.wheel_layout['orphelins_b']:
                        self.game_state['sector_tracking']['orphelins'] += 1
            
            total = sum(self.game_state['sector_tracking'].values())
            
            print(f"📊 Sector Distribution (Last 15):")
            print(f"   Voisins du Zéro: {self.game_state['sector_tracking']['voisins']} ({self.game_state['sector_tracking']['voisins']/total*100:.1f}%)")
            print(f"   Tiers du Cylindre: {self.game_state['sector_tracking']['tiers']} ({self.game_state['sector_tracking']['tiers']/total*100:.1f}%)")
            print(f"   Orphelins: {self.game_state['sector_tracking']['orphelins']} ({self.game_state['sector_tracking']['orphelins']/total*100:.1f}%)")
            
            # Find hot sector
            max_sector = max(self.game_state['sector_tracking'], key=self.game_state['sector_tracking'].get)
            max_count = self.game_state['sector_tracking'][max_sector]
            
            if max_count > 5:  # More than expected 25% (15/4 = 3.75)
                print(f"🔥 HOT SECTOR DETECTED: {max_sector} ({max_count} hits)")
                return max_sector
            
            return None
            
        except Exception as e:
            print(f"❌ Sector tracking error: {e}")
            return None
    
    def multiplier_gap_analysis(self):
        """Phase 3: Multiplier Gap Analysis"""
        try:
            print("💰 MULTIPLIER GAP ANALYSIS")
            
            # Calculate spins since last 100x+ multiplier
            self.game_state['multiplier_gap'] = 0
            
            # Check recent multiplier history
            for i, multiplier in enumerate(reversed(list(self.game_state['multiplier_history']))):
                if multiplier >= 100:
                    self.game_state['multiplier_gap'] = i
                    break
            
            print(f"📊 Spins since last 100x+ multiplier: {self.game_state['multiplier_gap']}")
            
            # Volatility trigger
            if self.game_state['multiplier_gap'] > 20:
                print("🔥 VOLATILITY TRIGGER: High multiplier gap detected")
                return True
            elif self.game_state['multiplier_gap'] > 10:
                print("⚠️ MODERATE GAP: Consider increasing coverage")
                return False
            else:
                print("❄️ LOW GAP: Multipliers active")
                return False
            
        except Exception as e:
            print(f"❌ Multiplier gap analysis error: {e}")
            return False
    
    def calculate_optimal_strategy(self):
        """Calculate optimal betting strategy"""
        try:
            print("🧠 CALCULATING OPTIMAL STRATEGY")
            
            # Get analysis results
            hot_sector = self.sector_tracking_analysis()
            volatility_trigger = self.multiplier_gap_analysis()
            
            # Strategy selection
            if volatility_trigger and hot_sector:
                # High volatility + hot sector
                self.strategy_state['coverage_mode'] = 'focused'
                self.strategy_state['hedge_ratio'] = 0.3  # 30% hedge, 70% straight up
                
                if hot_sector == 'voisins':
                    self.strategy_state['target_numbers'] = self.wheel_layout['voisins_du_zero']
                elif hot_sector == 'tiers':
                    self.strategy_state['target_numbers'] = self.wheel_layout['tiers_du_cylindre']
                else:
                    self.strategy_state['target_numbers'] = self.wheel_layout['orphelins_a'] + self.wheel_layout['orphelins_b']
                
                print(f"🎯 STRATEGY: FOCUSED SECTOR + AGGRESSIVE")
                print(f"   Target: {hot_sector}")
                print(f"   Numbers: {len(self.strategy_state['target_numbers'])}")
                print(f"   Hedge Ratio: 30%")
                
            elif volatility_trigger:
                # High volatility only
                self.strategy_state['coverage_mode'] = 'wide'
                self.strategy_state['hedge_ratio'] = 0.5  # 50% hedge, 50% straight up
                
                # Spread across all sectors
                self.strategy_state['target_numbers'] = (
                    self.wheel_layout['voisins_du_zero'][:10] + 
                    self.wheel_layout['tiers_du_cylindre'][:5] + 
                    self.wheel_layout['orphelins_a'][:3]
                )
                
                print(f"🎯 STRATEGY: WIDE COVERAGE + MODERATE")
                print(f"   Numbers: {len(self.strategy_state['target_numbers'])}")
                print(f"   Hedge Ratio: 50%")
                
            else:
                # Normal conditions
                self.strategy_state['coverage_mode'] = 'sniper'
                self.strategy_state['hedge_ratio'] = 0.7  # 70% hedge, 30% straight up
                
                # Select 5-8 cold numbers
                cold_numbers = [num for num, count in self.game_state['cold_numbers'].most_common() if num not in self.market_analysis['crowding_analysis'].get('hot_numbers', [])]
                self.strategy_state['target_numbers'] = cold_numbers[:8]
                
                print(f"🎯 STRATEGY: SNIPER + CONSERVATIVE")
                print(f"   Numbers: {len(self.strategy_state['target_numbers'])}")
                print(f"   Hedge Ratio: 70%")
            
            # Calculate bet allocation
            self.calculate_bet_allocation()
            
        except Exception as e:
            print(f"❌ Strategy calculation error: {e}")
    
    def calculate_bet_allocation(self):
        """Calculate how much to bet on each number"""
        try:
            total_stake = min(self.config['base_stake'], self.config['bankroll'] * self.config['max_risk_per_spin'])
            
            # Allocate based on hedge ratio
            hedge_amount = total_stake * self.strategy_state['hedge_ratio']
            straight_up_amount = total_stake * (1 - self.strategy_state['hedge_ratio'])
            
            # Calculate per-number stake
            if self.strategy_state['target_numbers']:
                per_number_stake = straight_up_amount / len(self.strategy_state['target_numbers'])
            else:
                per_number_stake = 0
            
            self.strategy_state['bet_allocation'] = {
                'total_stake': total_stake,
                'hedge_amount': hedge_amount,
                'straight_up_amount': straight_up_amount,
                'per_number_stake': per_number_stake,
                'hedge_color': 'red' if len(self.game_state['result_history']) % 2 == 0 else 'black'
            }
            
            print(f"💰 BET ALLOCATION:")
            print(f"   Total Stake: {total_stake:.0f} KSh")
            print(f"   Hedge (Outside): {hedge_amount:.0f} KSh on {self.strategy_state['bet_allocation']['hedge_color']}")
            print(f"   Straight Up: {straight_up_amount:.0f} KSh total")
            print(f"   Per Number: {per_number_stake:.0f} KSh on {len(self.strategy_state['target_numbers'])} numbers")
            
        except Exception as e:
            print(f"❌ Bet allocation error: {e}")
    
    def detect_game_state(self):
        """Detect current game state and multipliers"""
        try:
            # Look for current multipliers
            multiplier_selectors = [
                "//div[contains(@class, 'multiplier')]",
                "//div[contains(@class, 'mega-number')]",
                "//span[contains(text(), 'x')]"
            ]
            
            current_multipliers = {}
            for selector in multiplier_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            # Extract multiplier info
                            if 'x' in text:
                                parts = text.split('x')
                                if len(parts) == 2:
                                    try:
                                        number = int(parts[0].strip())
                                        multiplier = int(parts[1].strip())
                                        if 0 <= number <= 36 and multiplier >= 50:
                                            current_multipliers[number] = multiplier
                                    except:
                                        continue
                except:
                    continue
            
            self.game_state['current_multipliers'] = current_multipliers
            
            # Look for winning number
            result_selectors = [
                "//div[contains(@class, 'winning-number')]",
                "//div[contains(@class, 'result-number')]",
                "//span[contains(@class, 'result')]"
            ]
            
            for selector in result_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            numbers = re.findall(r'\d+', text)
                            if numbers:
                                result = int(numbers[0])
                                if 0 <= result <= 36:
                                    self.game_state['winning_number'] = result
                                    
                                    # Add to history
                                    self.game_state['result_history'].append(result)
                                    
                                    # Update statistics
                                    self.game_state['hot_numbers'][result] += 1
                                    
                                    # Check for multiplier hit
                                    if result in current_multipliers:
                                        multiplier = current_multipliers[result]
                                        self.game_state['multiplier_history'].append(multiplier)
                                        self.statistics['multiplier_hits'] += 1
                                        
                                        if multiplier >= 500:
                                            self.statistics['big_multipliers'][multiplier] += 1
                                        
                                        print(f"🎯 MULTIPLIER HIT: {result} with {multiplier}x!")
                                    else:
                                        self.game_state['multiplier_history'].append(0)
                                    
                                    break
                except:
                    continue
            
        except Exception as e:
            print(f"❌ Game state detection error: {e}")
    
    def place_strategic_bets(self):
        """Place bets based on optimal strategy"""
        try:
            if not self.strategy_state['target_numbers']:
                print("❌ No target numbers available")
                return False
            
            allocation = self.strategy_state['bet_allocation']
            
            print(f"💰 PLACING STRATEGIC BETS")
            print(f"   Mode: {self.strategy_state['coverage_mode']}")
            print(f"   Total: {allocation['total_stake']:.0f} KSh")
            
            # Step 1: Place hedge bet (outside)
            if allocation['hedge_amount'] > 0:
                hedge_success = self.place_outside_bet(allocation['hedge_color'], allocation['hedge_amount'])
                if hedge_success:
                    self.statistics['outside_bets'] += 1
                    print(f"✅ Hedge bet: {allocation['hedge_amount']:.0f} KSh on {allocation['hedge_color']}")
                else:
                    print(f"❌ Hedge bet failed")
            
            # Step 2: Place straight up bets
            straight_up_success = 0
            for number in self.strategy_state['target_numbers']:
                success = self.place_straight_up_bet(number, allocation['per_number_stake'])
                if success:
                    straight_up_success += 1
                    self.statistics['straight_up_bets'] += 1
            
            print(f"✅ Straight up bets: {straight_up_success}/{len(self.strategy_state['target_numbers'])} successful")
            
            # Update total bets
            self.statistics['total_bets'] += 1
            
            return straight_up_success > 0
            
        except Exception as e:
            print(f"❌ Strategic betting error: {e}")
            return False
    
    def place_outside_bet(self, color, stake):
        """Place outside bet (Red/Black)"""
        try:
            # Red/Black button selectors
            if color.lower() == 'red':
                button_selectors = [
                    "//button[contains(text(), 'RED')]",
                    "//button[contains(text(), 'Red')]",
                    "//button[contains(@class, 'red')]"
                ]
            else:
                button_selectors = [
                    "//button[contains(text(), 'BLACK')]",
                    "//button[contains(text(), 'Black')]",
                    "//button[contains(@class, 'black')]"
                ]
            
            # Click button
            for selector in button_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            time.sleep(1)
                            
                            # Set stake
                            stake_success = self.set_stake_amount(stake)
                            if stake_success:
                                return True
                            break
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Outside bet error: {e}")
            return False
    
    def place_straight_up_bet(self, number, stake):
        """Place straight up bet on specific number"""
        try:
            # Number button selectors
            number_selectors = [
                f"//button[contains(text(), '{number}')]",
                f"//button[contains(@class, 'number-{number}')]",
                f"//div[contains(@class, 'number-{number}')]//button"
            ]
            
            for selector in number_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            time.sleep(1)
                            
                            # Set stake
                            stake_success = self.set_stake_amount(stake)
                            if stake_success:
                                return True
                            break
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Straight up bet error for {number}: {e}")
            return False
    
    def set_stake_amount(self, stake):
        """Set stake amount"""
        try:
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[contains(@placeholder, 'stake')]"
            ]
            
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(str(int(stake)))
                            time.sleep(1)
                            return True
                except:
                    continue
            
            return False
            
        except Exception as e:
            print(f"❌ Stake setting error: {e}")
            return False
    
    def confirm_bets(self):
        """Confirm all placed bets"""
        try:
            confirm_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]"
            ]
            
            for selector in confirm_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            time.sleep(2)
                            print("✅ Bets confirmed")
                            return True
                except:
                    continue
            
            print("❌ Could not confirm bets")
            return False
            
        except Exception as e:
            print(f"❌ Bet confirmation error: {e}")
            return False
    
    def professional_betting_loop(self):
        """Main professional betting loop"""
        try:
            print("🎰 STARTING PROFESSIONAL BETTING LOOP")
            self.game_state['phase'] = 'betting'
            
            spin_count = 0
            
            while self.running and spin_count < 20:  # Test 20 spins
                try:
                    print(f"\n🎯 SPIN #{spin_count + 1}")
                    print("=" * 50)
                    
                    # Phase 1: Market Analysis
                    if not self.market_analysis_phase():
                        print("⏳ Market conditions not favorable - waiting...")
                        time.sleep(30)
                        continue
                    
                    # Phase 2: Game State Detection
                    self.detect_game_state()
                    
                    # Phase 3: Strategy Calculation
                    self.calculate_optimal_strategy()
                    
                    # Phase 4: Place Strategic Bets
                    if self.place_strategic_bets():
                        # Phase 5: Confirm Bets
                        self.confirm_bets()
                        
                        print(f"✅ Strategic bets placed for spin #{spin_count + 1}")
                        spin_count += 1
                    else:
                        print(f"❌ Failed to place bets for spin #{spin_count + 1}")
                    
                    # Wait for next round
                    print("⏳ Waiting for next round...")
                    time.sleep(25)  # Wait for spin completion
                    
                except Exception as e:
                    print(f"❌ Betting loop error: {e}")
                    time.sleep(10)
            
            print(f"🎰 PROFESSIONAL BETTING COMPLETE: {spin_count} spins")
            
        except Exception as e:
            print(f"❌ Professional betting loop error: {e}")
    
    def print_comprehensive_status(self):
        """Print comprehensive status"""
        print("\n🎰 MEGA ROULETTE 3000 PRO STATUS")
        print("=" * 60)
        
        # Basic status
        print(f"🤖 Running: {'Yes' if self.running else 'No'}")
        print(f"🔐 Logged In: {'Yes' if self.logged_in else 'No'}")
        print(f"📍 Phase: {self.game_state['phase']}")
        
        # Market analysis
        print(f"\n📈 MARKET ANALYSIS:")
        print(f"   Provider State: {self.market_analysis['provider_state']}")
        print(f"   Table Volume: {self.market_analysis['table_volume']}")
        print(f"   Multiplier Saturation: {self.market_analysis['multiplier_saturation']:.1f}")
        print(f"   Market Heat: {self.market_analysis['market_heat']:.2f}")
        print(f"   Entry Conditions: {'✅' if self.market_analysis['entry_conditions'] else '❌'}")
        
        # Game state
        print(f"\n🎯 GAME STATE:")
        print(f"   Total Spins: {len(self.game_state['result_history'])}")
        print(f"   Multiplier Hits: {self.statistics['multiplier_hits']}")
        print(f"   Multiplier Gap: {self.game_state['multiplier_gap']}")
        print(f"   Current Multipliers: {self.game_state['current_multipliers']}")
        
        # Sector tracking
        print(f"\n🎯 SECTOR TRACKING:")
        for sector, count in self.game_state['sector_tracking'].items():
            print(f"   {sector}: {count}")
        
        # Strategy
        print(f"\n🧠 STRATEGY:")
        print(f"   Coverage Mode: {self.strategy_state['coverage_mode']}")
        print(f"   Hedge Ratio: {self.strategy_state['hedge_ratio']:.1%}")
        print(f"   Target Numbers: {len(self.strategy_state['target_numbers'])}")
        
        allocation = self.strategy_state['bet_allocation']
        if allocation:
            print(f"   Total Stake: {allocation.get('total_stake', 0):.0f} KSh")
            print(f"   Hedge Amount: {allocation.get('hedge_amount', 0):.0f} KSh")
            print(f"   Straight Up: {allocation.get('straight_up_amount', 0):.0f} KSh")
        
        # Statistics
        print(f"\n📊 STATISTICS:")
        print(f"   Total Bets: {self.statistics['total_bets']}")
        print(f"   Straight Up Bets: {self.statistics['straight_up_bets']}")
        print(f"   Outside Bets: {self.statistics['outside_bets']}")
        print(f"   Multiplier Hits: {self.statistics['multiplier_hits']}")
        print(f"   Big Multipliers: {dict(self.statistics['big_multipliers'])}")
        
        if self.statistics['total_bets'] > 0:
            roi = (self.statistics['multiplier_roi'] / self.statistics['total_bets']) * 100 if self.statistics['total_bets'] > 0 else 0
            print(f"   Multiplier ROI: {roi:.1f}%")
        
        # Recent results
        if self.game_state['result_history']:
            recent = list(self.game_state['result_history'])[-10:]
            print(f"\n🎯 Recent Results: {recent}")
        
        print("=" * 60)
    
    def command_interface(self):
        """Professional command interface"""
        while self.running:
            try:
                command = input("🎮 Command (status, analyze, bet, strategy [focused/wide/sniper], risk [low/medium/high], stop): ").strip().lower()
                
                if command == 'status':
                    self.print_comprehensive_status()
                
                elif command == 'analyze':
                    self.market_analysis_phase()
                    self.sector_tracking_analysis()
                    self.multiplier_gap_analysis()
                
                elif command == 'bet':
                    self.calculate_optimal_strategy()
                    self.place_strategic_bets()
                    self.confirm_bets()
                
                elif command.startswith('strategy '):
                    strategy = command.split()[1]
                    if strategy in ['focused', 'wide', 'sniper']:
                        self.strategy_state['coverage_mode'] = strategy
                        print(f"🧠 Strategy updated: {strategy}")
                    else:
                        print("❌ Use: strategy focused/wide/sniper")
                
                elif command.startswith('risk '):
                    risk = command.split()[1]
                    if risk in ['low', 'medium', 'high']:
                        self.config['risk_level'] = risk
                        print(f"⚠️ Risk level updated: {risk}")
                    else:
                        print("❌ Use: risk low/medium/high")
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: status, analyze, bet, strategy [focused/wide/sniper], risk [low/medium/high], stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def start_professional_bot(self):
        """Start the professional Mega Roulette 3000 bot"""
        try:
            print("🚀 STARTING MEGA ROULETTE 3000 PROFESSIONAL BOT")
            print("=" * 60)
            
            # Setup Chrome
            if not self.setup_chrome():
                return False
            
            # Login
            if not self.comprehensive_login():
                return False
            
            # Navigate to game
            if not self.navigate_to_mega_roulette_3000():
                return False
            
            self.running = True
            self.statistics['start_time'] = time.time()
            
            # Initial analysis
            print("\n🔍 PERFORMING INITIAL ANALYSIS...")
            time.sleep(10)  # Wait for game to fully load
            
            # Start professional betting
            self.professional_betting_loop()
            
            # Command interface
            self.command_interface()
            
        except Exception as e:
            print(f"❌ Professional bot start error: {e}")
        finally:
            self.stop()
    
    def stop(self):
        """Stop the professional bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            runtime = time.time() - self.statistics['start_time'] if self.statistics['start_time'] else 0
            
            print("\n🏹️ MEGA ROULETTE 3000 PROFESSIONAL BOT STOPPED")
            print("=" * 60)
            print(f"⏱️ Total Runtime: {int(runtime/60)}m {int(runtime%60)}s")
            
            # Final statistics
            print(f"📊 FINAL STATISTICS:")
            print(f"   Total Spins: {len(self.game_state['result_history'])}")
            print(f"   Total Bets: {self.statistics['total_bets']}")
            print(f"   Straight Up Bets: {self.statistics['straight_up_bets']}")
            print(f"   Outside Bets: {self.statistics['outside_bets']}")
            print(f"   Multiplier Hits: {self.statistics['multiplier_hits']}")
            
            if self.statistics['big_multipliers']:
                print(f"   Big Multipliers (500x+): {dict(self.statistics['big_multipliers'])}")
            
            # Performance
            if self.statistics['total_bets'] > 0:
                roi = (self.statistics['multiplier_roi'] / self.statistics['total_bets']) * 100
                print(f"   Multiplier ROI: {roi:.1f}%")
            
            # Game insights
            print(f"\n🎯 GAME INSIGHTS:")
            print(f"   Hot Numbers: {self.game_state['hot_numbers'].most_common(5)}")
            print(f"   Final Multiplier Gap: {self.game_state['multiplier_gap']}")
            
            # Market summary
            print(f"\n📈 MARKET SUMMARY:")
            print(f"   Final Market Heat: {self.market_analysis['market_heat']:.2f}")
            print(f"   Final Entry Conditions: {'✅' if self.market_analysis['entry_conditions'] else '❌'}")
            
            print("=" * 60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🎰 MEGA ROULETTE 3000 PROFESSIONAL BOT")
    print("🎯 Based on comprehensive game understanding")
    print("📈 Advanced market analysis and strategy")
    print("💰 Optimized for 3000x multiplier hunting")
    print("🧠 Professional betting logic")
    print("📊 Comprehensive status reporting")
    print("=" * 60)
    
    bot = MegaRoulette3000Pro()
    bot.start_professional_bot()

if __name__ == "__main__":
    main()
