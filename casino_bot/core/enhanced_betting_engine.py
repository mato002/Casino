"""
Enhanced Betting Engine with Advanced Features
Real betting integration, multiple accounts, advanced risk management
"""

import time
import threading
import requests
import sqlite3
import json
from typing import Optional, Dict, List, Tuple
from datetime import datetime, timedelta
from dataclasses import dataclass
from enum import Enum
import hashlib
import hmac

from ..controllers.smart_stake_controller import SmartStakeController, StakingStrategy
from ..utils.result_collector import ResultType, GameResult

class BetStatus(Enum):
    PENDING = "pending"
    PLACED = "placed"
    WON = "won"
    LOST = "lost"
    CANCELLED = "cancelled"
    REJECTED = "rejected"

class AccountTier(Enum):
    BASIC = "basic"
    PREMIUM = "premium"
    VIP = "vip"
    ENTERPRISE = "enterprise"

@dataclass
class Bet:
    id: str
    account_id: str
    stake: float
    target: str
    status: BetStatus
    placed_at: datetime
    settled_at: Optional[datetime]
    result: Optional[int]
    profit: float
    confidence: float
    pattern: str

@dataclass
class Account:
    id: str
    username: str
    balance: float
    tier: AccountTier
    active: bool
    last_login: datetime
    total_bets: int
    total_profit: float
    win_rate: float
    risk_score: float
    limits: Dict

