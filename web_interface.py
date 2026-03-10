"""
Web Interface for Betika Bot
Real-time visualization of betting patterns and results
"""

from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import threading
import time
import json
import random
from datetime import datetime

from casino_bot.betika_integration import (
    BetikaGameType, BetikaResultType, BetikaGameResult, 
    BetikaPatternDetector
)
from casino_bot.core.betting_engine import BettingEngine
from casino_bot.controllers.stake_controller import StakeController
from casino_bot.utils.result_collector import ResultType
from casino_bot.betika_real_monitor import BetikaRealMonitor

app = Flask(__name__)
app.config['SECRET_KEY'] = 'betika_bot_secret'
socketio = SocketIO(app, cors_allowed_origins="*")

class WebBetikaBot:
    def __init__(self, game_type: BetikaGameType = BetikaGameType.ROULETTE):
        self.game_type = game_type
        self.pattern_detector = BetikaPatternDetector(game_type)
        self.stake_controller = StakeController()
        self.betting_engine = BettingEngine(self.stake_controller)
        
        # Real Betika monitor for automatic result detection
        self.real_monitor = BetikaRealMonitor(game_type)
        
        self.running = False
        self.bot_thread = None
        self.session_stats = {
            "total_bets": 0,
            "wins": 0,
            "losses": 0,
            "total_profit": 0,
            "start_time": None
        }
        
        # Web-specific data
        self.current_bet = None
        self.last_result = None
        self.pattern_history = []
        
        # Monitoring mode
        self.auto_detect_mode = True  # Default to automatic detection
        
    def start_web_mode(self):
        """Start bot in web mode"""
        if self.running:
            return False
        
        self.running = True
        self.session_stats["start_time"] = datetime.now()
        
        # Start bot thread
        self.bot_thread = threading.Thread(target=self._web_main_loop)
        self.bot_thread.daemon = True
        self.bot_thread.start()
        
        return True
    
    def stop_web_mode(self):
        """Stop web mode"""
        self.running = False
        if self.bot_thread:
            self.bot_thread.join(timeout=1)
        return True
    
    def _web_main_loop(self):
        """Main loop for web mode"""
        if self.auto_detect_mode:
            # Use real Betika monitoring
            print("🤖 Starting REAL Betika monitoring...")
            success = self.real_monitor.start_monitoring(self._process_real_result)
            if not success:
                print("❌ Failed to start real monitoring, falling back to simulation")
                self.auto_detect_mode = False
        else:
            print("🎮 Using simulation mode")
        
        # Fallback to simulation if real monitoring fails
        while self.running and not self.auto_detect_mode:
            try:
                # Simulate getting new result (fallback)
                new_result = self.pattern_detector.simulate_result()
                
                if new_result:
                    self._process_web_result(new_result)
                    self._check_web_betting_opportunity()
                    
                    # Emit real-time update immediately
                    self._emit_web_update()
                
                # Wait before next check
                time.sleep(3)
                
            except Exception as e:
                print(f"Web bot error: {e}")
                time.sleep(3)
    
    def _process_real_result(self, result: BetikaGameResult):
        """Process result from real Betika monitoring"""
        print(f"🎯 REAL BETIKA RESULT DETECTED: {result}")
        self._process_web_result(result)
        self._check_web_betting_opportunity()
        self._emit_web_update()
    
    def _process_web_result(self, result: BetikaGameResult):
        """Process result and update web data"""
        self.pattern_detector.add_result(result)
        self.last_result = result
        
        # Process active bet - convert BetikaGameResult to ResultType
        if self.betting_engine.has_active_bet():
            # Convert Betika result to simple ResultType for betting engine
            if self.game_type == BetikaGameType.ROULETTE:
                if result.result_type == BetikaResultType.RED:
                    actual_result = ResultType.ODD  # Convert to compatible type
                elif result.result_type == BetikaResultType.BLACK:
                    actual_result = ResultType.EVEN
                elif result.result_type == BetikaResultType.ZERO:
                    actual_result = ResultType.ODD  # Treat zero as odd for simplicity
                else:
                    actual_result = ResultType.ODD  # Default
            else:
                actual_result = ResultType.ODD  # Default for other games
            
            bet_result = self.betting_engine.process_result(actual_result)
            
            if bet_result:
                won = self._check_bet_won(result)
                self.session_stats["total_bets"] += 1
                if won:
                    self.session_stats["wins"] += 1
                    self.session_stats["total_profit"] += bet_result.profit
                else:
                    self.session_stats["losses"] += 1
                    self.session_stats["total_profit"] += bet_result.profit
                
                self.current_bet = None
    
    def _check_web_betting_opportunity(self):
        """Check for betting opportunities"""
        should_bet, bet_target = self.pattern_detector.get_betting_decision()
        
        if should_bet and not self.betting_engine.has_active_bet():
            stake = self.stake_controller.get_current_stake()
            # Use the existing place_bet method
            success = self.betting_engine.place_bet(bet_target)
            
            if success:
                self.current_bet = {
                    "stake": stake,
                    "target": bet_target.value,
                    "timestamp": datetime.now().strftime("%H:%M:%S")
                }
    
    def _check_bet_won(self, result: BetikaGameResult) -> bool:
        """Check if bet won"""
        if not self.current_bet:
            return False
        
        # Simplified win logic for demo
        if self.game_type == BetikaGameType.ROULETTE:
            if result.number is not None:
                if self.current_bet["target"] == "red":
                    return result.number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]
                elif self.current_bet["target"] == "black":
                    return result.number in [2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35]
                elif self.current_bet["target"] == "odd":
                    return result.number % 2 == 1
                elif self.current_bet["target"] == "even":
                    return result.number % 2 == 0 and result.number != 0
        
        return False
    
    def _emit_web_update(self):
        """Emit real-time update to web clients"""
        try:
            # Debug: Print what we're trying to serialize
            print(f"Last result: {self.last_result}")
            print(f"Session stats: {self.session_stats}")
            
            # Convert datetime objects to strings for JSON serialization
            last_result_data = None
            if self.last_result:
                last_result_data = {
                    "number": self.last_result.number,
                    "type": self.last_result.result_type.value,
                    "timestamp": str(self.last_result.timestamp)  # Force to string
                }
            
            recent_results_data = []
            for result in self.pattern_detector.result_history[-10:]:
                recent_results_data.append({
                    "number": result.number,
                    "type": result.result_type.value,
                    "timestamp": str(result.timestamp)  # Force to string
                })
            
            # Convert datetime objects to strings for JSON serialization
            session_stats_data = self.session_stats.copy()
            if session_stats_data.get("start_time"):
                session_stats_data["start_time"] = str(session_stats_data["start_time"])
            
            data = {
                "last_result": last_result_data,
                "current_bet": self.current_bet,
                "session_stats": session_stats_data,
                "stake_status": self.stake_controller.get_stake_status(),
                "recent_results": recent_results_data,
                "active_patterns": self._get_active_patterns()
            }
            
            print(f"Emitting data: {data}")
            socketio.emit('bot_update', data)
        except Exception as e:
            print(f"Error emitting update: {e}")
            import traceback
            traceback.print_exc()
    
    def _get_active_patterns(self):
        """Get currently active patterns"""
        patterns = []
        for pattern_name, pattern_func in self.pattern_detector.patterns.items():
            should_bet, target = pattern_func()
            if should_bet:
                patterns.append({
                    "name": pattern_name,
                    "target": target.value if target else None,
                    "confidence": "high" if "streak" in pattern_name else "medium"
                })
        return patterns
    
    def add_manual_result_web(self, result_data):
        """Add manual result from web interface"""
        try:
            if "number" in result_data:
                number = int(result_data["number"])
                if number == 0:
                    result_type = BetikaResultType.ZERO
                elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
                    result_type = BetikaResultType.RED
                else:
                    result_type = BetikaResultType.BLACK
                
                result = BetikaGameResult(self.game_type, result_type, number)
            else:
                result_type = BetikaResultType(result_data["type"])
                # Generate random number for color bets
                if result_type == BetikaResultType.RED:
                    number = random.choice([1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36])
                elif result_type == BetikaResultType.BLACK:
                    number = random.choice([2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35])
                elif result_type == BetikaResultType.ZERO:
                    number = 0
                else:
                    number = random.randint(1, 36)
                
                result = BetikaGameResult(self.game_type, result_type, number)
            
            self._process_web_result(result)
            self._check_web_betting_opportunity()
            self._emit_web_update()
            
            return True
        except Exception as e:
            print(f"Manual result error: {e}")
            return False

