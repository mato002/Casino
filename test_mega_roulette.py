"""
Test Mega Roulette Monitoring
Quick test to verify the bot can connect to Mega Roulette
"""

import time
from casino_bot.betika_integration import BetikaGameType, BetikaResultType, BetikaGameResult
from casino_bot.betika_real_monitor import BetikaRealMonitor

def test_result_callback(result: BetikaGameResult):
    """Handle test results"""
    print(f"🎯 CAPTURED: {result}")
    print(f"   Game: {result.game_type.value}")
    print(f"   Number: {result.number}")
    print(f"   Color: {result.result_type.value}")
    print(f"   Time: {result.timestamp}")
    print("-" * 50)

def main():
    """Test Mega Roulette monitoring"""
    print("🎲 Testing Mega Roulette Monitoring")
    print("=" * 60)
    
    # Create monitor for Mega Roulette
    monitor = BetikaRealMonitor(BetikaGameType.MEGA_ROULETTE)
    
    print("🔍 Setting up browser...")
    if not monitor.setup_browser(headless=False):  # Show browser for testing
        print("❌ Failed to setup browser")
        return
    
    print("✅ Browser setup successful")
    print("🎯 Starting Mega Roulette monitoring...")
    print("⚠️  Make sure you're logged into Betika!")
    print("⏳ Monitoring for 60 seconds...")
    print("=" * 60)
    
    # Start monitoring with timeout
    import threading
    
    def stop_after_timeout():
        time.sleep(60)  # Run for 60 seconds
        print("⏹️  Test timeout reached, stopping...")
        monitor.stop_monitoring()
    
    # Start timeout thread
    timeout_thread = threading.Thread(target=stop_after_timeout)
    timeout_thread.daemon = True
    timeout_thread.start()
    
    # Start monitoring
    success = monitor.start_monitoring(test_result_callback)
    
    if success:
        print("✅ Monitoring completed successfully")
    else:
        print("❌ Monitoring failed")
    
    print("👋 Test completed")

if __name__ == "__main__":
    main()
