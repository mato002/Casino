"""
Improved Web Interface for Betika Bot with Advanced Features
"""

from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import threading
import time
import json
import random
from datetime import datetime

from casino_bot.core.improved_betting_bot import ImprovedBettingBot
from casino_bot.controllers.smart_stake_controller import StakingStrategy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'betika_bot_secret'
socketio = SocketIO(app, cors_allowed_origins="*")

class ImprovedWebBot:
    def __init__(self):
        self.bot = ImprovedBettingBot(StakingStrategy.MODERATE)
        self.running = False
        self.bot_thread = None
        
    def start_improved_web_mode(self):
        """Start improved bot in web mode"""
        if self.running:
            return False
        
        self.running = True
        self.bot.start()
        
        # Start monitoring thread for web updates
        self.bot_thread = threading.Thread(target=self._monitor_and_emit)
        self.bot_thread.daemon = True
        self.bot_thread.start()
        
        return True
    
    def stop_improved_web_mode(self):
        """Stop improved web mode"""
        self.running = False
        self.bot.stop()
        if self.bot_thread:
            self.bot_thread.join(timeout=1)
        return True
    
    def _monitor_and_emit(self):
        """Monitor bot and emit updates to web clients"""
        while self.running:
            try:
                # Get current status
                status = self.bot.get_current_status()
                
                # Prepare data for web interface
                web_data = {
                    'last_result': self._format_last_result(status),
                    'current_bet': self._format_current_bet(status),
                    'session_stats': status['session_stats'],
                    'stake_status': self.bot.stake_controller.get_status(),
                    'recent_results': self._get_recent_results(),
                    'active_patterns': self._get_active_patterns(status),
                    'risk_assessment': status['risk_assessment'],
                    'bot_running': self.running,
                    'strategy': status['stake_controller_status']['strategy']
                }
                
                # Emit to web clients
                socketio.emit('bot_update', web_data)
                
                # Check if bot should stop
                risk = status['risk_assessment']
                if risk['risk_level'] == 'CRITICAL':
                    print("🛑 Critical risk detected, stopping bot")
                    self.bot.stop()
                    self.running = False
                    break
                
                time.sleep(2)  # Update every 2 seconds
                
            except Exception as e:
                print(f"Web monitoring error: {e}")
                time.sleep(2)
    
    def _format_last_result(self, status):
        """Format last result for web display"""
        recent_results = self.bot.result_collector.get_recent_results(1)
        if recent_results:
            result = recent_results[0]
            return {
                'number': result.number,
                'type': self._get_result_type(result.number),
                'timestamp': datetime.now().strftime("%H:%M:%S")
            }
        return None
    
    def _format_current_bet(self, status):
        """Format current bet for web display"""
        active_bet = self.bot.betting_engine.get_active_bet_info()
        if active_bet:
            return {
                'stake': active_bet['stake'],
                'target': active_bet['target'],
                'timestamp': datetime.now().strftime("%H:%M:%S")
            }
        return None
    
    def _get_recent_results(self):
        """Get recent results for web display"""
        recent = self.bot.result_collector.get_recent_results(10)
        formatted = []
        for result in recent:
            formatted.append({
                'number': result.number,
                'type': self._get_result_type(result.number),
                'timestamp': datetime.now().strftime("%H:%M:%S")
            })
        return formatted
    
    def _get_active_patterns(self, status):
        """Get active patterns for web display"""
        pattern_summary = status['pattern_summary']
        active_patterns = []
        
        if pattern_summary['active_patterns']:
            for pattern in pattern_summary['active_patterns']:
                active_patterns.append({
                    'name': pattern['name'],
                    'target': pattern['target'],
                    'confidence': 'high' if pattern['confidence'] > 0.7 else 'medium'
                })
        
        return active_patterns
    
    def _get_result_type(self, number):
        """Get result type from number"""
        if number == 0:
            return 'zero'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def add_manual_result(self, result_data):
        """Add manual result from web interface"""
        try:
            if 'number' in result_data:
                number = int(result_data['number'])
                self.bot.manual_add_result(number)
                return True
            elif 'type' in result_data:
                # Convert type to number
                result_type = result_data['type'].lower()
                if result_type == 'red':
                    number = random.choice([1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36])
                elif result_type == 'black':
                    number = random.choice([2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35])
                elif result_type == 'zero':
                    number = 0
                elif result_type == 'odd':
                    number = random.choice([1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,33,35])
                elif result_type == 'even':
                    number = random.choice([2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36])
                else:
                    return False
                
                self.bot.manual_add_result(number)
                return True
        except Exception as e:
            print(f"Error adding manual result: {e}")
            return False
        
        return False
    
    def change_strategy(self, strategy_name):
        """Change staking strategy"""
        try:
            strategy_map = {
                'conservative': StakingStrategy.CONSERVATIVE,
                'moderate': StakingStrategy.MODERATE,
                'aggressive': StakingStrategy.AGGRESSIVE,
                'fibonacci': StakingStrategy.FIBONACCI,
                'labouchere': StakingStrategy.LABOUCHERE,
                'd_alembert': StakingStrategy.D_ALEMBERT,
                'paroli': StakingStrategy.PAROLI
            }
            
            if strategy_name in strategy_map:
                self.bot.change_strategy(strategy_map[strategy_name])
                return True
        except Exception as e:
            print(f"Error changing strategy: {e}")
        
        return False
    
    def emergency_stop(self):
        """Emergency stop the bot"""
        self.bot.emergency_stop()
        self.running = False