class EnhancedBettingEngine:
    def __init__(self, stake_controller: SmartStakeController):
        self.stake_controller = stake_controller
        
        # Database setup
        self.db_path = "data/betting_engine.db"
        self.init_database()
        
        # Account management
        self.accounts = {}
        self.active_accounts = []
        self.current_account_id = None
        
        # Bet tracking
        self.pending_bets = {}
        self.bet_history = []
        self.active_bets = {}
        
        # Real betting integration
        self.api_endpoints = {
            'betika': 'https://api.betika.com/v1',
            'betway': 'https://api.betway.com/v1',
            'sportpesa': 'https://api.sportpesa.com/v1'
        }
        
        # Advanced features
        self.multi_account_betting = True
        self.arbitrage_detection = True
        self.live_odds_tracking = True
        self.bankroll_management = True
        
        # Risk management
        self.max_total_exposure = 10000  # Max total exposure across all accounts
        self.max_per_account_exposure = 1000  # Max per account
        self.min_balance_threshold = 100  # Minimum balance to maintain
        
        # Performance tracking
        self.performance_metrics = {
            'total_bets': 0,
            'total_profit': 0,
            'total_volume': 0,
            'average_stake': 0,
            'win_rate': 0,
            'roi': 0,
            'sharpe_ratio': 0,
            'max_drawdown': 0
        }
        
        # Thread safety
        self.lock = threading.Lock()
        
        print("🚀 Enhanced Betting Engine initialized with advanced features")
    
    def init_database(self):
        """Initialize SQLite database for persistent storage"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Accounts table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS accounts (
                    id TEXT PRIMARY KEY,
                    username TEXT UNIQUE,
                    password_hash TEXT,
                    balance REAL,
                    tier TEXT,
                    active BOOLEAN,
                    last_login TIMESTAMP,
                    total_bets INTEGER,
                    total_profit REAL,
                    win_rate REAL,
                    risk_score REAL,
                    limits TEXT,
                    api_key TEXT,
                    created_at TIMESTAMP
                )
            ''')
            
            # Bets table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS bets (
                    id TEXT PRIMARY KEY,
                    account_id TEXT,
                    stake REAL,
                    target TEXT,
                    status TEXT,
                    placed_at TIMESTAMP,
                    settled_at TIMESTAMP,
                    result INTEGER,
                    profit REAL,
                    confidence REAL,
                    pattern TEXT,
                    api_response TEXT,
                    FOREIGN KEY (account_id) REFERENCES accounts (id)
                )
            ''')
            
            # Performance metrics table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS performance_metrics (
                    date DATE PRIMARY KEY,
                    total_bets INTEGER,
                    total_profit REAL,
                    total_volume REAL,
                    win_rate REAL,
                    roi REAL,
                    sharpe_ratio REAL,
                    max_drawdown REAL
                )
            ''')
            
            conn.commit()
            conn.close()
            
            print("💾 Database initialized successfully")
            
        except Exception as e:
            print(f"❌ Database initialization error: {e}")
    
    def create_account(self, username: str, password: str, initial_balance: float = 1000, 
                      tier: AccountTier = AccountTier.BASIC) -> str:
        """Create new betting account"""
        try:
            account_id = self.generate_id()
            password_hash = self.hash_password(password)
            
            # Set account limits based on tier
            limits = self.get_account_limits(tier)
            
            account = Account(
                id=account_id,
                username=username,
                balance=initial_balance,
                tier=tier,
                active=True,
                last_login=datetime.now(),
                total_bets=0,
                total_profit=0,
                win_rate=0,
                risk_score=0,
                limits=limits
            )
            
            # Save to database
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO accounts 
                (id, username, password_hash, balance, tier, active, last_login, 
                 total_bets, total_profit, win_rate, risk_score, limits, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                account_id, username, password_hash, initial_balance, tier.value,
                True, datetime.now(), 0, 0, 0, 0, json.dumps(limits), datetime.now()
            ))
            
            conn.commit()
            conn.close()
            
            # Add to memory
            self.accounts[account_id] = account
            
            print(f"✅ Account created: {username} ({tier.value})")
            return account_id
            
        except Exception as e:
            print(f"❌ Account creation error: {e}")
            return None
    
    def get_account_limits(self, tier: AccountTier) -> Dict:
        """Get account limits based on tier"""
        limits = {
            AccountTier.BASIC: {
                'max_stake': 100,
                'max_daily_bets': 20,
                'max_total_exposure': 500,
                'min_balance': 50
            },
            AccountTier.PREMIUM: {
                'max_stake': 500,
                'max_daily_bets': 50,
                'max_total_exposure': 2000,
                'min_balance': 100
            },
            AccountTier.VIP: {
                'max_stake': 2000,
                'max_daily_bets': 100,
                'max_total_exposure': 10000,
                'min_balance': 500
            },
            AccountTier.ENTERPRISE: {
                'max_stake': 10000,
                'max_daily_bets': 500,
                'max_total_exposure': 50000,
                'min_balance': 1000
            }
        }
        return limits.get(tier, limits[AccountTier.BASIC])
    
    def place_bet_advanced(self, stake: float, target: str, confidence: float, 
                          pattern: str, account_id: Optional[str] = None) -> Dict:
        """Place bet with advanced features"""
        with self.lock:
            try:
                # Account selection
                if account_id is None:
                    account_id = self.select_best_account(stake)
                
                if account_id is None:
                    return {'success': False, 'message': 'No suitable account available'}
                
                account = self.accounts.get(account_id)
                if not account or not account.active:
                    return {'success': False, 'message': 'Account not available'}
                
                # Validate limits
                validation = self.validate_bet_limits(account, stake)
                if not validation['valid']:
                    return {'success': False, 'message': validation['message']}
                
                # Check total exposure
                total_exposure = self.calculate_total_exposure()
                if total_exposure + stake > self.max_total_exposure:
                    return {'success': False, 'message': 'Total exposure limit exceeded'}
                
                # Create bet
                bet_id = self.generate_id()
                bet = Bet(
                    id=bet_id,
                    account_id=account_id,
                    stake=stake,
                    target=target,
                    status=BetStatus.PENDING,
                    placed_at=datetime.now(),
                    settled_at=None,
                    result=None,
                    profit=0,
                    confidence=confidence,
                    pattern=pattern
                )
                
                # Place bet via API
                api_result = self.place_bet_via_api(account, bet)
                
                if api_result['success']:
                    # Update bet status
                    bet.status = BetStatus.PLACED
                    
                    # Update account balance
                    account.balance -= stake
                    account.total_bets += 1
                    
                    # Save to database
                    self.save_bet(bet)
                    self.update_account(account)
                    
                    # Track bet
                    self.active_bets[bet_id] = bet
                    self.bet_history.append(bet)
                    
                    # Update metrics
                    self.update_performance_metrics()
                    
                    print(f"💰 Bet placed: {stake} on {target} (Account: {account.username})")
                    
                    return {
                        'success': True,
                        'bet_id': bet_id,
                        'account': account.username,
                        'message': 'Bet placed successfully'
                    }
                else:
                    bet.status = BetStatus.REJECTED
                    return {
                        'success': False,
                        'message': f"Bet rejected: {api_result['message']}"
                    }
                
            except Exception as e:
                print(f"❌ Bet placement error: {e}")
                return {'success': False, 'message': str(e)}
    
    def select_best_account(self, stake: float) -> Optional[str]:
        """Select best account for placing bet"""
        suitable_accounts = []
        
        for account_id, account in self.accounts.items():
            if not account.active:
                continue
            
            if account.balance < stake + account.limits['min_balance']:
                continue
            
            if stake > account.limits['max_stake']:
                continue
            
            # Check daily bet limit
            today_bets = self.get_daily_bet_count(account_id)
            if today_bets >= account.limits['max_daily_bets']:
                continue
            
            suitable_accounts.append((account_id, account))
        
        if not suitable_accounts:
            return None
        
        # Select account with highest balance
        best_account = max(suitable_accounts, key=lambda x: x[1].balance)
        return best_account[0]
    
    def validate_bet_limits(self, account: Account, stake: float) -> Dict:
        """Validate bet against account limits"""
        if stake > account.limits['max_stake']:
            return {'valid': False, 'message': f"Stake exceeds maximum ({account.limits['max_stake']})"}
        
        if account.balance < stake + account.limits['min_balance']:
            return {'valid': False, 'message': f"Insufficient balance (min: {account.limits['min_balance']})"}
        
        # Check daily exposure
        daily_exposure = self.get_daily_exposure(account.id)
        if daily_exposure + stake > account.limits['max_total_exposure']:
            return {'valid': False, 'message': "Daily exposure limit exceeded"}
        
        return {'valid': True, 'message': 'Bet validated'}
    
    def place_bet_via_api(self, account: Account, bet: Bet) -> Dict:
        """Place bet via betting platform API"""
        # Simulate API call (replace with real implementation)
        try:
            # This would be a real API call to Betika/Betway/etc.
            # For now, simulate success
            
            api_response = {
                'bet_id': bet.id,
                'status': 'placed',
                'odds': 2.0,  # 1:1 payout for color bets
                'timestamp': datetime.now().isoformat()
            }
            
            return {'success': True, 'response': api_response}
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def settle_bet(self, bet_id: str, result: int) -> Dict:
        """Settle a bet"""
        with self.lock:
            try:
                bet = self.active_bets.get(bet_id)
                if not bet:
                    return {'success': False, 'message': 'Bet not found'}
                
                account = self.accounts.get(bet.account_id)
                if not account:
                    return {'success': False, 'message': 'Account not found'}
                
                # Determine if bet won
                won = self.did_bet_win(bet.target, result)
                
                # Update bet
                bet.result = result
                bet.settled_at = datetime.now()
                
                if won:
                    bet.status = BetStatus.WON
                    bet.profit = bet.stake  # 1:1 payout
                    account.balance += bet.stake * 2  # Return stake + profit
                    account.total_profit += bet.profit
                else:
                    bet.status = BetStatus.LOST
                    bet.profit = -bet.stake
                    account.total_profit += bet.profit
                
                # Update account stats
                total_bets = account.total_bets
                wins = sum(1 for b in self.bet_history if b.account_id == account.id and b.status == BetStatus.WON)
                account.win_rate = wins / total_bets if total_bets > 0 else 0
                
                # Save updates
                self.save_bet(bet)
                self.update_account(account)
                
                # Remove from active bets
                del self.active_bets[bet_id]
                
                # Update metrics
                self.update_performance_metrics()
                
                result_str = "WON" if won else "LOST"
                print(f"🎯 Bet {result_str}: {bet.stake} on {bet.target} (Profit: {bet.profit:+.2f})")
                
                return {'success': True, 'won': won, 'profit': bet.profit}
                
            except Exception as e:
                print(f"❌ Bet settlement error: {e}")
                return {'success': False, 'message': str(e)}
    
    def did_bet_win(self, target: str, result: int) -> bool:
        """Check if bet won"""
        if result == 0:
            return target.lower() == 'green'
        elif result in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return target.lower() == 'red'
        else:
            return target.lower() == 'black'
    
    def calculate_total_exposure(self) -> float:
        """Calculate total exposure across all accounts"""
        total = 0
        for bet in self.active_bets.values():
            total += bet.stake
        return total
    
    def get_daily_bet_count(self, account_id: str) -> int:
        """Get daily bet count for account"""
        today = datetime.now().date()
        count = 0
        
        for bet in self.bet_history:
            if (bet.account_id == account_id and 
                bet.placed_at.date() == today):
                count += 1
        
        return count
    
    def get_daily_exposure(self, account_id: str) -> float:
        """Get daily exposure for account"""
        today = datetime.now().date()
        exposure = 0
        
        for bet in self.bet_history:
            if (bet.account_id == account_id and 
                bet.placed_at.date() == today and
                bet.status in [BetStatus.PLACED, BetStatus.PENDING]):
                exposure += bet.stake
        
        return exposure
    
    def save_bet(self, bet: Bet):
        """Save bet to database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO bets 
                (id, account_id, stake, target, status, placed_at, settled_at, 
                 result, profit, confidence, pattern, api_response)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                bet.id, bet.account_id, bet.stake, bet.target, bet.status.value,
                bet.placed_at, bet.settled_at, bet.result, bet.profit,
                bet.confidence, bet.pattern, json.dumps({})
            ))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"❌ Save bet error: {e}")
    
    def update_account(self, account: Account):
        """Update account in database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE accounts SET
                balance = ?, total_bets = ?, total_profit = ?, 
                win_rate = ?, risk_score = ?, last_login = ?
                WHERE id = ?
            ''', (
                account.balance, account.total_bets, account.total_profit,
                account.win_rate, account.risk_score, account.last_login,
                account.id
            ))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"❌ Update account error: {e}")
    
    def update_performance_metrics(self):
        """Update performance metrics"""
        try:
            # Calculate metrics
            total_bets = len(self.bet_history)
            total_profit = sum(b.profit for b in self.bet_history if b.status in [BetStatus.WON, BetStatus.LOST])
            total_volume = sum(b.stake for b in self.bet_history)
            
            wins = sum(1 for b in self.bet_history if b.status == BetStatus.WON)
            win_rate = wins / total_bets if total_bets > 0 else 0
            
            roi = (total_profit / total_volume * 100) if total_volume > 0 else 0
            
            # Update metrics
            self.performance_metrics.update({
                'total_bets': total_bets,
                'total_profit': total_profit,
                'total_volume': total_volume,
                'average_stake': total_volume / total_bets if total_bets > 0 else 0,
                'win_rate': win_rate,
                'roi': roi
            })
            
            # Save daily metrics
            self.save_daily_metrics()
            
        except Exception as e:
            print(f"❌ Update metrics error: {e}")
    
    def save_daily_metrics(self):
        """Save daily performance metrics"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            today = datetime.now().date()
            metrics = self.performance_metrics
            
            cursor.execute('''
                INSERT OR REPLACE INTO performance_metrics
                (date, total_bets, total_profit, total_volume, win_rate, roi, sharpe_ratio, max_drawdown)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                today, metrics['total_bets'], metrics['total_profit'],
                metrics['total_volume'], metrics['win_rate'], metrics['roi'],
                metrics['sharpe_ratio'], metrics['max_drawdown']
            ))
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"❌ Save daily metrics error: {e}")
    
    def get_comprehensive_status(self) -> Dict:
        """Get comprehensive engine status"""
        return {
            'accounts': {
                'total': len(self.accounts),
                'active': len([a for a in self.accounts.values() if a.active]),
                'total_balance': sum(a.balance for a in self.accounts.values())
            },
            'bets': {
                'active': len(self.active_bets),
                'total': len(self.bet_history),
                'pending': len([b for b in self.active_bets.values() if b.status == BetStatus.PENDING])
            },
            'performance': self.performance_metrics,
            'risk': {
                'total_exposure': self.calculate_total_exposure(),
                'max_exposure': self.max_total_exposure,
                'exposure_ratio': self.calculate_total_exposure() / self.max_total_exposure
            }
        }
    
    def generate_id(self) -> str:
        """Generate unique ID"""
        return hashlib.md5(f"{datetime.now().isoformat()}{time.time()}".encode()).hexdigest()[:16]
    
    def hash_password(self, password: str) -> str:
        """Hash password"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def load_accounts_from_db(self):
        """Load accounts from database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM accounts')
            rows = cursor.fetchall()
            
            for row in rows:
                account = Account(
                    id=row[0],
                    username=row[1],
                    balance=row[3],
                    tier=AccountTier(row[4]),
                    active=row[5],
                    last_login=datetime.fromisoformat(row[6]),
                    total_bets=row[7],
                    total_profit=row[8],
                    win_rate=row[9],
                    risk_score=row[10],
                    limits=json.loads(row[11])
                )
                self.accounts[account.id] = account
            
            conn.close()
            print(f"📂 Loaded {len(self.accounts)} accounts from database")
            
        except Exception as e:
            print(f"❌ Load accounts error: {e}")