# Global bot instance
web_bot = WebBetikaBot()

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/mobile')
def mobile():
    """Mobile dashboard page"""
    return render_template('mobile_dashboard.html')

@app.route('/admin')
def admin():
    """Admin panel page"""
    return render_template('admin_dashboard.html')

@app.route('/api/status')
def api_status():
    """API endpoint for bot status"""
    return jsonify({
        "running": web_bot.running,
        "game_type": web_bot.game_type.value,
        "session_stats": web_bot.session_stats,
        "auto_detect_mode": web_bot.auto_detect_mode,
        "monitoring_status": "Active" if web_bot.auto_detect_mode and web_bot.running else "Inactive"
    })

@app.route('/api/manual_result', methods=['POST'])
def api_manual_result():
    """API endpoint for manual result entry"""
    data = request.get_json()
    success = web_bot.add_manual_result_web(data)
    return jsonify({"success": success})

@app.route('/api/start', methods=['POST'])
def api_start():
    """Start the bot"""
    if not web_bot.running:
        success = web_bot.start_web_mode()
        if success:
            return jsonify({"success": True, "message": "Bot started"})
        else:
            return jsonify({"success": False, "message": "Bot already running"})
    return jsonify({"success": False, "message": "Bot already running"})

@app.route('/api/stop', methods=['POST'])
def api_stop():
    """Stop the bot"""
    success = web_bot.stop_web_mode()
    return jsonify({"success": success, "message": "Bot stopped"})

