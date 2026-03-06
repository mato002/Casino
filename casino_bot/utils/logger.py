"""
Logging and Monitoring Module
Provides comprehensive logging for the betting system
"""

import logging
import os
from datetime import datetime
from typing import Optional
from ..config import LOG_LEVEL, LOG_FILE

class BettingLogger:
    def __init__(self, log_file: str = LOG_FILE, log_level: str = LOG_LEVEL):
        self.log_file = log_file
        self.logger = self._setup_logger(log_level)
        self.session_start = datetime.now()
    
    def _setup_logger(self, log_level: str) -> logging.Logger:
        """Setup logging configuration"""
        logger = logging.getLogger("BettingBot")
        logger.setLevel(getattr(logging, log_level.upper()))
        
        # Clear existing handlers
        logger.handlers.clear()
        
        # File handler
        file_handler = logging.FileHandler(self.log_file)
        file_handler.setLevel(logging.DEBUG)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        return logger
    
    def log_bet_placed(self, stake: int, target: str) -> None:
        """Log when a bet is placed"""
        self.logger.info(f"BET_PLACED: {stake} KSh on {target}")
    
    def log_bet_result(self, stake: int, target: str, result: str, won: bool, profit: int) -> None:
        """Log bet result"""
        status = "WON" if won else "LOST"
        self.logger.info(f"BET_RESULT: {stake} KSh on {target} → {result} ({status}) P/L: {profit:+d} KSh")
    
    def log_pattern_detected(self, pattern: str, action: str) -> None:
        """Log pattern detection"""
        self.logger.info(f"PATTERN: {pattern} → {action}")
    
    def log_session_start(self) -> None:
        """Log session start"""
        self.logger.info(f"SESSION_START: {self.session_start.strftime('%Y-%m-%d %H:%M:%S')}")
    
    def log_session_end(self) -> None:
        """Log session end"""
        session_end = datetime.now()
        duration = session_end - self.session_start
        self.logger.info(f"SESSION_END: {session_end.strftime('%Y-%m-%d %H:%M:%S')} (Duration: {duration})")
    
    def log_error(self, error: str) -> None:
        """Log error"""
        self.logger.error(f"ERROR: {error}")
    
    def log_warning(self, warning: str) -> None:
        """Log warning"""
        self.logger.warning(f"WARNING: {warning}")
    
    def log_info(self, message: str) -> None:
        """Log info message"""
        self.logger.info(message)
    
    def get_log_stats(self) -> dict:
        """Get basic log statistics"""
        if not os.path.exists(self.log_file):
            return {"error": "Log file not found"}
        
        try:
            with open(self.log_file, 'r') as f:
                lines = f.readlines()
            
            return {
                "total_lines": len(lines),
                "file_size": os.path.getsize(self.log_file),
                "last_modified": datetime.fromtimestamp(os.path.getmtime(self.log_file))
            }
        except Exception as e:
            return {"error": str(e)}

# Global logger instance
betting_logger = BettingLogger()
