# 🎰 Betika Roulette Live Bot Guide

## 🚀 Quick Start

### **Demo Mode (Testing)**
```bash
python betika_bot.py roulette demo
```

### **Manual Mode (Enter Results Live)**
```bash
python betika_bot.py roulette manual
```

## 🎯 Advanced Pattern Detection

The bot analyzes **8 different patterns** for live roulette:

### 1. **Color Streaks** 🟥⬛
- Detects 3+ consecutive red or black
- Bets on opposite color

### 2. **Odd/Even Streaks** 🔢
- Detects 3+ consecutive odd or even
- Bets on opposite parity

### 3. **Dozen Patterns** 📊
- Tracks missing dozens (1-12, 13-24, 25-36)
- Bets on dozen not appearing in last 6 spins

### 4. **Column Patterns** 📋
- Tracks missing columns (vertical lines)
- Bets on column not appearing in last 6 spins

### 5. **Hot Numbers** 🔥
- Identifies numbers appearing 3+ times in 20 spins
- Bets on the hot number's color

### 6. **Zero Frequency** ⭕
- Tracks when zero hasn't appeared in 25+ spins
- Bets on zero (high risk, high reward)

### 7. **Sector Patterns** 🎯
- Analyzes wheel sectors (groups of numbers)
- Bets on missing sector

### 8. **Alternating Patterns** 🔄
- Detects perfect red/black alternation
- Bets on pattern break

## 📱 Manual Mode Commands

### **Basic Colors:**
- `red` - Red numbers
- `black` - Black numbers

### **Number Properties:**
- `odd` - Odd numbers
- `even` - Even numbers
- `low` - Numbers 1-18
- `high` - Numbers 19-36

### **Groups:**
- `dozen1` - Numbers 1-12
- `dozen2` - Numbers 13-24
- `dozen3` - Numbers 25-36
- `col1` - Column 1 (1,4,7,10,13,16,19,22,25,28,31,34)
- `col2` - Column 2 (2,5,8,11,14,17,20,23,26,29,32,35)
- `col3` - Column 3 (3,6,9,12,15,18,21,24,27,30,33,36)

### **Special:**
- `zero` - The number 0
- **Or enter actual numbers 0-36**

### **Control:**
- `status` - Show current statistics
- `quit` - Exit manual mode

## 🎲 Example Manual Session

```bash
🎮 Running in manual mode...
📝 Manual Mode - Enter roulette results manually
Commands: 'red', 'black', 'odd', 'even', 'low', 'high'
         'dozen1', 'dozen2', 'dozen3', 'col1', 'col2', 'col3'
         'zero', 'status', 'quit'
         Or enter actual number (0-36)
----------------------------------------

Enter result: 14
📝 Manual result added: roulette: 14 (red)

Enter result: red
📝 Manual result added: roulette: red (red)

Enter result: 0
📝 Manual result added: roulette: 0 (zero)

Enter result: status
🤖 Betika roulette Bot Status
⏱️  Runtime: 0:02:15
📊 Session Stats: 3 bets, 2 wins, 1 losses
💰 Total P/L: +10 KSh
💰 Current stake: 10 KSh (No losses)
📈 Recent results:
   • roulette: 14 (red)
   • roulette: red (red)
   • roulette: 0 (zero)
```

## 🎯 Betting Strategy

### **Conservative Approach:**
- Focus on color streaks (most reliable)
- Use dozen/column patterns
- Avoid zero betting (high risk)

### **Aggressive Approach:**
- Include hot number tracking
- Bet on zero frequency
- Use sector patterns

### **Recommended Settings:**
- **Base Stake:** 10 KSh
- **Max Stake:** 500 KSh  
- **Monitoring:** 5 seconds between spins

## ⚠️ Risk Management

### **Martingale Protection:**
- Automatic stake doubling after losses
- Maximum stake limit prevents infinite doubling
- Reset to base stake after wins

### **Pattern Validation:**
- Requires minimum history before betting
- Multiple pattern confirmation
- Real-time risk assessment

## 🔧 Configuration

Edit `casino_bot/config.py` to customize:
- Base stake amounts
- Maximum stake limits
- Monitoring intervals
- Pattern sensitivity

## 📊 Live Integration

For **real Betika integration**, replace the simulation in:
```python
def _get_new_result(self) -> Optional[BetikaGameResult]:
    # TODO: Integrate with Betika Live API
    # Current: Simulated results
    return self.pattern_detector.simulate_result()
```

## 🎮 Pro Tips

1. **Start with manual mode** to understand patterns
2. **Monitor hot numbers** before placing bets
3. **Watch for zero frequency** (25+ spins without zero)
4. **Track dozen/column gaps** (6+ spins missing)
5. **Use color streaks** as primary indicator
6. **Set strict loss limits** per session
7. **Take breaks** after consecutive losses

## 📈 Success Metrics

- **Win Rate:** Target 45-55% (house edge applies)
- **Session Duration:** 30-60 minutes max
- **Profit Goal:** 2-3x base stake per session
- **Loss Limit:** 10x base stake per session

Good luck! 🍀