@app.route('/api/toggle_mode', methods=['POST'])
def api_toggle_mode():
    """Toggle between automatic detection and manual mode"""
    web_bot.auto_detect_mode = not web_bot.auto_detect_mode
    mode = "automatic detection" if web_bot.auto_detect_mode else "manual mode"
    return jsonify({
        "success": True, 
        "message": f"Switched to {mode}",
        "auto_detect_mode": web_bot.auto_detect_mode
    })

@app.route('/api/set_game', methods=['POST'])
def api_set_game():
    """Set the game type for monitoring"""
    data = request.get_json()
    game_type_str = data.get('game_type', 'roulette')
    
    game_map = {
        'roulette': BetikaGameType.ROULETTE,
        'mega_roulette': BetikaGameType.MEGA_ROULETTE,
        'aviator': BetikaGameType.AVIATOR
    }
    
    if game_type_str in game_map:
        web_bot.game_type = game_map[game_type_str]
        web_bot.pattern_detector = BetikaPatternDetector(web_bot.game_type)
        web_bot.real_monitor = BetikaRealMonitor(web_bot.game_type)
        return jsonify({
            "success": True, 
            "message": f"Game set to {game_type_str}"
        })
    else:
        return jsonify({
            "success": False, 
            "message": "Invalid game type"
        })

@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    emit('connected', {'message': 'Connected to Betika Bot'})
    # Send current status immediately
    web_bot._emit_web_update()

if __name__ == '__main__':
    print("🌐 Starting Betika Bot Web Interface...")
    print("📊 Dashboard will be available at: http://localhost:5000")
    print("🤖 Bot will automatically detect results from Betika website")
    print("🎮 Manual controls available as backup")
    print("🎯 Start the bot from the web interface!")
    
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
