#!/usr/bin/env python3
"""
Intelligent Roulette Bot - Deep game understanding and adaptation
"""

import time
import threading
import re
from collections import deque, Counter
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

class IntelligentRouletteBot:
    def __init__(self):
        self.driver = None
        self.running = False
        self.logged_in = False
        
        # Game understanding
        self.game_type = None  # European, American, French, etc.
        self.table_limits = {}
        self.current_bets = []
        self.game_state = {
            'phase': 'waiting',  # waiting, betting, result, processing
            'time_remaining': 0,
            'last_number': None,
            'history': deque(maxlen=100),
            'table_info': {}
        }
        
        # Strategy
        self.strategy = {
            'type': 'conservative',  # conservative, moderate, aggressive, adaptive
            'base_unit': 10,
            'max_progression': 4,
            'win_target': 0.48,  # 48% win rate target
            'loss_limit': 3,
            'session_target': 50,  # 50 units profit target
            'confidence_threshold': 0.6
        }
        
        # Statistics
        self.stats = {
            'total_bets': 0,
            'wins': 0,
            'losses': 0,
            'total_profit': 0.0,
            'biggest_win': 0.0,
            'biggest_loss': 0.0,
            'current_streak': 0,
            'win_rate': 0.0,
            'numbers_seen': Counter(),
            'colors_seen': Counter(),
            'patterns': {},
            'start_time': None
        }
        
        # Analysis
        self.analysis = {
            'hot_numbers': [],
            'cold_numbers': [],
            'dominant_color': None,
            'color_trend': [],
            'frequency_analysis': {},
            'pattern_strength': 0.0
        }
        
        print("🧠 INTELLIGENT ROULETTE BOT")
        print("🎯 Deep game understanding & adaptive strategies")
    
    def setup_chrome(self):
        """Setup Chrome with advanced anti-detection"""
        try:
            options = Options()
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--window-size=1920,1080')
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--disable-web-security')
            options.add_argument('--allow-running-insecure-content')
            options.add_argument('--disable-features=VizDisplayCompositor')
            options.add_argument('--disable-plugins-discovery')
            options.add_argument('--disable-extensions')
            
            self.driver = webdriver.Chrome(options=options)
            
            # Advanced anti-detection
            stealth_js = """
            Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
            Object.defineProperty(navigator, 'plugins', {get: () => []});
            Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en']});
            window.navigator.chrome = {
                runtime: {}
            };
            """
            self.driver.execute_script(stealth_js)
            
            print("✅ Chrome setup with advanced anti-detection")
            return True
        except Exception as e:
            print(f"❌ Chrome setup error: {e}")
            return False
    
    def analyze_game_structure(self):
        """Analyze the current roulette game"""
        try:
            print("🔍 Analyzing game structure...")
            
            # Check URL and title for game type
            current_url = self.driver.current_url.lower()
            page_title = self.driver.title.lower()
            
            # Determine game type
            if 'american' in current_url or 'american' in page_title:
                self.game_type = 'american'
                print("🎯 American Roulette detected (0, 00)")
            elif 'french' in current_url or 'french' in page_title:
                self.game_type = 'french'
                print("🎯 French Roulette detected")
            else:
                self.game_type = 'european'
                print("🎯 European Roulette detected (single 0)")
            
            # Find table limits
            self.find_table_limits()
            
            # Find betting interface
            self.analyze_betting_interface()
            
            # Check for live dealer
            self.check_live_dealer()
            
            print(f"📊 Game Analysis Complete:")
            print(f"   Type: {self.game_type}")
            print(f"   Table Limits: {self.table_limits}")
            print(f"   Live Dealer: {self.game_state['table_info'].get('live_dealer', False)}")
            
            return True
            
        except Exception as e:
            print(f"❌ Game analysis error: {e}")
            return False
    
    def find_table_limits(self):
        """Find table betting limits"""
        try:
            print("🔍 Finding table limits...")
            
            # Look for limit information
            limit_selectors = [
                "//div[contains(@class, 'table-limits')]",
                "//div[contains(@class, 'betting-limits')]",
                "//span[contains(text(), 'Min')]",
                "//span[contains(text(), 'Max')]",
                "//div[contains(text(), 'Minimum bet')]",
                "//div[contains(text(), 'Maximum bet')]"
            ]
            
            for selector in limit_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            if 'min' in text.lower() or 'minimum' in text.lower():
                                # Extract minimum bet
                                numbers = re.findall(r'[\d,]+', text)
                                if numbers:
                                    self.table_limits['min_bet'] = int(numbers[0].replace(',', ''))
                            elif 'max' in text.lower() or 'maximum' in text.lower():
                                # Extract maximum bet
                                numbers = re.findall(r'[\d,]+', text)
                                if numbers:
                                    self.table_limits['max_bet'] = int(numbers[0].replace(',', ''))
                except:
                    continue
            
            # Default limits if not found
            if 'min_bet' not in self.table_limits:
                self.table_limits['min_bet'] = 10
            if 'max_bet' not in self.table_limits:
                self.table_limits['max_bet'] = 1000
            
            print(f"📊 Table Limits: Min={self.table_limits.get('min_bet', 'N/A')}, Max={self.table_limits.get('max_bet', 'N/A')}")
            
        except Exception as e:
            print(f"❌ Limit detection error: {e}")
    
    def analyze_betting_interface(self):
        """Analyze the betting interface"""
        try:
            print("🔍 Analyzing betting interface...")
            
            # Look for all bet types
            bet_types = {
                'straight': [],
                'split': [],
                'street': [],
                'corner': [],
                'red_black': [],
                'odd_even': [],
                'dozen': [],
                'column': []
            }
            
            # Check for red/black buttons
            red_selectors = [
                "//button[contains(text(), 'RED')]",
                "//button[contains(text(), 'Red')]",
                "//div[contains(@class, 'red')]//button",
                "//span[contains(text(), 'RED')]/parent::button"
            ]
            
            black_selectors = [
                "//button[contains(text(), 'BLACK')]",
                "//button[contains(text(), 'Black')]",
                "//div[contains(@class, 'black')]//button",
                "//span[contains(text(), 'BLACK')]/parent::button"
            ]
            
            for selector in red_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements:
                        bet_types['red_black'].extend(elements)
                except:
                    continue
            
            for selector in black_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements:
                        bet_types['red_black'].extend(elements)
                except:
                    continue
            
            # Check for odd/even
            odd_selectors = [
                "//button[contains(text(), 'ODD')]",
                "//button[contains(text(), 'Odd')]",
                "//div[contains(@class, 'odd')]//button"
            ]
            
            even_selectors = [
                "//button[contains(text(), 'EVEN')]",
                "//button[contains(text(), 'Even')]",
                "//div[contains(@class, 'even')]//button"
            ]
            
            for selector in odd_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements:
                        bet_types['odd_even'].extend(elements)
                except:
                    continue
            
            for selector in even_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements:
                        bet_types['odd_even'].extend(elements)
                except:
                    continue
            
            # Check for number bets
            number_selectors = [
                "//button[contains(text(), '1')]",
                "//button[contains(text(), '2')]",
                "//button[contains(text(), '3')]",
                "//button[contains(text(), '4')]",
                "//button[contains(text(), '5')]",
                "//button[contains(text(), '6')]"
            ]
            
            for i, selector in enumerate(number_selectors):
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements:
                        bet_types['straight'].extend(elements)
                except:
                    continue
            
            # Store available bet types
            self.game_state['table_info']['available_bets'] = bet_types
            
            print(f"📊 Available Bets:")
            for bet_type, elements in bet_types.items():
                if elements:
                    print(f"   {bet_type}: {len(elements)} buttons")
            
        except Exception as e:
            print(f"❌ Betting interface error: {e}")
    
    def check_live_dealer(self):
        """Check if live dealer is present"""
        try:
            print("🔍 Checking for live dealer...")
            
            live_indicators = [
                "//div[contains(@class, 'live-dealer')]",
                "//div[contains(@class, 'dealer')]",
                "//span[contains(text(), 'Dealer')]",
                "//video[contains(@class, 'dealer-video')]"
            ]
            
            live_found = False
            for selector in live_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements and any(elem.is_displayed() for elem in elements):
                        live_found = True
                        break
                except:
                    continue
            
            self.game_state['table_info']['live_dealer'] = live_found
            print(f"📊 Live Dealer: {'Yes' if live_found else 'No'}")
            
        except Exception as e:
            print(f"❌ Live dealer check error: {e}")
    
    def detect_game_phase(self):
        """Detect current phase of the game"""
        try:
            # Look for timer/countdown
            timer_selectors = [
                "//div[contains(@class, 'timer')]",
                "//div[contains(@class, 'countdown')]",
                "//span[contains(text(), 'seconds')]",
                "//div[contains(@class, 'time-remaining')]"
            ]
            
            for selector in timer_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            
                            # Extract time
                            numbers = re.findall(r'\d+', text)
                            if numbers:
                                self.game_state['time_remaining'] = int(numbers[0])
                                self.game_state['phase'] = 'betting'
                                print(f"⏰ Timer: {self.game_state['time_remaining']}s - BETTING PHASE")
                                return
                except:
                    continue
            
            # Look for result display
            result_selectors = [
                "//div[contains(@class, 'result')]",
                "//div[contains(@class, 'winning-number')]",
                "//span[contains(@class, 'result-number')]"
            ]
            
            for selector in result_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            
                            # Extract number
                            numbers = re.findall(r'\d+', text)
                            if numbers:
                                result = int(numbers[0])
                                if 0 <= result <= 36:
                                    self.game_state['last_number'] = result
                                    self.game_state['phase'] = 'result'
                                    print(f"🎯 RESULT: {result} - RESULT PHASE")
                                    return
                except:
                    continue
            
            # Default to waiting
            self.game_state['phase'] = 'waiting'
            print(f"⏳ WAITING PHASE - Timer: {self.game_state['time_remaining']}s")
            
        except Exception as e:
            print(f"❌ Phase detection error: {e}")
    
    def analyze_patterns(self):
        """Analyze patterns from game history"""
        try:
            if len(self.game_state['history']) < 5:
                return
            
            print("🧠 Analyzing patterns...")
            
            # Color frequency analysis
            recent_colors = list(self.game_state['history'])[-20:]
            color_count = Counter(recent_colors)
            
            self.analysis['dominant_color'] = color_count.most_common(1)[0]
            self.analysis['colors_seen'] = color_count
            
            # Red/Black ratio
            red_count = color_count['red']
            black_count = color_count['black']
            total = red_count + black_count
            
            if total > 0:
                red_ratio = red_count / total
                black_ratio = black_count / total
                
                if abs(red_ratio - 0.5) < 0.1:
                    self.analysis['color_trend'] = 'red_dominant'
                elif abs(black_ratio - 0.5) < 0.1:
                    self.analysis['color_trend'] = 'black_dominant'
                else:
                    self.analysis['color_trend'] = 'balanced'
            
            # Number frequency
            recent_numbers = [n for n in self.game_state['history'][-20:] if isinstance(n, int)]
            if recent_numbers:
                number_count = Counter(recent_numbers)
                self.analysis['hot_numbers'] = number_count.most_common(5)
                self.analysis['cold_numbers'] = number_count.most_common()[-5:]
                self.analysis['frequency_analysis'] = dict(number_count)
            
            # Pattern strength
            streaks = self.find_streaks(recent_colors)
            self.analysis['pattern_strength'] = len(streaks) / 10  # Normalize to 0-1 scale
            
            print(f"📊 Pattern Analysis:")
            print(f"   Dominant Color: {self.analysis['dominant_color']}")
            print(f"   Color Trend: {self.analysis['color_trend']}")
            print(f"   Pattern Strength: {self.analysis['pattern_strength']:.2f}")
            print(f"   Hot Numbers: {self.analysis['hot_numbers']}")
            print(f"   Color Ratio: R:{red_ratio:.2f} B:{black_ratio:.2f}")
            
        except Exception as e:
            print(f"❌ Pattern analysis error: {e}")
    
    def find_streaks(self, sequence):
        """Find streaks in a sequence"""
        streaks = []
        current_streak = 1
        current_color = sequence[0] if sequence else None
        
        for i in range(1, len(sequence)):
            if sequence[i] == current_color:
                current_streak += 1
            else:
                if current_streak > 1:
                    streaks.append(current_streak)
                current_streak = 1
        
        return streaks
    
    def calculate_optimal_bet(self):
        """Calculate optimal bet based on analysis"""
        if len(self.game_state['history']) < 3:
            return 'red', self.strategy['base_unit']
        
        self.analyze_patterns()
        
        # Strategy selection based on confidence
        if self.analysis['pattern_strength'] > 0.7:
            # Strong pattern detected
            if self.analysis['color_trend'] == 'red_dominant':
                return 'black', min(self.strategy['base_unit'] * 2, self.strategy['max_progression'])
            elif self.analysis['color_trend'] == 'black_dominant':
                return 'red', min(self.strategy['base_unit'] * 2, self.strategy['max_progression'])
        
        # Moderate strength
        elif self.analysis['pattern_strength'] > 0.4:
            # Bet against dominant color
            if self.analysis['dominant_color'] == 'red':
                return 'black', self.strategy['base_unit'] * 1.5
            elif self.analysis['dominant_color'] == 'black':
                return 'red', self.strategy['base_unit'] * 1.5
        
        # Conservative default
        else:
            # Simple red/black alternation
            last_color = self.game_state['history'][-1] if self.game_state['history'] else 'red'
            if last_color == 'red':
                return 'black', self.strategy['base_unit']
            else:
                return 'red', self.strategy['base_unit']
    
    def place_intelligent_bet(self):
        """Place an intelligent bet"""
        try:
            if self.game_state['phase'] != 'betting':
                print("⏳ Not in betting phase")
                return False
            
            target, stake = self.calculate_optimal_bet()
            
            print(f"🧠 INTELLIGENT BET: {target} | Stake: {stake} KSh")
            print(f"📊 Confidence: {self.analysis['pattern_strength']:.2f}")
            print(f"📈 Pattern: {self.analysis['color_trend']}")
            
            # Place the bet
            success = self.place_bet(target, stake)
            
            if success:
                self.current_bets.append({
                    'target': target,
                    'stake': stake,
                    'time': time.time(),
                    'confidence': self.analysis['pattern_strength']
                })
                self.stats['total_bets'] += 1
                print(f"✅ INTELLIGENT BET PLACED")
            else:
                print(f"❌ INTELLIGENT BET FAILED")
            
            return success
            
        except Exception as e:
            print(f"❌ Intelligent bet error: {e}")
            return False
    
    def place_bet(self, target, stake):
        """Place a bet with comprehensive selectors"""
        try:
            print(f"💰 Placing {stake} KSh on {target}")
            
            # Target button selectors
            if target.lower() == 'red':
                button_selectors = [
                    "//button[contains(text(), 'RED')]",
                    "//button[contains(text(), 'Red')]",
                    "//div[contains(@class, 'red')]//button",
                    "//span[contains(text(), 'RED')]/parent::button",
                    "//div[contains(@class, 'bet-red')]//button"
                ]
            elif target.lower() == 'black':
                button_selectors = [
                    "//button[contains(text(), 'BLACK')]",
                    "//button[contains(text(), 'Black')]",
                    "//div[contains(@class, 'black')]//button",
                    "//span[contains(text(), 'BLACK')]/parent::button",
                    "//div[contains(@class, 'bet-black')]//button"
                ]
            else:
                return False
            
            # Click target button
            button_clicked = False
            for selector in button_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"   ✅ Found {target} button: {selector}")
                            element.click()
                            button_clicked = True
                            time.sleep(1)
                            break
                except:
                    continue
            
            if not button_clicked:
                print(f"   ❌ Could not find {target} button")
                return False
            
            # Set stake
            stake_selectors = [
                "//input[contains(@class, 'stake')]",
                "//input[@name='stake']",
                "//input[@id='stake']",
                "//input[contains(@placeholder, 'stake')]",
                "//input[contains(@class, 'amount')]",
                "//input[@name='amount']"
            ]
            
            stake_set = False
            for selector in stake_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.clear()
                            element.send_keys(str(stake))
                            print(f"   ✅ Stake set to {stake}")
                            stake_set = True
                            time.sleep(1)
                            break
                except:
                    continue
            
            # Place bet button
            place_selectors = [
                "//button[contains(text(), 'Place Bet')]",
                "//button[contains(text(), 'Bet')]",
                "//button[contains(text(), 'Confirm')]",
                "//button[contains(@class, 'place')]",
                "//button[contains(@class, 'confirm')]",
                "//button[contains(@class, 'bet')]",
                "//button[contains(@class, 'submit')]"
            ]
            
            bet_placed = False
            for selector in place_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"   ✅ Place bet button: {selector}")
                            element.click()
                            bet_placed = True
                            time.sleep(2)
                            break
                except:
                    continue
            
            if not bet_placed:
                print(f"   ❌ Could not place bet")
                return False
            
            print(f"✅ Bet placed successfully: {stake} KSh on {target}")
            return True
            
        except Exception as e:
            print(f"❌ Bet placement error: {e}")
            return False
    
    def monitor_game(self):
        """Monitor the game and make intelligent decisions"""
        print("📡 INTELLIGENT GAME MONITORING")
        
        while self.running:
            try:
                # Detect game phase
                self.detect_game_phase()
                
                # If in betting phase, place bet
                if self.game_state['phase'] == 'betting':
                    time.sleep(2)  # Quick decision
                    self.place_intelligent_bet()
                    time.sleep(3)  # Wait for next phase
                
                # If in result phase, analyze
                elif self.game_state['phase'] == 'result':
                    if self.game_state['last_number'] is not None:
                        # Add to history
                        color = self.get_color(self.game_state['last_number'])
                        self.game_state['history'].append(color)
                        
                        # Update statistics
                        self.update_statistics()
                        
                        # Analyze patterns
                        self.analyze_patterns()
                        
                        print(f"🎯 RESULT PROCESSED: {self.game_state['last_number']} ({color})")
                    
                    time.sleep(5)  # Short wait before next cycle
                
                # Waiting phase
                else:
                    time.sleep(1)  # Quick check
                
            except Exception as e:
                print(f"❌ Monitor error: {e}")
                time.sleep(5)
    
    def get_color(self, number):
        """Get color for roulette number"""
        if number == 0:
            return 'green'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def update_statistics(self):
        """Update betting statistics"""
        try:
            # Calculate win rate
            if self.stats['total_bets'] > 0:
                self.stats['win_rate'] = (self.stats['wins'] / self.stats['total_bets']) * 100
            
            # Calculate streak
            if self.game_state['history']:
                last_color = self.game_state['history'][-1]
                prev_colors = list(self.game_state['history'])[-2:]
                
                current_streak = 1
                for color in reversed(prev_colors):
                    if color == last_color:
                        current_streak += 1
                    else:
                        break
                
                self.stats['current_streak'] = current_streak
            else:
                self.stats['current_streak'] = 0
            
        except Exception as e:
            print(f"❌ Statistics update error: {e}")
    
    def start_intelligent_bot(self):
        """Start the intelligent roulette bot"""
        try:
            print("🚀 Starting Intelligent Roulette Bot...")
            
            if not self.setup_chrome():
                return False
            
            # Navigate to Betika
            print("🌐 Navigating to Betika...")
            self.driver.get("https://www.betika.com")
            time.sleep(5)
            
            # Check login
            if not self.check_login_status():
                print("🔐 Login required")
                print("💡 Please login manually...")
                input("🔑 Press Enter after login: ")
                time.sleep(3)
            
            # Navigate to casino
            print("🎰 Navigating to Casino...")
            casino_selectors = [
                "//a[contains(text(), 'Casino')]",
                "//a[contains(@href, 'casino')]"
            ]
            
            for selector in casino_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            time.sleep(3)
                            break
                except:
                    continue
            
            # Find roulette game
            print("🎯 Looking for Roulette games...")
            roulette_selectors = [
                "//a[contains(text(), 'Roulette')]",
                "//a[contains(text(), 'Mega')]",
                "//div[contains(text(), 'Roulette')]"
            ]
            
            for selector in roulette_selectors:
                try:
                    elements = self.driver.find_elements(By.XPATH, selector)
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            print(f"✅ Found Roulette: {selector}")
                            element.click()
                            time.sleep(5)
                            break
                except:
                    continue
            
            # Analyze game structure
            time.sleep(10)
            if not self.analyze_game_structure():
                print("❌ Could not analyze game structure")
                return False
            
            self.running = True
            self.stats['start_time'] = time.time()
            
            # Start monitoring
            monitor_thread = threading.Thread(target=self.monitor_game, daemon=True)
            monitor_thread.start()
            
            # Command interface
            self.command_interface()
            
        except Exception as e:
            print(f"❌ Start error: {e}")
        finally:
            self.stop()
    
    def check_login_status(self):
        """Check if logged in"""
        try:
            # Check for login indicators
            login_indicators = [
                "//span[contains(text(), 'KSh')]",
                "//div[contains(@class, 'balance')]",
                "//a[contains(@class, 'user-menu')]"
            ]
            
            for indicator in login_indicators:
                try:
                    elements = self.driver.find_elements(By.XPATH, indicator)
                    if elements and any(elem.is_displayed() for elem in elements):
                        return True
                except:
                    continue
            
            # Check URL
            current_url = self.driver.current_url.lower()
            if 'login' not in current_url:
                return True
            
            return False
            
        except Exception as e:
            return False
    
    def command_interface(self):
        """Command interface for the intelligent bot"""
        while self.running:
            try:
                command = input("🧠 Command (status, analyze, bet red/black, stake [amount], strategy [type], stop): ").strip().lower()
                
                if command == 'status':
                    self.print_status()
                
                elif command == 'analyze':
                    self.analyze_patterns()
                    self.print_analysis()
                
                elif command.startswith('bet '):
                    parts = command.split()
                    target = parts[1] if len(parts) > 1 else 'red'
                    stake = int(parts[2]) if len(parts) > 2 else self.strategy['base_unit']
                    
                    success = self.place_bet(target, stake)
                    if success:
                        print(f"✅ MANUAL BET: {stake} KSh on {target}")
                    else:
                        print(f"❌ MANUAL BET FAILED: {target}")
                
                elif command.startswith('stake '):
                    try:
                        new_stake = int(command.split()[1])
                        if 5 <= new_stake <= 1000:
                            self.strategy['base_unit'] = new_stake
                            print(f"💰 Stake updated: {new_stake} KSh")
                        else:
                            print("❌ Stake must be 5-1000 KSh")
                    except:
                        print("❌ Invalid stake amount")
                
                elif command.startswith('strategy '):
                    strategy_type = command.split()[1]
                    if strategy_type in ['conservative', 'moderate', 'aggressive', 'adaptive']:
                        self.strategy['type'] = strategy_type
                        print(f"🧠 Strategy updated: {strategy_type}")
                    else:
                        print("❌ Invalid strategy type")
                
                elif command == 'stop':
                    break
                
                elif command == '':
                    continue
                
                else:
                    print("💡 Commands: status, analyze, bet red/black, stake [amount], strategy [type], stop")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Command error: {e}")
    
    def print_status(self):
        """Print current status"""
        print("\n📊 INTELLIGENT BOT STATUS:")
        print(f"   Running: {'Yes' if self.running else 'No'}")
        print(f"   Logged In: {'Yes' if self.logged_in else 'No'}")
        print(f"   Game Type: {self.game_type}")
        print(f"   Phase: {self.game_state['phase']}")
        print(f"   Time Remaining: {self.game_state['time_remaining']}s")
        print(f"   Last Number: {self.game_state['last_number']}")
        print(f"   History: {list(self.game_state['history'])[-10:]}")
        
        print(f"\n📈 STATISTICS:")
        print(f"   Total Bets: {self.stats['total_bets']}")
        print(f"   Wins: {self.stats['wins']}")
        print(f"   Losses: {self.stats['losses']}")
        print(f"   Win Rate: {self.stats['win_rate']:.1f}%")
        print(f"   Total Profit: {self.stats['total_profit']:+.2f} KSh")
        print(f"   Current Streak: {self.stats['current_streak']}")
        print(f"   Biggest Win: {self.stats['biggest_win']:+.2f} KSh")
        print(f"   Biggest Loss: {self.stats['biggest_loss']:+.2f} KSh")
        
        print(f"\n🧠 STRATEGY:")
        print(f"   Type: {self.strategy['type']}")
        print(f"   Base Unit: {self.strategy['base_unit']} KSh")
        print(f"   Win Target: {self.strategy['win_target']:.1%}")
        print(f"   Loss Limit: {self.strategy['loss_limit']}")
        print(f"   Pattern Strength: {self.analysis['pattern_strength']:.2f}")
        
        print(f"\n📊 ANALYSIS:")
        print(f"   Dominant Color: {self.analysis['dominant_color']}")
        print(f"   Color Trend: {self.analysis['color_trend']}")
        print(f"   Hot Numbers: {self.analysis['hot_numbers']}")
        print(f"   Colors Seen: {dict(self.analysis['colors_seen'])}")
    
    def print_analysis(self):
        """Print detailed analysis"""
        print("\n🧠 DETAILED PATTERN ANALYSIS:")
        
        if len(self.game_state['history']) < 5:
            print("   ⏳ Insufficient data for analysis")
            return
        
        recent_colors = list(self.game_state['history'])[-20:]
        
        # Streak analysis
        streaks = self.find_streaks(recent_colors)
        print(f"   Recent Streaks: {streaks}")
        
        # Frequency analysis
        color_count = Counter(recent_colors)
        total = color_count['red'] + color_count['black']
        
        if total > 0:
            red_percentage = (color_count['red'] / total) * 100
            black_percentage = (color_count['black'] / total) * 100
            
            print(f"   Color Distribution: R:{red_percentage:.1f}% B:{black_percentage:.1f}%")
            
            # Trend analysis
            if abs(red_percentage - 50) > 10:
                print(f"   Trend: Red dominant ({red_percentage:.1f}%)")
            elif abs(black_percentage - 50) > 10:
                print(f"   Trend: Black dominant ({black_percentage:.1f}%)")
            else:
                print(f"   Trend: Balanced ({red_percentage:.1f}% R | {black_percentage:.1f}% B)")
        
        # Pattern strength
        if len(streaks) > 0:
            avg_streak_length = sum(len(s) for s in streaks) / len(streaks)
            print(f"   Average Streak Length: {avg_streak_length:.1f}")
            print(f"   Max Streak Length: {max(len(s) for s in streaks) if streaks else 0}")
        
        # Recommendations
        print(f"\n🎯 RECOMMENDATIONS:")
        
        if self.analysis['dominant_color'] == 'red':
            print("   💡 Consider betting BLACK (opposite of dominant)")
        elif self.analysis['dominant_color'] == 'black':
            print("   💡 Consider betting RED (opposite of dominant)")
        else:
            print("   💡 Continue with balanced approach")
        
        if self.analysis['pattern_strength'] > 0.6:
            print("   💡 Strong patterns detected - increase confidence in bets")
        elif self.analysis['pattern_strength'] < 0.3:
            print("   💡 Weak patterns - use conservative approach")
        else:
            print("   💡 Moderate patterns - current strategy is good")
    
    def stop(self):
        """Stop the intelligent bot"""
        try:
            self.running = False
            time.sleep(2)
            
            if self.driver:
                self.driver.quit()
            
            runtime = time.time() - self.stats['start_time'] if self.stats['start_time'] else 0
            
            print("\n🧠 INTELLIGENT BOT STOPPED")
            print("=" * 60)
            print(f"⏱️ Total Runtime: {int(runtime/60)}m {int(runtime%60)}s")
            print(f"📊 Final Statistics:")
            print(f"   Total Bets: {self.stats['total_bets']}")
            print(f"   Wins: {self.stats['wins']}")
            print(f"   Losses: {self.stats['losses']}")
            print(f"   Win Rate: {self.stats['win_rate']:.1f}%")
            print(f"   Total Profit: {self.stats['total_profit']:+.2f} KSh")
            print(f"   Biggest Win: {self.stats['biggest_win']:+.2f} KSh")
            print(f"   Biggest Loss: {self.stats['biggest_loss']:+.2f} KSh")
            print(f"   Current Streak: {self.stats['current_streak']}")
            print(f"   Numbers Analyzed: {len(self.stats['numbers_seen'])}")
            print(f"   Colors Seen: {dict(self.stats['colors_seen'])}")
            print(f"   Patterns Detected: {len(self.analysis['patterns'])}")
            print("=" * 60)
            
        except Exception as e:
            print(f"❌ Stop error: {e}")

def main():
    print("🧠 INTELLIGENT ROULETTE BOT")
    print("🎯 Deep game understanding & adaptive strategies")
    print("💡 Learns patterns and optimizes betting")
    print("=" * 60)
    
    bot = IntelligentRouletteBot()
    bot.start_intelligent_bot()

if __name__ == "__main__":
    main()
