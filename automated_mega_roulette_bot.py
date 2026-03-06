"""
Fully Automated Mega Roulette Bot
Actually places bets automatically on Betika
"""

import time
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class AutomatedMegaRouletteBot:
    def __init__(self):
        self.driver = None
        self.results_history = []
        self.betting_stake = 10  # Starting stake in KSh
        self.last_bet = None
        self.profit_loss = 0
        self.consecutive_losses = 0
        self.base_stake = 10
        
    def setup_browser(self):
        """Setup browser"""
        options = Options()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1400,900")
        
        self.driver = webdriver.Chrome(options=options)
        return True
    
    def start_automated_bot(self):
        """Start the fully automated betting bot"""
        try:
            # Navigate to Mega Roulette
            url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
            print(f"🎯 Opening: {url}")
            self.driver.get(url)
            
            print("⏳ Waiting 25 seconds for game to load...")
            print("🎮 Make sure you're logged into Betika!")
            print("💰 Make sure you have balance in your account!")
            time.sleep(25)
            
            # Find game iframe
            iframes = self.driver.find_elements(By.TAG_NAME, "iframe")
            print(f"📋 Found {len(iframes)} iframes")
            
            game_iframe = None
            for i, iframe in enumerate(iframes):
                try:
                    src = iframe.get_attribute('src') or "no-src"
                    if any(skip in src.lower() for skip in ['doubleclick', 'google', 'facebook', 'analytics']):
                        continue
                    
                    self.driver.switch_to.frame(iframe)
                    time.sleep(1)
                    
                    iframe_source = self.driver.page_source.lower()
                    if any(keyword in iframe_source for keyword in ['roulette', 'pragmatic', 'casino', 'bet', 'game']):
                        print(f"🎯 Found game in iframe {i}")
                        game_iframe = iframe
                        break
                    
                    self.driver.switch_to.default_content()
                except:
                    try:
                        self.driver.switch_to.default_content()
                    except:
                        pass
                    continue
            
            if not game_iframe:
                print("❌ No game iframe found!")
                return False
            
            print("🚀 Starting FULLY AUTOMATED betting bot...")
            print("=" * 60)
            print("⚠️  THIS WILL PLACE REAL BETS AUTOMATICALLY!")
            print("⚠️  MAKE SURE YOU WANT TO PROCEED!")
            print("=" * 60)
            
            # Wait for user confirmation
            input("Press Enter to start automated betting...")
            
            # Main monitoring and betting loop
            last_number = None
            round_count = 0
            betting_round = False  # Track if we're in a betting round
            
            while True:
                try:
                    round_count += 1
                    
                    # Get current result
                    iframe_source = self.driver.page_source
                    
                    # Look for numbers
                    number_patterns = [
                        r'>([0-9]{1,2})<',
                        r'"(\d{1,2})"',
                        r"'(\d{1,2})'",
                        r'>(\d{1,2})\s*<\/span>',
                    ]
                    
                    found_numbers = set()
                    for pattern in number_patterns:
                        matches = re.findall(pattern, iframe_source)
                        for match in matches:
                            try:
                                num = int(match)
                                if 0 <= num <= 36:
                                    found_numbers.add(num)
                            except:
                                continue
                    
                    # Process new result
                    if found_numbers:
                        current_number = max(found_numbers)
                        
                        if current_number != last_number:
                            last_number = current_number
                            
                            # Add to history
                            self.results_history.append(current_number)
                            if len(self.results_history) > 10:
                                self.results_history.pop(0)
                            
                            # Check if last bet won/lost
                            if self.last_bet:
                                bet_won = self.check_bet_won(self.last_bet, current_number)
                                if bet_won:
                                    self.profit_loss += self.last_bet['stake']
                                    self.consecutive_losses = 0
                                    self.betting_stake = self.base_stake  # Reset to base stake
                                    print(f"   ✅ LAST BET WON! +{self.last_bet['stake']} KSh")
                                else:
                                    self.profit_loss -= self.last_bet['stake']
                                    self.consecutive_losses += 1
                                    # Martingale: double stake after loss
                                    self.betting_stake = min(self.betting_stake * 2, 1000)  # Cap at 1000 KSh
                                    print(f"   ❌ LAST BET LOST! -{self.last_bet['stake']} KSh")
                                    print(f"   📈 Consecutive losses: {self.consecutive_losses}")
                            
                            # Display current result
                            self.display_result(current_number, round_count)
                            
                            # Analyze and place automated bet
                            bet_decision = self.analyze_patterns()
                            
                            if bet_decision:
                                print(f"   🎲 AUTOMATED BET: {self.betting_stake} KSh on {bet_decision}")
                                success = self.place_automated_bet(bet_decision)
                                if success:
                                    print(f"   ✅ BET PLACED SUCCESSFULLY!")
                                else:
                                    print(f"   ❌ FAILED TO PLACE BET!")
                            else:
                                print("   ⏸️  NO BETTING OPPORTUNITY")
                            
                            print("-" * 40)
                            betting_round = False  # Reset for next round
                    
                    # Check if we're in a betting period (between rounds)
                    if not betting_round:
                        time.sleep(3)
                    
                except KeyboardInterrupt:
                    print("\n⏹️ Bot stopped by user")
                    break
                except Exception as e:
                    print(f"⚠️ Error: {e}")
                    time.sleep(2)
        
        except Exception as e:
            print(f"❌ Bot error: {e}")
        
        finally:
            if self.driver:
                self.driver.quit()
    
    def display_result(self, current_number, round_count):
        """Display the current result"""
        print(f"\n🎯 ROUND {round_count}: {current_number}")
        
        # Determine color
        if current_number == 0:
            color = "GREEN"
        elif current_number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            color = "RED"
        else:
            color = "BLACK"
        
        print(f"   Color: {color}")
        print(f"   💰 Total P/L: {self.profit_loss:+d} KSh")
        print(f"   📊 History: {self.results_history[-5:]}")
        print(f"   💵 Current Stake: {self.betting_stake} KSh")
    
    def analyze_patterns(self):
        """Analyze patterns and return betting decision"""
        if len(self.results_history) < 3:
            return None
        
        # Get last 3 results colors
        last_colors = []
        for num in self.results_history[-3:]:
            if num == 0:
                last_colors.append("GREEN")
            elif num in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
                last_colors.append("RED")
            else:
                last_colors.append("BLACK")
        
        # Check for streaks (highest priority)
        if last_colors.count("RED") >= 3:
            return "BLACK"
        elif last_colors.count("BLACK") >= 3:
            return "RED"
        
        # Check for alternating pattern
        if len(self.results_history) >= 4:
            last_4_colors = []
            for num in self.results_history[-4:]:
                if num == 0:
                    last_4_colors.append("GREEN")
                elif num in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
                    last_4_colors.append("RED")
                else:
                    last_4_colors.append("BLACK")
            
            if (last_4_colors[0] == last_4_colors[2] and 
                last_4_colors[1] == last_4_colors[3] and 
                last_4_colors[0] != last_4_colors[1]):
                return last_4_colors[0]  # Bet on pattern continuing
        
        # Check for zero frequency
        if len(self.results_history) >= 8 and 0 not in self.results_history[-8:]:
            return "RED"  # Bet on red after zero drought
        
        return None
    
    def place_automated_bet(self, bet_target):
        """Place an automated bet on Betika"""
        try:
            print(f"   🎯 Attempting to place bet on {bet_target}...")
            
            # Wait for betting buttons to be available
            time.sleep(2)
            
            # Look for betting buttons - these are common selectors
            betting_selectors = [
                f"button[data-bet='{bet_target.lower()}']",
                f".bet-{bet_target.lower()}",
                f"button[onclick*='{bet_target.lower()}']",
                f".{bet_target.lower()}-bet",
                f"button:contains('{bet_target}')",
                f".betting-button[data-color='{bet_target.lower()}']",
                f".roulette-bet[data-target='{bet_target.lower()}']",
                f"button.bet-button[data-value='{bet_target.lower()}']",
            ]
            
            # Also try generic betting buttons
            generic_selectors = [
                ".bet-button",
                ".roulette-bet",
                ".betting-button",
                "button.bet",
                ".place-bet",
                "button[data-bet]",
            ]
            
            button_found = False
            
            # Try specific selectors first
            for selector in betting_selectors:
                try:
                    buttons = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for button in buttons:
                        if bet_target.lower() in button.text.lower() or bet_target.lower() in str(button.get_attribute('class')).lower():
                            print(f"   🎯 Found betting button: {selector}")
                            button_found = True
                            
                            # Click the button
                            ActionChains(self.driver).move_to_element(button).click().perform()
                            time.sleep(1)
                            break
                    
                    if button_found:
                        break
                except Exception as e:
                    continue
            
            # If no specific button found, try generic buttons
            if not button_found:
                for selector in generic_selectors:
                    try:
                        buttons = self.driver.find_elements(By.CSS_SELECTOR, selector)
                        for button in buttons:
                            button_text = button.text.strip().lower()
                            if bet_target.lower() in button_text:
                                print(f"   🎯 Found generic betting button: {button_text}")
                                button_found = True
                                
                                # Click the button
                                ActionChains(self.driver).move_to_element(button).click().perform()
                                time.sleep(1)
                                break
                        
                        if button_found:
                            break
                    except Exception as e:
                        continue
            
            if not button_found:
                print(f"   ❌ Could not find betting button for {bet_target}")
                return False
            
            # Set stake amount
            stake_set = self.set_stake_amount(self.betting_stake)
            if not stake_set:
                print(f"   ❌ Could not set stake amount")
                return False
            
            # Confirm bet
            bet_confirmed = self.confirm_bet()
            if not bet_confirmed:
                print(f"   ❌ Could not confirm bet")
                return False
            
            # Record the bet
            self.last_bet = {
                'target': bet_target,
                'stake': self.betting_stake,
                'time': time.strftime('%H:%M:%S')
            }
            
            return True
            
        except Exception as e:
            print(f"   ❌ Error placing bet: {e}")
            return False
    
    def set_stake_amount(self, amount):
        """Set the betting stake amount"""
        try:
            print(f"   💰 Setting stake to {amount} KSh...")
            
            # Look for stake input field
            stake_selectors = [
                "input[name='stake']",
                "input[name='amount']",
                "input.stake-amount",
                "input.bet-amount",
                "input[data-stake]",
                ".stake-input",
                ".amount-input",
                "input[type='number']",
            ]
            
            stake_input = None
            for selector in stake_selectors:
                try:
                    inputs = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for input_elem in inputs:
                        if input_elem.is_displayed() and input_elem.is_enabled():
                            stake_input = input_elem
                            break
                    if stake_input:
                        break
                except:
                    continue
            
            if stake_input:
                # Clear and set new stake
                stake_input.clear()
                stake_input.send_keys(str(amount))
                time.sleep(1)
                print(f"   ✅ Stake set to {amount} KSh")
                return True
            else:
                print(f"   ❌ Could not find stake input field")
                return False
                
        except Exception as e:
            print(f"   ❌ Error setting stake: {e}")
            return False
    
    def confirm_bet(self):
        """Confirm the bet placement"""
        try:
            print(f"   ✅ Confirming bet...")
            
            # Look for confirm button
            confirm_selectors = [
                "button.confirm-bet",
                "button.place-bet",
                "button.bet-confirm",
                "button[data-action='confirm']",
                ".confirm-button",
                ".place-bet-button",
                "button:contains('Confirm')",
                "button:contains('Place Bet')",
            ]
            
            for selector in confirm_selectors:
                try:
                    buttons = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for button in buttons:
                        if button.is_displayed() and button.is_enabled():
                            button_text = button.text.strip().lower()
                            if any(word in button_text for word in ['confirm', 'place', 'bet', 'submit']):
                                print(f"   🎯 Found confirm button: {button_text}")
                                ActionChains(self.driver).move_to_element(button).click().perform()
                                time.sleep(2)
                                return True
                except:
                    continue
            
            print(f"   ❌ Could not find confirm button")
            return False
            
        except Exception as e:
            print(f"   ❌ Error confirming bet: {e}")
            return False
    
    def check_bet_won(self, last_bet, current_number):
        """Check if the last bet won"""
        if not last_bet:
            return False
        
        target = last_bet['target']
        
        if target == "RED":
            return current_number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]
        elif target == "BLACK":
            return current_number in [2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35]
        elif target == "GREEN":
            return current_number == 0
        
        return False

def main():
    """Main entry point"""
    print("🎲 FULLY AUTOMATED Mega Roulette Bot")
    print("=" * 60)
    print("⚠️  WARNING: This will place REAL BETS automatically!")
    print("⚠️  Make sure you have sufficient balance!")
    print("⚠️  Make sure you're logged into Betika!")
    print("=" * 60)
    print("Features:")
    print("✅ Automatic pattern detection")
    print("✅ Automatic bet placement")
    print("✅ Martingale staking system")
    print("✅ Real-time P/L tracking")
    print("=" * 60)
    
    bot = AutomatedMegaRouletteBot()
    
    if bot.setup_browser():
        bot.start_automated_bot()
    else:
        print("❌ Failed to setup browser")

if __name__ == "__main__":
    main()
