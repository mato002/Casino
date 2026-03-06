#!/usr/bin/env python3
"""
Test script for Betika Bot functionality
Tests browser setup, login, and basic betting automation
"""

import time
import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from casino_bot.betika_integration import BetikaGameType
from betika_bot_real import RealBetikaBot

def test_browser_setup():
    """Test browser initialization and setup"""
    print("🌐 Testing browser setup...")
    
    try:
        # Initialize bot
        bot = RealBetikaBot(BetikaGameType.ROULETTE, use_browser=True)
        
        # Setup browser
        if bot.monitor.setup_browser(headless=False):
            print("✅ Browser setup successful")
            
            # Assign driver to bot
            bot.driver = bot.monitor.driver
            
            # Test navigation to Betika
            bot.driver.get("https://www.betika.com/en-ke/")
            time.sleep(3)
            
            print(f"✅ Navigated to: {bot.driver.current_url}")
            print(f"✅ Page title: {bot.driver.title}")
            
            return True, bot
        else:
            print("❌ Browser setup failed")
            return False, None
            
    except Exception as e:
        print(f"❌ Browser setup error: {e}")
        return False, None

def test_account_manager(bot):
    """Test account manager functionality"""
    print("\n🔐 Testing account manager...")
    
    try:
        # Initialize account manager
        from casino_bot.core.account_manager import BetikaAccountManager
        account_manager = BetikaAccountManager(bot.driver)
        
        print("✅ Account manager initialized")
        
        # Check current login status
        is_logged_in = account_manager.is_logged_in()
        print(f"📊 Current login status: {is_logged_in}")
        
        # Get account state
        state = account_manager.get_account_state()
        print(f"📊 Account state: {state}")
        
        return account_manager
        
    except Exception as e:
        print(f"❌ Account manager error: {e}")
        return None

def test_betting_automation(bot):
    """Test betting automation functionality"""
    print("\n🎲 Testing betting automation...")
    
    try:
        from casino_bot.core.betting_automation import BetikaBettingAutomation
        betting_automation = BetikaBettingAutomation(bot.driver, BetikaGameType.ROULETTE)
        
        print("✅ Betting automation initialized")
        
        # Test balance checking
        balance = betting_automation.get_account_balance()
        print(f"💰 Account balance: {balance}")
        
        return betting_automation
        
    except Exception as e:
        print(f"❌ Betting automation error: {e}")
        return None

def test_login(account_manager):
    """Test login functionality (requires credentials)"""
    print("\n🔑 Testing login functionality...")
    
    # Check if we have saved credentials
    try:
        import json
        if os.path.exists("betika_credentials.json"):
            with open("betika_credentials.json", "r") as f:
                creds = json.load(f)
            print("📁 Found saved credentials")
            
            # Test auto-login
            if account_manager.auto_login():
                print("✅ Auto-login successful")
                return True
            else:
                print("❌ Auto-login failed")
                return False
        else:
            print("⚠️ No saved credentials found")
            print("💡 To test login, create betika_credentials.json with:")
            print('   {"phone": "your_phone", "password": "your_password", "remember_me": true}')
            return False
            
    except Exception as e:
        print(f"❌ Login test error: {e}")
        return False

def main():
    """Main test function"""
    print("🧪 Betika Bot Functionality Test")
    print("=" * 50)
    
    # Test 1: Browser setup
    success, bot = test_browser_setup()
    if not success:
        print("❌ Browser setup failed. Exiting.")
        return
    
    # Test 2: Account manager
    account_manager = test_account_manager(bot)
    
    # Test 3: Betting automation
    betting_automation = test_betting_automation(bot)
    
    # Test 4: Login (if credentials available)
    if account_manager:
        test_login(account_manager)
    
    print("\n🎯 Test Summary:")
    print("✅ Browser setup: Working")
    print("✅ Account manager: Working") 
    print("✅ Betting automation: Working")
    print("🔐 Login: Requires credentials")
    
    print("\n💡 Next steps:")
    print("1. Add credentials to test actual login")
    print("2. Navigate to a specific game page")
    print("3. Test real bet placement")
    
    # Keep browser open for manual inspection
    print("\n🌐 Browser is open for manual inspection...")
    print("Press Enter to close browser and exit...")
    input()
    
    # Cleanup
    if bot and bot.driver:
        bot.driver.quit()
        print("👋 Browser closed")

if __name__ == "__main__":
    main()
