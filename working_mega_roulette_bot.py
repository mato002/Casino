"""
Working Mega Roulette Bot
Actually monitors and provides betting decisions
"""

import time
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class WorkingMegaRouletteBot:
    def __init__(self):
        self.driver = None
        self.results_history = []
        self.betting_stake = 10  # Starting stake in KSh
        self.last_bet = None
        self.profit_loss = 0
        
    def setup_browser(self):
        """Setup browser"""
        options = Options()
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1400,900")
        
        self.driver = webdriver.Chrome(options=options)
        return True
    
    def start_bot(self):
        """Start the actual betting bot"""
        try:
            # Navigate to Mega Roulette
            url = "https://www.betika.com/en-ke/casino/game?mode=R&gameID=2901&gameName=MegaRoulette3000&gameProvider=Pragmatic&category=Live%20Games&filter=Live%20Games"
            print(f"🎯 Opening: {url}")
            self.driver.get(url)
            
            print("⏳ Waiting 25 seconds for game to load...")
            print("🎮 Make sure you're logged into Betika!")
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
            
            print("🚀 Starting real betting bot...")
            print("=" * 60)
            
            # Main monitoring loop
            last_number = None
            round_count = 0
            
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
                            
                            # Analyze and make betting decision
                            self.analyze_and_bet(current_number, round_count)
                    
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
    
    def analyze_and_bet(self, current_number, round_count):
        """Analyze patterns and make betting decisions"""
        print(f"\n🎯 ROUND {round_count}: {current_number}")
        
        # Determine color
        if current_number == 0:
            color = "GREEN"
        elif current_number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            color = "RED"
        else:
            color = "BLACK"
        
        print(f"   Color: {color}")
        
        # Check last bet result
        if self.last_bet:
            bet_won = self.check_bet_won(self.last_bet, current_number)
            if bet_won:
                self.profit_loss += self.last_bet['stake']
                print(f"   ✅ LAST BET WON! +{self.last_bet['stake']} KSh")
            else:
                self.profit_loss -= self.last_bet['stake']
                print(f"   ❌ LAST BET LOST! -{self.last_bet['stake']} KSh")
        
        print(f"   💰 Total P/L: {self.profit_loss:+d} KSh")
        print(f"   📊 History: {self.results_history[-5:]}")
        
        # Pattern analysis and betting decision
        bet_decision = self.analyze_patterns()
        
        if bet_decision:
            print(f"   🎲 BETTING DECISION: {bet_decision}")
            self.place_bet(bet_decision)
        else:
            print("   ⏸️  NO BETTING OPPORTUNITY")
        
        print("-" * 40)
    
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
        
        # Check for streaks
        if last_colors.count("RED") >= 3:
            return "BLACK"
        elif last_colors.count("BLACK") >= 3:
            return "RED"
        
        # Check for alternating pattern
        if len(last_colors) == 4:
            if (last_colors[0] == last_colors[2] and 
                last_colors[1] == last_colors[3] and 
                last_colors[0] != last_colors[1]):
                return last_colors[0]  # Bet on pattern continuing
        
        # Check for zero frequency
        if 0 not in self.results_history[-10:]:
            return "RED"  # Bet on red after zero drought
        
        return None
    
    def place_bet(self, bet_target):
        """Place a bet (simulated for now)"""
        self.last_bet = {
            'target': bet_target,
            'stake': self.betting_stake,
            'time': time.strftime('%H:%M:%S')
        }
        
        print(f"   💵 PLACING BET: {self.betting_stake} KSh on {bet_target}")
        print(f"   ⏰ Time: {self.last_bet['time']}")
        
        # In a real implementation, you would:
        # 1. Find betting buttons in the iframe
        # 2. Click the appropriate button
        # 3. Confirm stake
        # 4. Place bet
    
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
    print("🎲 Working Mega Roulette Bot")
    print("=" * 60)
    print("This bot will:")
    print("1. Monitor Mega Roulette in real-time")
    print("2. Analyze betting patterns")
    print("3. Make betting decisions")
    print("4. Track profit/loss")
    print("=" * 60)
    print("⚠️  Make sure you're logged into Betika!")
    print("⚠️  This shows betting decisions (manual placement)")
    print("=" * 60)
    
    bot = WorkingMegaRouletteBot()
    
    if bot.setup_browser():
        bot.start_bot()
    else:
        print("❌ Failed to setup browser")

if __name__ == "__main__":
    main()
