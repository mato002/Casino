"""
Account State Management Module
Manages comprehensive account state, betting history, and session data
"""

import time
import json
import os
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict, field
from datetime import datetime, timedelta
from enum import Enum

from .betting_automation import BetPlacement
from .account_manager import AccountState

class SessionStatus(Enum):
    """Session status enumeration"""
    INACTIVE = "inactive"
    ACTIVE = "active"
    PAUSED = "paused"
    ERROR = "error"

class BetStatus(Enum):
    """Bet status enumeration"""
    PENDING = "pending"
    PLACED = "placed"
    WON = "won"
    LOST = "lost"
    CANCELLED = "cancelled"
    ERROR = "error"

@dataclass
class BettingSession:
    """Represents a complete betting session"""
    session_id: str
    start_time: float
    end_time: Optional[float] = None
    game_type: str = "roulette"
    status: SessionStatus = SessionStatus.ACTIVE
    initial_balance: Optional[float] = None
    final_balance: Optional[float] = None
    total_bets: int = 0
    winning_bets: int = 0
    losing_bets: int = 0
    total_staked: float = 0.0
    total_won: float = 0.0
    net_profit: float = 0.0
    max_consecutive_losses: int = 0
    bets: List[Dict[str, Any]] = field(default_factory=list)

@dataclass
class AccountMetrics:
    """Account performance metrics"""
    total_sessions: int = 0
    total_bets: int = 0
    total_won: int = 0
    total_lost: int = 0
    total_profit: float = 0.0
    total_staked: float = 0.0
    win_rate: float = 0.0
    average_bet_size: float = 0.0
    biggest_win: float = 0.0
    biggest_loss: float = 0.0
    longest_winning_streak: int = 0
    longest_losing_streak: int = 0
    current_streak: int = 0
    streak_type: str = "none"  # "winning" or "losing"

