#!/usr/bin/env python3
"""
Real-Time Betting Bot with Live Pattern Analysis
Immediate processing and instant pattern detection
"""

import time
import threading
import random
from datetime import datetime
from casino_bot.core.ultra_fast_betting_bot import UltraFastBettingBot
from casino_bot.controllers.smart_stake_controller import StakingStrategy

class RealTimeBettingBot:
    def __init__(self):
        self.bot = UltraFastBettingBot(StakingStrategy.MODERATE)
        self.running = False
        self.manual_mode = True  # Start in manual mode for real-time input
        
        print("🚀 Real-Time Betting Bot Initialized")
        print("📊 Manual Mode: Enter results manually for instant analysis")
        print("🎯 Commands: number (0-36), 'red', 'black', 'odd', 'even', 'stop'")
    
    def start_real_time(self):
        """Start real-time bot with manual input"""
        self.running = True
        print("\n🎮 REAL-TIME MODE STARTED")
        print("📊 Enter roulette results for instant pattern analysis")
        print("💡 Type 'help' for commands, 'stop' to exit")
        print("-" * 50)
        
        # Start bot in background
        bot_thread = threading.Thread(target=self.bot.start, daemon=True)
        bot_thread.start()
        
        # Real-time input loop
        while self.running:
            try:
                # Get user input instantly
                user_input = input("🎲 Enter result: ").strip().lower()
                
                if not user_input:
                    continue
                
                # Process commands
                if user_input == 'stop':
                    self.stop()
                    break
                elif user_input == 'help':
                    self.show_help()
                    continue
                elif user_input == 'status':
                    self.show_status()
                    continue
                elif user_input == 'patterns':
                    self.show_patterns()
                    continue
                elif user_input == 'auto':
                    self.toggle_auto_mode()
                    continue
                
                # Process result
                self.process_real_time_input(user_input)
                
            except KeyboardInterrupt:
                print("\n⏹️ Stopped by user")
                self.stop()
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                continue
    
    def process_real_time_input(self, user_input):
        """Process real-time user input"""
        try:
            # Parse input
            if user_input.isdigit():
                number = int(user_input)
                if 0 <= number <= 36:
                    self.add_real_time_result(number)
                else:
                    print("❌ Number must be 0-36")
            elif user_input == 'red':
                # Random red number
                red_numbers = [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]
                number = random.choice(red_numbers)
                self.add_real_time_result(number)
            elif user_input == 'black':
                # Random black number
                black_numbers = [2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35]
                number = random.choice(black_numbers)
                self.add_real_time_result(number)
            elif user_input == 'odd':
                # Random odd number
                number = random.choice([1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35])
                self.add_real_time_result(number)
            elif user_input == 'even':
                # Random even number
                number = random.choice([2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36])
                self.add_real_time_result(number)
            elif user_input == 'zero':
                self.add_real_time_result(0)
            else:
                print(f"❌ Unknown input: {user_input}")
                print("💡 Try: 0-36, red, black, odd, even, zero, help, status, patterns, auto, stop")
                
        except Exception as e:
            print(f"❌ Error processing input: {e}")
    
    def add_real_time_result(self, number):
        """Add result in real-time with instant analysis"""
        print(f"\n⚡ PROCESSING RESULT: {number}")
        
        # Get color
        if number == 0:
            color = "GREEN 🟢"
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            color = "RED 🔴"
        else:
            color = "BLACK ⚫"
        
        print(f"🎰 RESULT: {number} ({color}) | Time: {datetime.now().strftime('%H:%M:%S.%f')[:-3]}")
        
        # Add to bot
        self.bot.manual_add_result(number)
        
        # Show instant analysis
        self.show_instant_analysis()
        
        print("-" * 50)
    
    def show_instant_analysis(self):
        """Show instant pattern analysis"""
        try:
            # Get recent results
            recent_results = self.bot.result_collector.get_recent_results(10)
            
            if len(recent_results) < 3:
                print("📊 Building pattern data... (need 3+ results)")
                return
            
            # Get analysis
            analysis = self.bot.pattern_detector.ultra_fast_analyze(recent_results)
            
            # Show patterns detected
            if analysis.get('should_bet'):
                print(f"🎯 PATTERN DETECTED: {analysis.get('pattern', 'unknown').upper()}")
                print(f"📊 Confidence: {analysis.get('confidence', 0):.2f}")
                print(f"🎪 Target: {analysis.get('target', 'unknown').upper()}")
                print(f"💡 Reason: {analysis.get('reason', 'No reason')}")
                
                # Show betting recommendation
                confidence = analysis.get('confidence', 0)
                if confidence >= 0.8:
                    print("💰 RECOMMENDATION: STRONG BET 🚀")
                elif confidence >= 0.65:
                    print("💰 RECOMMENDATION: GOOD BET ✅")
                else:
                    print("⚠️ RECOMMENDATION: WAIT ⏳")
            else:
                print("📊 No strong patterns detected")
                print(f"💡 Reason: {analysis.get('reason', 'Insufficient data')}")
                print("⚠️ RECOMMENDATION: WAIT FOR PATTERNS ⏳")
            
            # Show all patterns found
            all_patterns = analysis.get('all_patterns', [])
            if all_patterns:
                print(f"\n🔍 ALL PATTERNS FOUND ({len(all_patterns)}):")
                for i, pattern in enumerate(all_patterns[:3], 1):
                    print(f"  {i}. {pattern['name']}: {pattern['target']} ({pattern['confidence']:.2f})")
            
            # Show statistics
            self.show_quick_stats()
            
        except Exception as e:
            print(f"❌ Analysis error: {e}")
    
    def show_quick_stats(self):
        """Show quick statistics"""
        try:
            stats = self.bot.session_stats
            stake_stats = self.bot.stake_controller.get_statistics()
            
            print(f"\n📈 QUICK STATS:")
            print(f"  Bets: {stats['total_bets']} | Wins: {stats['wins']} | Losses: {stats['losses']}")
            print(f"  Profit: {stats['total_profit']:+d} KSh")
            print(f"  Strategy: {stake_stats['strategy'].upper()}")
            print(f"  Risk: {stake_stats['risk_assessment']['risk_level']}")
            
        except Exception as e:
            print(f"❌ Stats error: {e}")
    
    def show_help(self):
        """Show help commands"""
        print("\n📖 REAL-TIME BOT COMMANDS:")
        print("  🎲 NUMBER: Enter 0-36 for specific result")
        print("  🔴 RED: Random red number")
        print("  ⚫ BLACK: Random black number")
        print("  🔢 ODD: Random odd number")
        print("  🟢 EVEN: Random even number")
        print("  🟢 ZERO: Number 0")
        print("  📊 STATUS: Show current bot status")
        print("  🔍 PATTERNS: Show detailed pattern analysis")
        print("  🤖 AUTO: Toggle auto-mode")
        print("  ❓ HELP: Show this help")
        print("  ⏹️ STOP: Stop the bot")
        print("\n💡 Examples: 17, red, black, odd, even, zero")
    
    def show_status(self):
        """Show detailed status"""
        try:
            status = self.bot.get_current_status()
            stats = status['session_stats']
            stake_stats = status['stake_controller_status']
            
            print(f"\n📊 BOT STATUS:")
            print(f"  Running: {status['running']}")
            print(f"  Results Processed: {status['results_processed']}")
            print(f"  Session Duration: {status['session_duration']/60:.1f} min")
            print(f"  Strategy: {stake_stats['strategy'].upper()}")
            print(f"  Total Bets: {stats['total_bets']}")
            print(f"  Wins: {stats['wins']} | Losses: {stats['losses']}")
            print(f"  Total Profit: {stats['total_profit']:+d} KSh")
            print(f"  Win Rate: {(stats['wins']/stats['total_bets']*100) if stats['total_bets'] > 0 else 0:.1f}%")
            print(f"  Risk Level: {stake_stats['risk_assessment']['risk_level']}")
            
        except Exception as e:
            print(f"❌ Status error: {e}")
    
    def show_patterns(self):
        """Show detailed pattern analysis"""
        try:
            recent_results = self.bot.result_collector.get_recent_results(20)
            if len(recent_results) < 3:
                print("📊 Need at least 3 results for pattern analysis")
                return
            
            comprehensive = self.bot.pattern_detector.get_comprehensive_analysis()
            
            print(f"\n🔍 COMPREHENSIVE PATTERN ANALYSIS:")
            print(f"  Total Analyzed: {comprehensive['statistics']['total_analyzed']}")
            print(f"  Patterns Detected: {len(comprehensive.get('all_patterns', []))}")
            
            if comprehensive.get('should_bet'):
                print(f"  🎯 BEST PATTERN: {comprehensive['pattern']}")
                print(f"  📊 Confidence: {comprehensive['confidence']:.2f}")
                print(f"  🎪 Target: {comprehensive['target']}")
                print(f"  💡 Reason: {comprehensive['reason']}")
            
            # Show color distribution
            color_dist = comprehensive['statistics']['color_distribution']
            print(f"\n🎨 COLOR DISTRIBUTION:")
            print(f"  Red: {color_dist['red']} | Black: {color_dist['black']} | Green: {color_dist['green']}")
            
            # Show trend
            trend = comprehensive['statistics']['trend_analysis']
            print(f"\n📈 TREND ANALYSIS:")
            print(f"  Trend: {trend['trend']} | Strength: {trend['strength']:.2f}")
            
            # Show volatility
            volatility = comprehensive['statistics']['volatility_index']
            print(f"\n📊 VOLATILITY: {volatility:.2f}")
            
            # Show hot/cold numbers
            hot_numbers = comprehensive['statistics']['hot_numbers']
            cold_numbers = comprehensive['statistics']['cold_numbers']
            if hot_numbers:
                print(f"\n🔥 HOT NUMBERS: {hot_numbers}")
            if cold_numbers:
                print(f"❄️ COLD NUMBERS: {cold_numbers[:5]}")
            
        except Exception as e:
            print(f"❌ Pattern analysis error: {e}")
    
    def toggle_auto_mode(self):
        """Toggle automatic mode"""
        self.manual_mode = not self.manual_mode
        mode = "MANUAL" if self.manual_mode else "AUTOMATIC"
        print(f"🤖 Mode switched to: {mode}")
        
        if not self.manual_mode:
            print("🚀 Auto-mode: Bot will generate results automatically")
            # Start auto-generation thread
            auto_thread = threading.Thread(target=self.auto_generate_results, daemon=True)
            auto_thread.start()
        else:
            print("✋ Auto-mode stopped. Back to manual input.")
    
    def auto_generate_results(self):
        """Generate results automatically"""
        while not self.manual_mode and self.running:
            try:
                # Generate random result
                number = random.randint(0, 36)
                self.add_real_time_result(number)
                time.sleep(2)  # Generate every 2 seconds
            except Exception as e:
                print(f"❌ Auto-generation error: {e}")
                time.sleep(2)
    
    def stop(self):
        """Stop the real-time bot"""
        self.running = False
        self.bot.stop()
        print("\n⏹️ Real-Time Bot Stopped")
        self.bot.print_session_summary()

def main():
    """Main entry point"""
    print("🚀 REAL-TIME BETIKA BOT")
    print("=" * 50)
    
    bot = RealTimeBettingBot()
    bot.start_real_time()

if __name__ == "__main__":
    main()
