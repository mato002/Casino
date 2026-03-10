"""
Configuration settings for the automated betting system
"""

# Betting Configuration
BASE_STAKE = 10  # Starting stake in KSh
MAX_STAKE = 1000  # Reduced from 5000 to prevent excessive losses
CURRENCY = "KSh"

# Risk Management
STOP_LOSS = 500  # Stop after losing 50x base stake
TAKE_PROFIT = 200  # Take profit at 20x base stake
MAX_CONSECUTIVE_LOSSES = 4  # Stop after 4 consecutive losses
CONFIDENCE_THRESHOLD = 0.7  # Minimum confidence to place bet

# Pattern Detection Rules
PATTERN_LENGTH = 2  # Number of consecutive results to check
TRIGGER_RULES = {
    "odd_odd": "even",  # If 2 odds -> bet even
    "even_even": "odd"  # If 2 evens -> bet odd
}

# System Settings
MONITORING_INTERVAL = 5  # Seconds between result checks
MAX_HISTORY_LENGTH = 100  # Maximum results to keep in memory
MAX_BETS_PER_HOUR = 15  # Limit bets per hour
MIN_TIME_BETWEEN_BETS = 90  # Minimum seconds between bets
MAX_SESSION_DURATION = 1800  # 30 minutes max session

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FILE = "betting_bot.log"

# API Configuration (placeholder for actual betting platform API)
API_CONFIG = {
    "base_url": "https://api.betting-platform.com",
    "timeout": 30,
    "retry_attempts": 3
}
