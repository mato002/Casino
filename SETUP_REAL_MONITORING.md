# Real Betika Monitoring Setup Guide

This guide explains how to set up your casino bot to monitor real Betika games instead of using simulated results.

## 🔧 Prerequisites

### 1. Install Required Dependencies
```bash
pip install -r requirements.txt
```

### 2. Install Chrome Browser
- Download and install Google Chrome
- The bot uses Selenium WebDriver to control Chrome

### 3. Install ChromeDriver (Automatic)
The bot will automatically download the correct ChromeDriver version using `webdriver-manager`.

## 🚀 Quick Start

### Method 1: Real Monitoring with Browser
```bash
# Monitor real roulette games
python betika_bot_real.py roulette

# Monitor real aviator games  
python betika_bot_real.py aviator

# Use API monitoring (if available)
python betika_bot_real.py roulette api
```

### Method 2: Web Interface with Real Monitoring
```bash
# Start web interface with real monitoring
python web_interface_real.py
```

## 📱 How It Works

### Browser-Based Monitoring
1. **Automated Browser Control**: The bot opens Chrome and navigates to Betika
2. **Real-time Result Capture**: Monitors the live game interface
3. **Pattern Detection**: Analyzes real game results
4. **Automated Betting**: Places bets based on detected patterns

### API-Based Monitoring (Alternative)
1. **Direct API Calls**: Calls Betika's API endpoints (if available)
2. **Faster Processing**: No browser overhead
3. **Lower Resource Usage**: More efficient than browser monitoring

## ⚙️ Configuration

### Browser Settings
Edit `casino_bot/betika_real_monitor.py`:

```python
# Headless mode (no visible browser)
headless=True

# Monitoring intervals
check_interval=2  # seconds for roulette
check_interval=1  # seconds for aviator
```

### Game URLs
Update the URLs in `BetikaRealMonitor` class:
```python
self.game_urls = {
    BetikaGameType.ROULETTE: "https://www.betika.com/en-ke/casino/live-casino/roulette",
    BetikaGameType.AVIATOR: "https://www.betika.com/en-ke/casino/aviator",
}
```

## 🔍 Monitoring Features

### Roulette Monitoring
- **Live Number Detection**: Captures each spin result
- **Color Recognition**: Identifies red/black/green results
- **Pattern Analysis**: Tracks streaks and patterns
- **Hot/Cold Numbers**: Monitors number frequency

### Aviator Monitoring  
- **Multiplier Tracking**: Captures crash multipliers
- **Trend Analysis**: Identifies high/low crash patterns
- **Timing Detection**: Monitors round intervals

## 🎯 Betting Integration

### Pattern-Based Betting
The bot uses the same pattern detection algorithms as the simulation version:
- **Color Streaks**: Bet on opposite color after streaks
- **Odd/Even Patterns**: Track number parity
- **Dozen/Column Patterns**: Monitor sector patterns
- **Hot/Cold Numbers**: Bet on frequent/infrequent numbers

### Real-Time Decisions
- **Instant Analysis**: Processes results immediately
- **Quick Betting**: Places bets before next round
- **Risk Management**: Applies Martingale staking strategy

## 🛡️ Safety & Legality

### Important Notes
⚠️ **DISCLAIMER**: This bot is for educational purposes only. Using automated betting tools may violate Betika's terms of service.

### Best Practices
1. **Start Small**: Use minimum stakes initially
2. **Monitor Closely**: Watch the bot's performance
3. **Set Limits**: Configure daily loss limits
4. **Stay Legal**: Ensure compliance with local gambling laws

## 🔧 Troubleshooting

### Common Issues

#### 1. "Failed to load game"
- **Cause**: Betika changed their website structure
- **Fix**: Update CSS selectors in `betika_real_monitor.py`

#### 2. "Browser setup failed"
- **Cause**: Chrome or ChromeDriver not installed
- **Fix**: Install Chrome and run `pip install webdriver-manager`

#### 3. "Element not found"
- **Cause**: Website elements have changed
- **Fix**: Inspect Betika's website and update selectors

#### 4. "Connection timeout"
- **Cause**: Slow internet or Betika servers
- **Fix**: Increase timeout values or check connection

### Debug Mode
Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Manual Testing
Test individual components:
```python
from casino_bot.betika_real_monitor import BetikaRealMonitor
monitor = BetikaRealMonitor(BetikaGameType.ROULETTE)
monitor.setup_browser(headless=False)
```

## 📊 Performance Monitoring

### Key Metrics
- **Real Results Count**: Number of actual game results captured
- **Bet Success Rate**: Percentage of winning bets
- **Profit/Loss**: Financial performance
- **Pattern Accuracy**: How well patterns predict outcomes

### Optimization Tips
1. **Reduce Check Intervals**: Faster monitoring but more resource usage
2. **Use Headless Mode**: Better performance, no visual feedback
3. **API Monitoring**: Faster if Betika provides APIs
4. **Caching**: Store recent results to reduce processing

## 🔄 Fallback Mode

If real monitoring fails, the bot automatically falls back to simulation mode:
- **Continuous Operation**: Never stops working
- **Pattern Testing**: Test strategies without risk
- **Development**: Safe environment for testing

## 📱 Mobile Integration

### Android App
The Android APK can connect to the real monitoring bot:
1. **Update Server URL**: Point to your computer's IP
2. **Start Real Bot**: Run `python betika_bot_real.py`
3. **Launch APK**: Monitor real games on mobile

### Remote Monitoring
Access your bot from anywhere:
1. **Deploy to Server**: Host the bot on a cloud server
2. **Remote Access**: Monitor via web interface
3. **Mobile Alerts**: Receive notifications on bets

## 🚀 Advanced Features

### Custom Patterns
Add your own pattern detection algorithms:
```python
def _custom_pattern(self) -> tuple[bool, Optional[BetikaResultType]]:
    # Your custom logic here
    return False, None
```

### Multiple Game Monitoring
Monitor several games simultaneously:
```python
monitors = [
    BetikaRealMonitor(BetikaGameType.ROULETTE),
    BetikaRealMonitor(BetikaGameType.AVIATOR)
]
```

### Data Export
Export results for analysis:
```python
import pandas as pd
df = pd.DataFrame([vars(r) for r in results])
df.to_csv('betika_results.csv', index=False)
```

## 📞 Support

### Getting Help
1. **Check Logs**: Review error messages
2. **Update Dependencies**: Ensure latest versions
3. **Test Components**: Run individual modules
4. **Community**: Join gambling bot communities

### Contributing
- **Report Issues**: Submit bug reports
- **Feature Requests**: Suggest improvements
- **Code Contributions**: Submit pull requests

---

**Remember**: Gambling involves risk. Never bet more than you can afford to lose.