class AccountStateManager:
    """Manages comprehensive account state and metrics"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        self.ensure_data_directory()
        
        # Current session
        self.current_session: Optional[BettingSession] = None
        
        # Historical data
        self.session_history: List[BettingSession] = []
        self.account_metrics = AccountMetrics()
        
        # Account state
        self.account_state: AccountState = AccountState()
        
        # File paths
        self.sessions_file = os.path.join(data_dir, "sessions.json")
        self.metrics_file = os.path.join(data_dir, "metrics.json")
        self.state_file = os.path.join(data_dir, "account_state.json")
        
        # Load existing data
        self.load_all_data()
    
    def ensure_data_directory(self):
        """Ensure data directory exists"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
    
    def start_new_session(self, game_type: str = "roulette", initial_balance: float = None) -> str:
        """Start a new betting session"""
        session_id = f"session_{int(time.time())}"
        
        self.current_session = BettingSession(
            session_id=session_id,
            start_time=time.time(),
            game_type=game_type,
            initial_balance=initial_balance,
            status=SessionStatus.ACTIVE
        )
        
        print(f"🎮 Started new session: {session_id}")
        self.save_sessions()
        return session_id
    
    def end_current_session(self, final_balance: float = None) -> Optional[BettingSession]:
        """End the current session and calculate final metrics"""
        if not self.current_session:
            print("⚠️ No active session to end")
            return None
        
        self.current_session.end_time = time.time()
        self.current_session.final_balance = final_balance
        self.current_session.status = SessionStatus.INACTIVE
        
        # Calculate session duration
        duration = self.current_session.end_time - self.current_session.start_time
        print(f"⏹️ Session ended. Duration: {duration/60:.1f} minutes")
        
        # Add to history
        self.session_history.append(self.current_session)
        
        # Update overall metrics
        self.update_account_metrics()
        
        # Save data
        self.save_all_data()
        
        completed_session = self.current_session
        self.current_session = None
        
        return completed_session
    
    def add_bet_to_session(self, bet_placement: BetPlacement, result: BetStatus = BetStatus.PENDING, 
                          profit: float = 0.0, actual_result: str = None):
        """Add a bet to the current session"""
        if not self.current_session:
            print("⚠️ No active session to add bet to")
            return
        
        bet_data = {
            'bet_id': bet_placement.bet_id,
            'timestamp': bet_placement.timestamp,
            'stake': bet_placement.stake,
            'target': bet_placement.target,
            'game_type': bet_placement.game_type.value,
            'status': result.value,
            'profit': profit,
            'actual_result': actual_result
        }
        
        self.current_session.bets.append(bet_data)
        self.current_session.total_bets += 1
        self.current_session.total_staked += bet_placement.stake
        
        # Update session metrics based on result
        if result == BetStatus.WON:
            self.current_session.winning_bets += 1
            self.current_session.total_won += (bet_placement.stake + profit)
            self.current_session.net_profit += profit
        elif result == BetStatus.LOST:
            self.current_session.losing_bets += 1
            self.current_session.net_profit -= bet_placement.stake
        
        # Update consecutive losses tracking
        self._update_consecutive_metrics(result)
        
        print(f"📊 Bet added to session: {bet_placement.target} - {result.value}")
        self.save_sessions()
    
    def _update_consecutive_metrics(self, result: BetStatus):
        """Update consecutive loss and streak metrics"""
        if not self.current_session:
            return
        
        if result == BetStatus.LOST:
            # Track consecutive losses
            current_consecutive = len([b for b in self.current_session.bets[-5:] 
                                    if b.get('status') == BetStatus.LOST.value])
            self.current_session.max_consecutive_losses = max(
                self.current_session.max_consecutive_losses, 
                current_consecutive
            )
    
    def update_bet_result(self, bet_id: str, result: BetStatus, profit: float = 0.0, 
                         actual_result: str = None):
        """Update the result of an existing bet"""
        if not self.current_session:
            return
        
        for bet in self.current_session.bets:
            if bet.get('bet_id') == bet_id:
                old_status = BetStatus(bet.get('status', BetStatus.PENDING.value))
                
                # Update bet data
                bet['status'] = result.value
                bet['profit'] = profit
                bet['actual_result'] = actual_result
                
                # Update session totals (adjust for previous status)
                if old_status == BetStatus.PENDING:
                    self.current_session.total_bets += 1
                    self.current_session.total_staked += bet.get('stake', 0)
                
                if old_status != BetStatus.WON and result == BetStatus.WON:
                    self.current_session.winning_bets += 1
                    self.current_session.total_won += (bet.get('stake', 0) + profit)
                    self.current_session.net_profit += profit
                elif old_status != BetStatus.LOST and result == BetStatus.LOST:
                    self.current_session.losing_bets += 1
                    self.current_session.net_profit -= bet.get('stake', 0)
                elif old_status == BetStatus.WON and result != BetStatus.WON:
                    self.current_session.winning_bets -= 1
                    self.current_session.total_won -= (bet.get('stake', 0) + profit)
                    self.current_session.net_profit -= profit
                elif old_status == BetStatus.LOST and result != BetStatus.LOST:
                    self.current_session.losing_bets -= 1
                    self.current_session.net_profit += bet.get('stake', 0)
                
                self._update_consecutive_metrics(result)
                print(f"📊 Bet result updated: {bet_id} -> {result.value}")
                self.save_sessions()
                break
    
    def get_current_session_info(self) -> Optional[Dict[str, Any]]:
        """Get information about the current session"""
        if not self.current_session:
            return None
        
        duration = time.time() - self.current_session.start_time
        win_rate = (self.current_session.winning_bets / self.current_session.total_bets * 100) if self.current_session.total_bets > 0 else 0
        
        return {
            'session_id': self.current_session.session_id,
            'duration_minutes': duration / 60,
            'game_type': self.current_session.game_type,
            'total_bets': self.current_session.total_bets,
            'winning_bets': self.current_session.winning_bets,
            'losing_bets': self.current_session.losing_bets,
            'win_rate': win_rate,
            'total_staked': self.current_session.total_staked,
            'total_won': self.current_session.total_won,
            'net_profit': self.current_session.net_profit,
            'max_consecutive_losses': self.current_session.max_consecutive_losses,
            'initial_balance': self.current_session.initial_balance,
            'current_balance': self.current_session.final_balance
        }
    
    def get_session_summary(self, session_id: str = None) -> Optional[Dict[str, Any]]:
        """Get summary of a specific session or current session"""
        if session_id:
            session = next((s for s in self.session_history if s.session_id == session_id), None)
            if not session:
                return None
        else:
            session = self.current_session
            if not session:
                return None
        
        duration = (session.end_time or time.time()) - session.start_time
        win_rate = (session.winning_bets / session.total_bets * 100) if session.total_bets > 0 else 0
        
        return {
            'session_id': session.session_id,
            'start_time': datetime.fromtimestamp(session.start_time).strftime('%Y-%m-%d %H:%M:%S'),
            'end_time': datetime.fromtimestamp(session.end_time).strftime('%Y-%m-%d %H:%M:%S') if session.end_time else 'Active',
            'duration_minutes': duration / 60,
            'game_type': session.game_type,
            'status': session.status.value,
            'total_bets': session.total_bets,
            'winning_bets': session.winning_bets,
            'losing_bets': session.losing_bets,
            'win_rate': win_rate,
            'total_staked': session.total_staked,
            'total_won': session.total_won,
            'net_profit': session.net_profit,
            'max_consecutive_losses': session.max_consecutive_losses,
            'initial_balance': session.initial_balance,
            'final_balance': session.final_balance
        }
    
    def update_account_metrics(self):
        """Update overall account metrics"""
        all_sessions = self.session_history.copy()
        if self.current_session:
            all_sessions.append(self.current_session)
        
        if not all_sessions:
            return
        
        # Calculate totals
        self.account_metrics.total_sessions = len(all_sessions)
        self.account_metrics.total_bets = sum(s.total_bets for s in all_sessions)
        self.account_metrics.total_won = sum(s.winning_bets for s in all_sessions)
        self.account_metrics.total_lost = sum(s.losing_bets for s in all_sessions)
        self.account_metrics.total_staked = sum(s.total_staked for s in all_sessions)
        self.account_metrics.total_won = sum(s.total_won for s in all_sessions)
        self.account_metrics.total_profit = sum(s.net_profit for s in all_sessions)
        
        # Calculate derived metrics
        if self.account_metrics.total_bets > 0:
            self.account_metrics.win_rate = (self.account_metrics.total_won / self.account_metrics.total_bets) * 100
            self.account_metrics.average_bet_size = self.account_metrics.total_staked / self.account_metrics.total_bets
        
        # Find biggest wins/losses
        all_bets = []
        for session in all_sessions:
            for bet in session.bets:
                all_bets.append(bet)
        
        if all_bets:
            profits = [b.get('profit', 0) for b in all_bets]
            self.account_metrics.biggest_win = max(profits)
            self.account_metrics.biggest_loss = min(profits)
        
        # Calculate streaks
        self._calculate_streaks(all_bets)
        
        print("📊 Account metrics updated")
        self.save_metrics()
    
    def _calculate_streaks(self, all_bets: List[Dict[str, Any]]):
        """Calculate winning and losing streaks"""
        if not all_bets:
            return
        
        current_winning_streak = 0
        current_losing_streak = 0
        max_winning_streak = 0
        max_losing_streak = 0
        
        for bet in sorted(all_bets, key=lambda x: x.get('timestamp', 0)):
            status = bet.get('status', '')
            
            if status == BetStatus.WON.value:
                current_winning_streak += 1
                current_losing_streak = 0
                max_winning_streak = max(max_winning_streak, current_winning_streak)
            elif status == BetStatus.LOST.value:
                current_losing_streak += 1
                current_winning_streak = 0
                max_losing_streak = max(max_losing_streak, current_losing_streak)
        
        self.account_metrics.longest_winning_streak = max_winning_streak
        self.account_metrics.longest_losing_streak = max_losing_streak
        
        # Set current streak
        if all_bets:
            last_bet_status = all_bets[-1].get('status', '')
            if last_bet_status == BetStatus.WON.value:
                self.account_metrics.current_streak = current_winning_streak
                self.account_metrics.streak_type = "winning"
            elif last_bet_status == BetStatus.LOST.value:
                self.account_metrics.current_streak = current_losing_streak
                self.account_metrics.streak_type = "losing"
            else:
                self.account_metrics.current_streak = 0
                self.account_metrics.streak_type = "none"
    
    def get_account_overview(self) -> Dict[str, Any]:
        """Get comprehensive account overview"""
        return {
            'account_state': asdict(self.account_state),
            'current_session': self.get_current_session_info(),
            'account_metrics': asdict(self.account_metrics),
            'total_sessions': len(self.session_history),
            'recent_sessions': [
                self.get_session_summary(s.session_id) 
                for s in self.session_history[-5:]
            ]
        }
    
    def get_profit_loss_chart_data(self, days: int = 30) -> Dict[str, Any]:
        """Get data for profit/loss chart"""
        cutoff_time = time.time() - (days * 24 * 60 * 60)
        
        recent_sessions = [
            s for s in self.session_history 
            if s.start_time > cutoff_time
        ]
        
        if self.current_session and self.current_session.start_time > cutoff_time:
            recent_sessions.append(self.current_session)
        
        # Group by day
        daily_data = {}
        for session in recent_sessions:
            date = datetime.fromtimestamp(session.start_time).strftime('%Y-%m-%d')
            if date not in daily_data:
                daily_data[date] = {'profit': 0, 'bets': 0, 'sessions': 0}
            
            daily_data[date]['profit'] += session.net_profit
            daily_data[date]['bets'] += session.total_bets
            daily_data[date]['sessions'] += 1
        
        return {
            'labels': sorted(daily_data.keys()),
            'profits': [daily_data[d]['profit'] for d in sorted(daily_data.keys())],
            'bets': [daily_data[d]['bets'] for d in sorted(daily_data.keys())],
            'sessions': [daily_data[d]['sessions'] for d in sorted(daily_data.keys())]
        }
    
    def save_sessions(self):
        """Save sessions data to file"""
        try:
            sessions_data = []
            for session in self.session_history:
                sessions_data.append(asdict(session))
            
            if self.current_session:
                sessions_data.append(asdict(self.current_session))
            
            with open(self.sessions_file, 'w') as f:
                json.dump(sessions_data, f, indent=2)
                
        except Exception as e:
            print(f"⚠️ Error saving sessions: {e}")
    
    def save_metrics(self):
        """Save metrics data to file"""
        try:
            with open(self.metrics_file, 'w') as f:
                json.dump(asdict(self.account_metrics), f, indent=2)
        except Exception as e:
            print(f"⚠️ Error saving metrics: {e}")
    
    def save_account_state(self):
        """Save account state to file"""
        try:
            with open(self.state_file, 'w') as f:
                json.dump(asdict(self.account_state), f, indent=2)
        except Exception as e:
            print(f"⚠️ Error saving account state: {e}")
    
    def save_all_data(self):
        """Save all data files"""
        self.save_sessions()
        self.save_metrics()
        self.save_account_state()
    
    def load_sessions(self) -> bool:
        """Load sessions data from file"""
        try:
            if not os.path.exists(self.sessions_file):
                return True
            
            with open(self.sessions_file, 'r') as f:
                sessions_data = json.load(f)
            
            self.session_history = []
            for session_data in sessions_data:
                session = BettingSession(**session_data)
                
                # Don't load active sessions as current
                if session.status == SessionStatus.INACTIVE:
                    self.session_history.append(session)
                elif session.end_time is None:
                    # This was an active session, treat as current
                    self.current_session = session
            
            print(f"📁 Loaded {len(self.session_history)} historical sessions")
            return True
            
        except Exception as e:
            print(f"⚠️ Error loading sessions: {e}")
            return False
    
    def load_metrics(self) -> bool:
        """Load metrics data from file"""
        try:
            if not os.path.exists(self.metrics_file):
                return True
            
            with open(self.metrics_file, 'r') as f:
                metrics_data = json.load(f)
            
            self.account_metrics = AccountMetrics(**metrics_data)
            print("📁 Account metrics loaded")
            return True
            
        except Exception as e:
            print(f"⚠️ Error loading metrics: {e}")
            return False
    
    def load_account_state(self) -> bool:
        """Load account state from file"""
        try:
            if not os.path.exists(self.state_file):
                return True
            
            with open(self.state_file, 'r') as f:
                state_data = json.load(f)
            
            self.account_state = AccountState(**state_data)
            print("📁 Account state loaded")
            return True
            
        except Exception as e:
            print(f"⚠️ Error loading account state: {e}")
            return False
    
    def load_all_data(self):
        """Load all data files"""
        self.load_sessions()
        self.load_metrics()
        self.load_account_state()
    
    def export_data(self, format: str = "json") -> str:
        """Export all data in specified format"""
        export_data = {
            'export_timestamp': datetime.now().isoformat(),
            'account_state': asdict(self.account_state),
            'account_metrics': asdict(self.account_metrics),
            'current_session': asdict(self.current_session) if self.current_session else None,
            'session_history': [asdict(s) for s in self.session_history]
        }
        
        if format.lower() == "json":
            return json.dumps(export_data, indent=2)
        else:
            raise ValueError(f"Unsupported export format: {format}")
    
    def reset_all_data(self):
        """Reset all data (use with caution!)"""
        print("⚠️ Resetting all account data...")
        
        self.current_session = None
        self.session_history = []
        self.account_metrics = AccountMetrics()
        self.account_state = AccountState()
        
        # Delete data files
        for file_path in [self.sessions_file, self.metrics_file, self.state_file]:
            if os.path.exists(file_path):
                os.remove(file_path)
        
        print("✅ All account data reset")
