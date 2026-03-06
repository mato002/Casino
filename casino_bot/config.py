"""
Configuration settings for the automated betting system
"""

# Betting Configuration
BASE_STAKE = 10  # Starting stake in KSh
MAX_STAKE = 5000  # Maximum stake limit to prevent infinite doubling
CURRENCY = "KSh"

# Pattern Detection Rules
PATTERN_LENGTH = 2  # Number of consecutive results to check
TRIGGER_RULES = {
    "odd_odd": "even",  # If 2 odds -> bet even
    "even_even": "odd"  # If 2 evens -> bet odd
}

# System Settings
MONITORING_INTERVAL = 5  # Seconds between result checks
MAX_HISTORY_LENGTH = 100  # Maximum results to keep in memory

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FILE = "betting_bot.log"

# API Configuration (placeholder for actual betting platform API)
API_CONFIG = {
    "base_url": "https://api.betting-platform.com",
    "timeout": 30,
    "retry_attempts": 3
}
