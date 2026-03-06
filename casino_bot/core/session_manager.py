"""
Session Manager Module
Controls betting cycles and session state
"""

from enum import Enum
from typing import Optional
from ..utils.result_collector import ResultCollector, ResultType
from ..detectors.pattern_detector import PatternDetector
from .betting_engine import BettingEngine
from ..controllers.stake_controller import StakeController

class SessionState(Enum):
    MONITORING = "monitoring"  # Watching for patterns
    BETTING = "betting"        # Active betting cycle
    WAITING = "waiting"        # Waiting for next trigger after win

class SessionManager:
    def __init__(self, result_collector: ResultCollector, pattern_detector: PatternDetector,
                 betting_engine: BettingEngine, stake_controller: StakeController):
        self.result_collector = result_collector
        self.pattern_detector = pattern_detector
        self.betting_engine = betting_engine
        self.stake_controller = stake_controller
        self.current_state = SessionState.MONITORING
        self.cycle_count = 0
        self.session_start_time = None
        from datetime import datetime
        self.session_start_time = datetime.now()
    
    def update_session_state(self) -> None:
        """Update session state based on current conditions"""
        if self.current_state == SessionState.MONITORING:
            self._handle_monitoring_state()
        elif self.current_state == SessionState.BETTING:
            self._handle_betting_state()
        elif self.current_state == SessionState.WAITING:
            self._handle_waiting_state()
    
    def _handle_monitoring_state(self) -> None:
        """Handle monitoring state - looking for patterns"""
        should_bet, bet_target = self.pattern_detector.get_betting_decision()
        
        if should_bet and bet_target:
            # Pattern detected, transition to betting
            self.betting_engine.place_bet(bet_target)
            self.current_state = SessionState.BETTING
            self.cycle_count += 1
            print(f"🔄 Cycle #{self.cycle_count} started - Pattern detected!")
    
    def _handle_betting_state(self) -> None:
        """Handle betting state - waiting for bet resolution"""
        # This state is handled when processing game results
        # Transition happens in process_new_result method
        pass
    
    def _handle_waiting_state(self) -> None:
        """Handle waiting state - after a win, waiting for new trigger"""
        should_bet, bet_target = self.pattern_detector.get_betting_decision()
        
        if should_bet and bet_target:
            # New pattern detected, start new betting cycle
            self.betting_engine.place_bet(bet_target)
            self.current_state = SessionState.BETTING
            self.cycle_count += 1
            print(f"🔄 Cycle #{self.cycle_count} started - New pattern after win!")
    
    def process_new_result(self, result_type: ResultType) -> None:
        """Process a new game result and update session accordingly"""
        # Add result to history
        self.result_collector.add_result(result_type)
        
        # Process any active bet
        bet_result = self.betting_engine.process_result(result_type)
        
        # Update session state based on bet result
        if bet_result:
            if bet_result.won:
                # Win - go back to monitoring/waiting
                self.current_state = SessionState.WAITING
                print("✅ Betting cycle completed successfully!")
            else:
                # Loss - stay in betting state for next round
                self.current_state = SessionState.BETTING
                print("🔄 Continuing betting cycle after loss...")
        else:
            # No active bet, check if we should start betting
            if self.current_state == SessionState.WAITING:
                self.current_state = SessionState.MONITORING
            self.update_session_state()
    
    def get_session_status(self) -> str:
        """Get current session status information"""
        from datetime import datetime
        runtime = datetime.now() - self.session_start_time
        
        status_lines = [
            f"🤖 Session Status: {self.current_state.value.upper()}",
            f"⏱️  Runtime: {str(runtime).split('.')[0]}",
            f"🔄 Cycles completed: {self.cycle_count}",
            f"📊 {self.betting_engine.get_bet_summary()}",
            f"💰 {self.stake_controller.get_stake_status()}",
            f"🎯 {self.pattern_detector.get_current_pattern()}"
        ]
        
        return "\n".join(status_lines)
    
    def reset_session(self) -> None:
        """Reset the entire session"""
        self.current_state = SessionState.MONITORING
        self.cycle_count = 0
        self.result_collector.clear_history()
        self.stake_controller.reset_stake()
        from datetime import datetime
        self.session_start_time = datetime.now()
        print("🔄 Session reset complete")
    
    def is_session_active(self) -> bool:
        """Check if session is currently active"""
        return True  # Session is always active unless manually stopped
    
    def get_cycle_info(self) -> str:
        """Get information about current betting cycle"""
        if self.current_state == SessionState.BETTING:
            active_bet_info = self.betting_engine.get_active_bet_info()
            risk_level = self.stake_controller.get_risk_level()
            return f"🎲 Active Cycle - {active_bet_info} - Risk: {risk_level}"
        else:
            return f"⏸️ No active cycle - {self.current_state.value.upper()}"
