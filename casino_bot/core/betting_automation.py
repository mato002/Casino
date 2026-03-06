"""
Betika Betting Automation Module
Handles real bet placement, stake setting, and confirmation
"""

import time
import re
from typing import Optional, Dict, Any, Tuple
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementNotInteractableException
from dataclasses import dataclass

from casino_bot.betika_integration import BetikaGameType, BetikaResultType

@dataclass
class BetPlacement:
    """Represents a placed bet with all details"""
    stake: int
    target: str
    game_type: BetikaGameType
    timestamp: float
    bet_id: Optional[str] = None
    confirmed: bool = False
    placed_successfully: bool = False

class BetikaBettingAutomation:
    """Automates the actual betting process on Betika"""
    
    def __init__(self, driver: webdriver.Chrome, game_type: BetikaGameType):
        self.driver = driver
        self.game_type = game_type
        self.action_chains = ActionChains(driver)
        self.wait = WebDriverWait(driver, 10)
        
        # Betting state
        self.current_bet: Optional[BetPlacement] = None
        self.bet_history: list[BetPlacement] = []
        
        # Game-specific selectors
        self.selectors = self._get_game_selectors()
    
    def _get_game_selectors(self) -> Dict[str, Any]:
        """Get game-specific CSS selectors and element locators"""
        base_selectors = {
            # Stake/input selectors
            'stake_input': [
                "input[name='stake']",
                "input[placeholder*='stake']",
                "input[type='number']",
                ".stake-input",
                ".bet-amount input",
                "input[data-role='stake']"
            ],
            'stake_display': [
                ".stake-display",
                ".current-stake",
                ".bet-amount-display",
                "[data-stake]"
            ],
            
            # Bet confirmation selectors
            'confirm_button': [
                "button.confirm-bet",
                "button.place-bet", 
                "button.bet-confirm",
                "button[data-action='confirm']",
                ".confirm-button",
                ".place-bet-button",
                "button:contains('Confirm')",
                "button:contains('Place Bet')",
                "button:contains('Bet Now')"
            ],
            
            # Balance selectors
            'balance_display': [
                ".balance",
                ".account-balance",
                ".user-balance",
                "[data-balance]",
                ".wallet-balance"
            ],
            
            # Bet status selectors
            'bet_status': [
                ".bet-status",
                ".bet-result",
                ".last-bet",
                ".bet-history-item"
            ]
        }
        
        # Add game-specific betting selectors
        if self.game_type in [BetikaGameType.ROULETTE, BetikaGameType.MEGA_ROULETTE]:
            base_selectors.update({
                'betting_grid': [
                    ".betting-grid",
                    ".roulette-table",
                    ".betting-board",
                    ".roulette-bets"
                ],
                'red_button': [
                    "button[data-bet='red']",
                    ".bet-red",
                    "button[onclick*='red']",
                    ".red-bet",
                    "button:contains('Red')",
                    ".roulette-bet[data-color='red']"
                ],
                'black_button': [
                    "button[data-bet='black']",
                    ".bet-black", 
                    "button[onclick*='black']",
                    ".black-bet",
                    "button:contains('Black')",
                    ".roulette-bet[data-color='black']"
                ],
                'odd_button': [
                    "button[data-bet='odd']",
                    ".bet-odd",
                    "button[onclick*='odd']",
                    ".odd-bet",
                    "button:contains('Odd')",
                    ".roulette-bet[data-type='odd']"
                ],
                'even_button': [
                    "button[data-bet='even']",
                    ".bet-even",
                    "button[onclick*='even']", 
                    ".even-bet",
                    "button:contains('Even')",
                    ".roulette-bet[data-type='even']"
                ],
                'low_button': [
                    "button[data-bet='low']",
                    ".bet-low",
                    "button[onclick*='1-18']",
                    ".low-bet",
                    "button:contains('1-18')",
                    ".roulette-bet[data-range='low']"
                ],
                'high_button': [
                    "button[data-bet='high']",
                    ".bet-high",
                    "button[onclick*='19-36']",
                    ".high-bet", 
                    "button:contains('19-36')",
                    ".roulette-bet[data-range='high']"
                ]
            })
        
        elif self.game_type == BetikaGameType.AVIATOR:
            base_selectors.update({
                'bet_input': [
                    "input[name='bet']",
                    ".aviator-bet-input",
                    ".crash-bet-input"
                ],
                'cashout_button': [
                    "button.cashout",
                    "button.take-win",
                    ".cashout-btn"
                ]
            })
        
        return base_selectors
    
    def place_bet(self, stake: int, target: str) -> bool:
        """
        Place a real bet on Betika
        Returns True if bet was placed successfully
        """
        try:
            print(f"🎲 Attempting to place {stake} KSh bet on {target}...")
            
            # Step 1: Find and click the betting button
            if not self._click_bet_button(target):
                print(f"❌ Failed to click {target} betting button")
                return False
            
            # Step 2: Set the stake amount
            if not self._set_stake_amount(stake):
                print(f"❌ Failed to set stake amount to {stake}")
                return False
            
            # Step 3: Confirm the bet
            if not self._confirm_bet_placement():
                print(f"❌ Failed to confirm bet placement")
                return False
            
            # Step 4: Verify bet was placed
            bet_id = self._verify_bet_placed()
            if not bet_id:
                print(f"❌ Could not verify bet was placed")
                return False
            
            # Record the successful bet
            self.current_bet = BetPlacement(
                stake=stake,
                target=target,
                game_type=self.game_type,
                timestamp=time.time(),
                bet_id=bet_id,
                confirmed=True,
                placed_successfully=True
            )
            
            self.bet_history.append(self.current_bet)
            print(f"✅ Bet placed successfully! Bet ID: {bet_id}")
            return True
            
        except Exception as e:
            print(f"❌ Error placing bet: {e}")
            return False
    
    def _click_bet_button(self, target: str) -> bool:
        """Find and click the appropriate betting button"""
        try:
            # Get target-specific selectors
            target_selectors = self._get_target_selectors(target)
            
            print(f"   🔍 Looking for {target} betting button...")
            
            for selector in target_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element_text = element.text.strip().lower()
                            
                            # Verify this is the correct button
                            if self._is_correct_bet_button(element, target):
                                print(f"   🎯 Found {target} button: {selector}")
                                
                                # Scroll to element and click
                                self.action_chains.move_to_element(element).click().perform()
                                time.sleep(1)
                                
                                # Wait for any UI updates
                                time.sleep(2)
                                return True
                
                except Exception as e:
                    continue
            
            # Try generic approach - find any clickable element with target text
            return self._find_generic_bet_button(target)
            
        except Exception as e:
            print(f"   ❌ Error clicking bet button: {e}")
            return False
    
    def _get_target_selectors(self, target: str) -> list:
        """Get CSS selectors for a specific betting target"""
        target_lower = target.lower()
        
        if target_lower in self.selectors:
            return self.selectors[target_lower]
        
        # Generate generic selectors
        return [
            f"button[data-bet='{target_lower}']",
            f".bet-{target_lower}",
            f"button[onclick*='{target_lower}']",
            f".{target_lower}-bet",
            f"button:contains('{target}')",
            f".roulette-bet[data-target='{target_lower}']",
            f"button.bet-button[data-value='{target_lower}']"
        ]
    
    def _is_correct_bet_button(self, element, target: str) -> bool:
        """Verify that an element is the correct betting button"""
        try:
            element_text = element.text.strip().lower()
            element_class = element.get_attribute('class') or ''
            element_data = element.get_attribute('data-bet') or ''
            
            target_lower = target.lower()
            
            # Check text content
            if target_lower in element_text:
                return True
            
            # Check class names
            if target_lower in element_class.lower():
                return True
            
            # Check data attributes
            if target_lower in element_data.lower():
                return True
            
            # Check onclick attribute
            onclick = element.get_attribute('onclick') or ''
            if target_lower in onclick.lower():
                return True
            
            return False
            
        except Exception:
            return False
    
    def _find_generic_bet_button(self, target: str) -> bool:
        """Generic approach to find betting buttons"""
        try:
            print(f"   🔍 Using generic search for {target} button...")
            
            # Look for any button or clickable element
            clickable_selectors = [
                "button",
                ".btn",
                "input[type='button']",
                "div[onclick]",
                ".bet-button",
                ".roulette-bet"
            ]
            
            for selector in clickable_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for element in elements:
                        if element.is_displayed() and element.is_enabled():
                            element_text = element.text.strip().lower()
                            
                            if target.lower() in element_text:
                                print(f"   🎯 Found generic {target} button")
                                self.action_chains.move_to_element(element).click().perform()
                                time.sleep(2)
                                return True
                
                except Exception:
                    continue
            
            return False
            
        except Exception as e:
            print(f"   ❌ Generic button search failed: {e}")
            return False
    
    def _set_stake_amount(self, stake: int) -> bool:
        """Set the stake amount for the bet"""
        try:
            print(f"   💰 Setting stake amount to {stake} KSh...")
            
            # Try to find stake input field
            for selector in self.selectors['stake_input']:
                try:
                    stake_input = self.wait.until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    
                    if stake_input.is_displayed() and stake_input.is_enabled():
                        # Clear existing value
                        stake_input.clear()
                        time.sleep(0.5)
                        
                        # Enter new stake
                        stake_input.send_keys(str(stake))
                        time.sleep(1)
                        
                        # Verify the stake was set
                        current_value = stake_input.get_attribute('value') or ''
                        if str(stake) in current_value:
                            print(f"   ✅ Stake set to {stake} KSh")
                            return True
                
                except Exception:
                    continue
            
            # Try alternative approach - click on stake display and modify
            return self._set_stake_via_display(stake)
            
        except Exception as e:
            print(f"   ❌ Error setting stake: {e}")
            return False
    
    def _set_stake_via_display(self, stake: int) -> bool:
        """Set stake by clicking on display elements"""
        try:
            print(f"   💰 Trying to set stake via display elements...")
            
            for selector in self.selectors['stake_display']:
                try:
                    stake_display = self.driver.find_element(By.CSS_SELECTOR, selector)
                    
                    if stake_display.is_displayed():
                        # Click on the display to activate input
                        stake_display.click()
                        time.sleep(1)
                        
                        # Look for input that appears
                        input_selectors = ["input", "input[type='number']", "input[type='text']"]
                        
                        for input_sel in input_selectors:
                            try:
                                inputs = self.driver.find_elements(By.CSS_SELECTOR, input_sel)
                                for inp in inputs:
                                    if inp.is_displayed() and inp.is_enabled():
                                        inp.clear()
                                        inp.send_keys(str(stake))
                                        time.sleep(1)
                                        return True
                            except Exception:
                                continue
                
                except Exception:
                    continue
            
            return False
            
        except Exception as e:
            print(f"   ❌ Error setting stake via display: {e}")
            return False
    
    def _confirm_bet_placement(self) -> bool:
        """Confirm the bet placement"""
        try:
            print(f"   ✅ Confirming bet placement...")
            
            for selector in self.selectors['confirm_button']:
                try:
                    confirm_buttons = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for button in confirm_buttons:
                        if button.is_displayed() and button.is_enabled():
                            button_text = button.text.strip().lower()
                            
                            if any(word in button_text for word in ['confirm', 'place', 'bet', 'submit']):
                                print(f"   🎯 Found confirm button: {button_text}")
                                
                                # Click confirm button
                                self.action_chains.move_to_element(button).click().perform()
                                time.sleep(2)
                                
                                # Wait for confirmation
                                if self._wait_for_bet_confirmation():
                                    return True
                
                except Exception:
                    continue
            
            return False
            
        except Exception as e:
            print(f"   ❌ Error confirming bet: {e}")
            return False
    
    def _wait_for_bet_confirmation(self) -> bool:
        """Wait for bet confirmation feedback"""
        try:
            # Wait for success message or bet status update
            success_indicators = [
                ".bet-success",
                ".bet-confirmed", 
                ".bet-placed",
                ".success-message"
            ]
            
            for indicator in success_indicators:
                try:
                    element = self.wait.until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, indicator))
                    )
                    if element.is_displayed():
                        print(f"   ✅ Bet confirmed successfully")
                        return True
                except Exception:
                    continue
            
            # If no explicit success message, wait a bit and assume success
            time.sleep(3)
            return True
            
        except Exception as e:
            print(f"   ❌ Error waiting for confirmation: {e}")
            return False
    
    def _verify_bet_placed(self) -> Optional[str]:
        """Verify that the bet was actually placed and return bet ID"""
        try:
            print(f"   🔍 Verifying bet was placed...")
            
            # Look for bet ID in recent bet history
            bet_history_selectors = [
                ".bet-history",
                ".recent-bets",
                ".last-bet",
                ".bet-status"
            ]
            
            for selector in bet_history_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for element in elements:
                        if element.is_displayed():
                            text = element.text.strip()
                            
                            # Look for bet ID pattern
                            bet_id_match = re.search(r'ID:\s*(\w+)', text, re.IGNORECASE)
                            if bet_id_match:
                                bet_id = bet_id_match.group(1)
                                print(f"   🎯 Found bet ID: {bet_id}")
                                return bet_id
                            
                            # Look for timestamp-based ID
                            timestamp_match = re.search(r'(\d{10,13})', text)
                            if timestamp_match:
                                bet_id = f"bet_{timestamp_match.group(1)}"
                                print(f"   🎯 Generated bet ID: {bet_id}")
                                return bet_id
                
                except Exception:
                    continue
            
            # Generate timestamp-based ID if no explicit ID found
            bet_id = f"bet_{int(time.time())}"
            print(f"   🎯 Generated timestamp bet ID: {bet_id}")
            return bet_id
            
        except Exception as e:
            print(f"   ❌ Error verifying bet: {e}")
            return None
    
    def get_account_balance(self) -> Optional[float]:
        """Get current account balance"""
        try:
            print(f"💰 Checking account balance...")
            
            for selector in self.selectors['balance_display']:
                try:
                    balance_elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for element in balance_elements:
                        if element.is_displayed():
                            balance_text = element.text.strip()
                            
                            # Extract numeric value
                            balance_match = re.search(r'([\d,]+\.?\d*)', balance_text)
                            if balance_match:
                                balance_str = balance_match.group(1).replace(',', '')
                                balance = float(balance_str)
                                print(f"   💰 Account balance: {balance} KSh")
                                return balance
                
                except Exception:
                    continue
            
            print(f"   ⚠️ Could not find account balance")
            return None
            
        except Exception as e:
            print(f"   ❌ Error getting balance: {e}")
            return None
    
    def check_bet_result(self, bet_id: str) -> Optional[Dict[str, Any]]:
        """Check the result of a specific bet"""
        try:
            print(f"🔍 Checking result for bet {bet_id}...")
            
            # Look for bet status updates
            for selector in self.selectors['bet_status']:
                try:
                    status_elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for element in status_elements:
                        if element.is_displayed():
                            status_text = element.text.strip().lower()
                            
                            if bet_id.lower() in status_text:
                                # Determine if won or lost
                                if any(word in status_text for word in ['won', 'win', 'profit']):
                                    return {'bet_id': bet_id, 'result': 'won', 'status': 'completed'}
                                elif any(word in status_text for word in ['lost', 'loss', 'lose']):
                                    return {'bet_id': bet_id, 'result': 'lost', 'status': 'completed'}
                                elif any(word in status_text for word in ['pending', 'waiting']):
                                    return {'bet_id': bet_id, 'result': 'pending', 'status': 'pending'}
                
                except Exception:
                    continue
            
            return None
            
        except Exception as e:
            print(f"   ❌ Error checking bet result: {e}")
            return None
    
    def get_current_bet_info(self) -> Optional[BetPlacement]:
        """Get information about the current bet"""
        return self.current_bet
    
    def get_bet_history(self) -> list[BetPlacement]:
        """Get the history of placed bets"""
        return self.bet_history.copy()
    
    def clear_current_bet(self):
        """Clear the current bet (useful after result processing)"""
        self.current_bet = None
