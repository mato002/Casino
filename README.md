# 🤖 Automated Pattern Betting Bot

An intelligent automated betting system that uses pattern detection combined with Martingale staking strategy.

## 🎯 Strategy Overview

The bot implements a sophisticated betting strategy based on:

1. **Pattern Detection**: Monitors consecutive game results
2. **Trigger Rules**: 
   - 2 consecutive "odd" results → bet "even"
   - 2 consecutive "even" results → bet "odd"
3. **Martingale Staking**: Double stake after each loss
4. **Auto-Stop**: Stop immediately after a win and reset

## 🏗️ System Architecture

### Core Components

- **Result Collector**: Monitors and stores game results history
- **Pattern Detector**: Identifies betting triggers based on patterns
- **Betting Engine**: Handles automatic bet placement and processing
- **Stake Controller**: Manages Martingale doubling logic
- **Session Manager**: Controls betting cycles and overall state

### File Structure

```
casino_bot/
├── betting_bot.py      # Main orchestrator
├── config.py           # Configuration settings
├── result_collector.py # Result monitoring
├── pattern_detector.py # Pattern detection logic
├── betting_engine.py   # Bet placement & processing
├── stake_controller.py # Martingale staking system
├── session_manager.py  # Session & cycle control
├── logger.py          # Logging system
├── requirements.txt    # Dependencies
└── README.md          # This file
```

## 🚀 Getting Started

### Installation

1. Clone or download the project
2. No external dependencies required (uses Python standard library only)
3. Run the bot:

```bash
# Demo mode with simulated results
python betting_bot.py --demo

# Manual mode for testing
python betting_bot.py --manual

# Default (demo mode)
python betting_bot.py
```

### Manual Mode Testing

In manual mode, you can:
- Enter `odd` or `even` to simulate results
- Type `status` to see current bot status
- Type `quit` to exit

## ⚙️ Configuration

Key settings in `config.py`:

```python
BASE_STAKE = 10          # Starting stake in KSh
MAX_STAKE = 5000         # Maximum stake limit
MONITORING_INTERVAL = 5  # Seconds between result checks
MAX_HISTORY_LENGTH = 100  # Results to keep in memory
```

## 🎮 How It Works

### 1. Monitoring Phase
- Bot watches game results continuously
- Maintains a rolling history of outcomes
- Checks for specific patterns

### 2. Pattern Detection
- Analyzes last 2 consecutive results
- Triggers betting when pattern matches:
  - `odd + odd` → bet `even`
  - `even + even` → bet `odd`

### 3. Betting Cycle
- Places bet with current stake (starts at 10 KSh)
- If loses: double stake and continue
- If wins: stop immediately and reset to 10 KSh

### 4. Session Management
- Tracks multiple betting cycles
- Maintains profit/loss statistics
- Provides real-time status updates

## 📊 Features

- **Real-time Monitoring**: Continuous pattern detection
- **Intelligent Staking**: Automatic Martingale implementation
- **Risk Management**: Maximum stake limits and loss tracking
- **Session Statistics**: Comprehensive performance metrics
- **Flexible Operation**: Demo and manual testing modes
- **Comprehensive Logging**: Detailed activity tracking

## 🛡️ Safety Features

- Maximum stake limits to prevent infinite doubling
- Comprehensive error handling
- Session tracking and statistics
- Clean shutdown procedures

## 🔧 Customization

### Adding New Patterns

Modify `pattern_detector.py`:

```python
self.trigger_rules = {
    (ResultType.ODD, ResultType.ODD): ResultType.EVEN,
    (ResultType.EVEN, ResultType.EVEN): ResultType.ODD,
    # Add your custom patterns here
}
```

### Adjusting Staking Strategy

Modify `stake_controller.py` to implement different staking systems.

## 📈 Example Output

```
🤖 Session Status: BETTING
⏱️  Runtime: 0:05:23
🔄 Cycles completed: 3
📊 Betting Summary: 5 bets, 3 wins, 2 losses, 60.0% win rate, Total P/L: +20 KSh
💰 Current stake: 20 KSh (1 consecutive losses)
🎯 🔥 odd + odd → Bet even (TRIGGER ACTIVE)
```

## 🚨 Important Notes

- This is a demonstration system for educational purposes
- Always test thoroughly with manual mode before using real funds
- The Martingale strategy carries significant risk
- Set appropriate maximum stake limits
- Monitor performance closely

## 📝 License

This project is for educational and demonstration purposes only.
