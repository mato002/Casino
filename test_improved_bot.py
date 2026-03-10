#!/usr/bin/env python3
"""
Test script for the improved betting bot
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from casino_bot.core.improved_betting_bot import ImprovedBettingBot
from casino_bot.controllers.smart_stake_controller import StakingStrategy

def test_improved_bot():
    """Test the improved betting bot"""
    print("🧪 Testing Improved Betting Bot")
    print("="*50)
    
    # Test different strategies
    strategies = [
        StakingStrategy.CONSERVATIVE,
        StakingStrategy.MODERATE,
        StakingStrategy.FIBONACCI
    ]
    
    for strategy in strategies:
        print(f"\n🎯 Testing {strategy.value.upper()} strategy:")
        print("-" * 30)
        
        # Create bot with strategy
        bot = ImprovedBettingBot(strategy)
        
        # Simulate some results
        test_results = [23, 11, 5, 17, 8, 32, 0, 15, 29, 4]
        
        for i, result in enumerate(test_results):
            print(f"\n🎲 Result {i+1}: {result}")
            bot.manual_add_result(result)
            
            # Print current status
            status = bot.get_current_status()
            risk = status['risk_assessment']
            print(f"📊 Risk Level: {risk['risk_level']}")
            print(f"💰 Session P/L: {status['session_stats']['total_profit']:+d}")
            
            # Check if bot should stop
            if risk['risk_level'] == 'CRITICAL':
                print("🛑 Critical risk reached, stopping test")
                break
        
        # Print summary for this strategy
        bot.print_session_summary()
        print("\n" + "="*50)
    
    print("🏁 Testing completed!")

def compare_strategies():
    """Compare different staking strategies"""
    print("\n📊 COMPARING STAKING STRATEGIES")
    print("="*50)
    
    strategies = [
        StakingStrategy.CONSERVATIVE,
        StakingStrategy.MODERATE,
        StakingStrategy.AGGRESSIVE,
        StakingStrategy.FIBONACCI,
        StakingStrategy.D_ALEMBERT,
        StakingStrategy.PAROLI
    ]
    
    # Same test results for all strategies
    test_results = [23, 11, 5, 17, 8, 32, 0, 15, 29, 4, 12, 19, 25, 7, 30]
    
    results_summary = {}
    
    for strategy in strategies:
        print(f"\n🎯 Testing {strategy.value.upper()}...")
        bot = ImprovedBettingBot(strategy)
        
        for result in test_results:
            bot.manual_add_result(result)
            
            # Stop if risk is critical
            status = bot.get_current_status()
            if status['risk_assessment']['risk_level'] == 'CRITICAL':
                break
        
        # Store results
        stats = bot.session_stats
        results_summary[strategy.value] = {
            'total_bets': stats['total_bets'],
            'wins': stats['wins'],
            'losses': stats['losses'],
            'profit': stats['total_profit'],
            'win_rate': (stats['wins'] / stats['total_bets'] * 100) if stats['total_bets'] > 0 else 0,
            'max_consecutive_losses': bot.stake_controller.max_consecutive_losses
        }
    
    # Print comparison table
    print("\n📈 STRATEGY COMPARISON TABLE")
    print("-" * 80)
    print(f"{'Strategy':<15} {'Bets':<6} {'Wins':<6} {'Losses':<7} {'Win Rate':<10} {'Profit':<8} {'Max Loss':<8}")
    print("-" * 80)
    
    for strategy, data in results_summary.items():
        print(f"{strategy:<15} {data['total_bets']:<6} {data['wins']:<6} {data['losses']:<7} "
              f"{data['win_rate']:<9.1f}% {data['profit']:<+8} {data['max_consecutive_losses']:<8}")
    
    # Find best strategy
    best_strategy = max(results_summary.items(), key=lambda x: x[1]['profit'])
    print(f"\n🏆 Best performing strategy: {best_strategy[0].upper()}")
    print(f"💰 Profit: {best_strategy[1]['profit']:+d}")
    print(f"📈 Win Rate: {best_strategy[1]['win_rate']:.1f}%")

if __name__ == "__main__":
    test_improved_bot()
    compare_strategies()
