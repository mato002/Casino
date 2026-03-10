#!/usr/bin/env python3
"""
Test Mega Roulette Real-Time Monitoring
Demonstrates the bot's ability to monitor live Betika Mega Roulette games
"""

import time
import threading
from casino_bot.betika_real_monitor import BetikaRealMonitor
from casino_bot.betika_integration import BetikaGameType, BetikaGameResult

def result_callback(result: BetikaGameResult):
    """Handle detected results"""
    print(f"🎯 LIVE RESULT DETECTED: {result}")
    print(f"   Number: {result.number}")
    print(f"   Type: {result.result_type.value}")
    print(f"   Time: {result.timestamp}")
    print("-" * 50)

def test_mega_roulette_monitoring():
    """Test real-time monitoring of Mega Roulette"""
    print("🚀 Starting Mega Roulette Real-Time Monitoring Test...")
    print("🎯 This will navigate to Betika and monitor live games")
    print("⚠️  Make sure you have Chrome browser installed")
    print()
    
    # Create monitor for Mega Roulette
    monitor = BetikaRealMonitor(BetikaGameType.MEGA_ROULETTE)
    
    print("📊 Setting up browser...")
    if not monitor.setup_browser(headless=False):  # Show browser for demo
        print("❌ Failed to setup browser")
        return
    
    print("🎮 Starting monitoring...")
    print("🌐 Browser will open and navigate to Betika Mega Roulette")
    print("🤖 Bot will detect results automatically")
    print("⏹️  Press Ctrl+C to stop monitoring")
    print()
    
    try:
        # Start monitoring (this will open Chrome and navigate to Betika)
        success = monitor.start_monitoring(result_callback)
        
        if success:
            print("✅ Monitoring started successfully!")
            print("🔍 Watching for live results...")
            
            # Keep monitoring running
            while monitor.is_monitoring:
                time.sleep(1)
                
        else:
            print("❌ Failed to start monitoring")
            
    except KeyboardInterrupt:
        print("\n⏹️  Stopping monitoring...")
        monitor.stop_monitoring()
        print("✅ Monitoring stopped")
        
    except Exception as e:
        print(f"❌ Error during monitoring: {e}")
        monitor.stop_monitoring()

if __name__ == "__main__":
    test_mega_roulette_monitoring()