# Global bot instance
improved_web_bot = ImprovedWebBot()

# Routes
@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/mobile')
def mobile():
    """Mobile dashboard page"""
    return render_template('mobile.html')

@app.route('/admin')
def admin():
    """Admin panel page"""
    return render_template('admin.html')

@app.route('/api/status')
def api_status():
    """API endpoint for bot status"""
    status = improved_web_bot.bot.get_current_status()
    return jsonify({
        "running": improved_web_bot.running,
        "strategy": status['stake_controller_status']['strategy'],
        "session_stats": status['session_stats'],
        "risk_assessment": status['risk_assessment']
    })

@app.route('/api/start', methods=['POST'])
def api_start():
    """API endpoint to start bot"""
    try:
        success = improved_web_bot.start_improved_web_mode()
        if success:
            return jsonify({"success": True, "message": "Improved bot started successfully"})
        else:
            return jsonify({"success": False, "message": "Bot is already running"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/stop', methods=['POST'])
def api_stop():
    """API endpoint to stop bot"""
    try:
        success = improved_web_bot.stop_improved_web_mode()
        if success:
            return jsonify({"success": True, "message": "Improved bot stopped successfully"})
        else:
            return jsonify({"success": False, "message": "Bot is not running"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/manual_result', methods=['POST'])
def api_manual_result():
    """API endpoint to add manual result"""
    try:
        data = request.get_json()
        success = improved_web_bot.add_manual_result(data)
        if success:
            return jsonify({"success": True, "message": "Result added successfully"})
        else:
            return jsonify({"success": False, "message": "Invalid result data"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/change_strategy', methods=['POST'])
def api_change_strategy():
    """API endpoint to change staking strategy"""
    try:
        data = request.get_json()
        strategy = data.get('strategy', 'moderate')
        success = improved_web_bot.change_strategy(strategy)
        if success:
            return jsonify({"success": True, "message": f"Strategy changed to {strategy}"})
        else:
            return jsonify({"success": False, "message": "Invalid strategy"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/emergency_stop', methods=['POST'])
def api_emergency_stop():
    """API endpoint for emergency stop"""
    try:
        improved_web_bot.emergency_stop()
        return jsonify({"success": True, "message": "Emergency stop activated"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/session_stats')
def api_session_stats():
    """Get detailed session statistics"""
    try:
        status = improved_web_bot.bot.get_current_status()
        return jsonify({
            "success": True,
            "session_stats": status['session_stats'],
            "stake_controller_status": status['stake_controller_status'],
            "pattern_summary": status['pattern_summary'],
            "risk_assessment": status['risk_assessment']
        })
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

# Socket.IO events
@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    print('Client connected to improved bot interface')
    emit('connected', {'message': 'Connected to improved Betika Bot'})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print('Client disconnected from improved bot interface')

@socketio.on('get_status')
def handle_get_status():
    """Handle status request"""
    status = improved_web_bot.bot.get_current_status()
    emit('status_update', status)

if __name__ == '__main__':
    print("🚀 Starting Improved Betika Bot Web Interface...")
    print("📊 Features: Advanced Pattern Detection, Smart Staking, Risk Management")
    print("🌐 Dashboard will be available at: http://localhost:5000")
    
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
