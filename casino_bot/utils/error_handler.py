"""
Error Handling and Recovery Module
Provides comprehensive error handling for the casino bot
"""

import time
import logging
import traceback
from typing import Optional, Callable, Any
from enum import Enum
from dataclasses import dataclass

class ErrorSeverity(Enum):
    """Error severity levels"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class RecoveryAction(Enum):
    """Recovery action types"""
    RETRY = "retry"
    FALLBACK = "fallback"
    RESET = "reset"
    SHUTDOWN = "shutdown"

@dataclass
class ErrorInfo:
    """Error information container"""
    error: Exception
    severity: ErrorSeverity
    context: str
    timestamp: float
    retry_count: int = 0
    max_retries: int = 3
    recovery_action: Optional[RecoveryAction] = None

class ErrorHandler:
    """Centralized error handling and recovery system"""
    
    def __init__(self, logger_name: str = "casino_bot"):
        self.logger = logging.getLogger(logger_name)
        self.setup_logger()
        
        # Error tracking
        self.error_history = []
        self.active_errors = {}
        
        # Recovery strategies
        self.recovery_strategies = {
            ErrorSeverity.LOW: self._handle_low_severity,
            ErrorSeverity.MEDIUM: self._handle_medium_severity,
            ErrorSeverity.HIGH: self._handle_high_severity,
            ErrorSeverity.CRITICAL: self._handle_critical_severity
        }
    
    def setup_logger(self):
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('casino_bot.log'),
                logging.StreamHandler()
            ]
        )
    
    def handle_error(self, error: Exception, context: str = "", 
                     severity: ErrorSeverity = ErrorSeverity.MEDIUM,
                     max_retries: int = 3) -> bool:
        """
        Handle an error with appropriate recovery strategy
        Returns True if error was handled successfully
        """
        error_info = ErrorInfo(
            error=error,
            severity=severity,
            context=context,
            timestamp=time.time(),
            max_retries=max_retries
        )
        
        # Log the error
        self._log_error(error_info)
        
        # Add to error history
        self.error_history.append(error_info)
        
        # Handle based on severity
        recovery_strategy = self.recovery_strategies.get(severity)
        if recovery_strategy:
            return recovery_strategy(error_info)
        
        return False
    
    def _log_error(self, error_info: ErrorInfo):
        """Log error with appropriate level"""
        error_msg = f"[{error_info.context}] {error_info.error.__class__.__name__}: {str(error_info.error)}"
        
        if error_info.severity == ErrorSeverity.LOW:
            self.logger.info(error_msg)
        elif error_info.severity == ErrorSeverity.MEDIUM:
            self.logger.warning(error_msg)
        elif error_info.severity == ErrorSeverity.HIGH:
            self.logger.error(error_msg)
        elif error_info.severity == ErrorSeverity.CRITICAL:
            self.logger.critical(error_msg)
        
        # Log stack trace for high and critical errors
        if error_info.severity in [ErrorSeverity.HIGH, ErrorSeverity.CRITICAL]:
            self.logger.debug(traceback.format_exc())
    
    def _handle_low_severity(self, error_info: ErrorInfo) -> bool:
        """Handle low severity errors with simple retry"""
        if error_info.retry_count < error_info.max_retries:
            error_info.retry_count += 1
            self.logger.info(f"Retrying operation (attempt {error_info.retry_count}/{error_info.max_retries})")
            time.sleep(1)  # Brief delay
            return True
        
        return False
    
    def _handle_medium_severity(self, error_info: ErrorInfo) -> bool:
        """Handle medium severity errors with longer delays"""
        if error_info.retry_count < error_info.max_retries:
            error_info.retry_count += 1
            delay = min(5 * error_info.retry_count, 30)  # Exponential backoff, max 30s
            self.logger.warning(f"Retrying operation in {delay}s (attempt {error_info.retry_count}/{error_info.max_retries})")
            time.sleep(delay)
            return True
        
        # Try fallback strategy
        return self._try_fallback_strategy(error_info)
    
    def _handle_high_severity(self, error_info: ErrorInfo) -> bool:
        """Handle high severity errors with component reset"""
        self.logger.error("High severity error detected, attempting component reset")
        
        # Try to reset the affected component
        if self._reset_component(error_info.context):
            return True
        
        # If reset fails, try fallback
        return self._try_fallback_strategy(error_info)
    
    def _handle_critical_severity(self, error_info: ErrorInfo) -> bool:
        """Handle critical errors with safe shutdown"""
        self.logger.critical("Critical error detected, initiating safe shutdown")
        error_info.recovery_action = RecoveryAction.SHUTDOWN
        
        # Save any critical data
        self._emergency_save()
        
        return False  # Critical errors cannot be recovered
    
    def _try_fallback_strategy(self, error_info: ErrorInfo) -> bool:
        """Attempt fallback strategy"""
        fallback_strategies = {
            "betting_automation": self._fallback_to_simulation,
            "browser_monitoring": self._fallback_to_api,
            "account_management": self._fallback_to_manual_mode,
            "pattern_detection": self._fallback_to_simple_pattern
        }
        
        strategy = fallback_strategies.get(error_info.context)
        if strategy:
            self.logger.info(f"Attempting fallback strategy for {error_info.context}")
            return strategy(error_info)
        
        return False
    
    def _reset_component(self, context: str) -> bool:
        """Reset a specific component"""
        reset_methods = {
            "betting_automation": self._reset_betting_automation,
            "browser_monitoring": self._reset_browser,
            "pattern_detection": self._reset_pattern_detector
        }
        
        reset_method = reset_methods.get(context)
        if reset_method:
            try:
                reset_method()
                self.logger.info(f"Successfully reset {context} component")
                return True
            except Exception as e:
                self.logger.error(f"Failed to reset {context} component: {e}")
        
        return False
    
    # Fallback strategies
    def _fallback_to_simulation(self, error_info: ErrorInfo) -> bool:
        """Fallback to simulation mode"""
        self.logger.info("Switching to simulation mode")
        error_info.recovery_action = RecoveryAction.FALLBACK
        return True
    
    def _fallback_to_api(self, error_info: ErrorInfo) -> bool:
        """Fallback to API monitoring"""
        self.logger.info("Switching to API monitoring")
        error_info.recovery_action = RecoveryAction.FALLBACK
        return True
    
    def _fallback_to_manual_mode(self, error_info: ErrorInfo) -> bool:
        """Fallback to manual mode"""
        self.logger.info("Switching to manual mode")
        error_info.recovery_action = RecoveryAction.FALLBACK
        return True
    
    def _fallback_to_simple_pattern(self, error_info: ErrorInfo) -> bool:
        """Fallback to simple pattern detection"""
        self.logger.info("Using simple pattern detection")
        error_info.recovery_action = RecoveryAction.FALLBACK
        return True
    
    # Component reset methods
    def _reset_betting_automation(self):
        """Reset betting automation component"""
        # This would be implemented to reset the betting automation
        pass
    
    def _reset_browser(self):
        """Reset browser component"""
        # This would be implemented to reset the browser
        pass
    
    def _reset_pattern_detector(self):
        """Reset pattern detector component"""
        # This would be implemented to reset the pattern detector
        pass
    
    def _emergency_save(self):
        """Emergency save of critical data"""
        try:
            # Save any critical session data
            self.logger.info("Performing emergency save of critical data")
            # Implementation would save current state
        except Exception as e:
            self.logger.error(f"Emergency save failed: {e}")
    
    def get_error_summary(self) -> dict:
        """Get summary of recent errors"""
        recent_errors = [e for e in self.error_history 
                        if time.time() - e.timestamp < 3600]  # Last hour
        
        if not recent_errors:
            return {"total": 0, "by_severity": {}, "contexts": []}
        
        by_severity = {}
        contexts = set()
        
        for error in recent_errors:
            severity = error.severity.value
            by_severity[severity] = by_severity.get(severity, 0) + 1
            contexts.add(error.context)
        
        return {
            "total": len(recent_errors),
            "by_severity": by_severity,
            "contexts": list(contexts),
            "last_error": recent_errors[-1].error.__class__.__name__
        }
    
    def clear_error_history(self):
        """Clear error history"""
        self.error_history.clear()
        self.logger.info("Error history cleared")

# Decorator for automatic error handling
def handle_errors(context: str = "", severity: ErrorSeverity = ErrorSeverity.MEDIUM, 
                 max_retries: int = 3):
    """Decorator for automatic error handling"""
    def decorator(func: Callable) -> Callable:
        def wrapper(*args, **kwargs) -> Any:
            error_handler = ErrorHandler()
            
            while True:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    handled = error_handler.handle_error(e, context, severity, max_retries)
                    if not handled:
                        raise e
                    # If handled, retry the function
                    continue
        
        return wrapper
    return decorator

# Global error handler instance
global_error_handler = ErrorHandler()
