"""
Casino Bot - Automated Betting System
A Python package for automated pattern-based betting with Martingale staking
"""

__version__ = "1.0.0"
__author__ = "Casino Bot Team"

from .core.betting_bot import BettingBot
from .config import *

__all__ = [
    "BettingBot",
    "BASE_STAKE",
    "MAX_STAKE", 
    "CURRENCY",
    "PATTERN_LENGTH",
    "TRIGGER_RULES",
    "MONITORING_INTERVAL",
    "MAX_HISTORY_LENGTH",
    "LOG_LEVEL",
    "LOG_FILE",
    "API_CONFIG"
]
