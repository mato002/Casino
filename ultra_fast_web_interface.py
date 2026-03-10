"""
Ultra-Fast Web Interface with Real-Time Updates
Maximum speed and responsiveness
"""

from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import threading
import time
import json
import random
from datetime import datetime
import asyncio

from casino_bot.core.ultra_fast_betting_bot import UltraFastBettingBot
from casino_bot.controllers.smart_stake_controller import StakingStrategy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ultra_fast_bot_secret'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

class UltraFastWebBot:
    def __init__(self):
        self.bot = UltraFastBettingBot(StakingStrategy.MODERATE)
        self.running = False
        self.bot_thread = None
        self.update_thread = None
        
        # Ultra-fast data cache
        self.data_cache = {}
        self.cache_timestamp = 0
        self.update_interval = 0.2  # Update every 200ms
        
    def start_ultra_fast_web_mode(self):
        """Start ultra-fast bot in web mode"""
        if self.running:
            return False
        
        self.running = True
        
        # Start bot
        self.bot.start()
        
        # Start ultra-fast update thread
        self.update_thread = threading.Thread(target=self._ultra_fast_updates)
        self.update_thread.daemon = True
        self.update_thread.start()
        
        return True
    
    def stop_ultra_fast_web_mode(self):
        """Stop ultra-fast web mode"""
        self.running = False
        self.bot.stop()
        if self.update_thread:
            self.update_thread.join(timeout=1)
        return True
    
    def _ultra_fast_updates(self):
        """Ultra-fast real-time updates to web clients"""
        print("🚀 Ultra-fast web updates started")
        
        while self.running:
            try:
                start_time = time.time()
                
                # Get current status
                status = self.bot.get_current_status()
                
                # Prepare ultra-fast data
                ultra_fast_data = {
                    'timestamp': time.time(),
                    'last_result': self._format_last_result(status),
                    'current_bet': self._format_current_bet(status),
                    'session_stats': status['session_stats'],
                    'stake_status': self.bot.stake_controller.get_status(),
                    'recent_results': self._get_recent_results(),
                    'active_patterns': self._get_active_patterns(status),
                    'risk_assessment': status['stake_controller_status']['risk_assessment'],
                    'bot_running': self.running,
                    'strategy': status['stake_controller_status']['strategy'],
                    'speed_metrics': status['betting_speed'],
                    'comprehensive_analysis': status.get('analysis_cache', {}),
                    'performance': {
                        'response_time': status['session_stats']['response_time'],
                        'analysis_count': status['session_stats']['analysis_count'],
                        'bets_per_minute': status['betting_speed']['bets_per_minute']
                    }
                }
                
                # Update cache
                self.data_cache = ultra_fast_data
                self.cache_timestamp = time.time()
                
                # Emit to all clients
                socketio.emit('ultra_fast_update', ultra_fast_data)
                
                # Calculate update time
                update_time = time.time() - start_time
                
                # Print speed metrics
                if status['session_stats']['analysis_count'] % 20 == 0:
                    print(f"⚡ Update time: {update_time*1000:.2f}ms | Clients connected")
                
                # Ultra-fast sleep
                time.sleep(self.update_interval)
                
            except Exception as e:
                print(f"Ultra-fast update error: {e}")
                time.sleep(0.1)
    
    def _format_last_result(self, status):
        """Format last result for ultra-fast display"""
        recent_results = self.bot.result_collector.get_recent_results(1)
        if recent_results:
            result = recent_results[0]
            return {
                'number': result.number,
                'type': self._get_result_type(result.number),
                'timestamp': datetime.now().strftime("%H:%M:%S.%f")[:-3],  # Milliseconds
                'color': self._get_color_name(result.number),
                'processed_time': status['session_stats']['response_time']
            }
        return None
    
    def _format_current_bet(self, status):
        """Format current bet for ultra-fast display"""
        active_bet = self.bot.betting_engine.get_active_bet_info()
        if active_bet:
            return {
                'stake': active_bet['stake'],
                'target': active_bet['target'],
                'timestamp': datetime.now().strftime("%H:%M:%S.%f")[:-3],
                'confidence': 0.85,  # Would come from actual analysis
                'pattern': 'ultra_fast'
            }
        return None
    
    def _get_recent_results(self):
        """Get recent results for ultra-fast display"""
        recent = self.bot.result_collector.get_recent_results(15)
        formatted = []
        for result in recent:
            formatted.append({
                'number': result.number,
                'type': self._get_result_type(result.number),
                'timestamp': datetime.now().strftime("%H:%M:%S.%f")[:-3],
                'color': self._get_color_name(result.number)
            })
        return formatted
    
    def _get_active_patterns(self, status):
        """Get active patterns for ultra-fast display"""
        analysis_cache = status.get('analysis_cache', {})
        patterns = []
        
        if analysis_cache.get('all_patterns'):
            for pattern in analysis_cache['all_patterns'][:3]:  # Top 3 patterns
                patterns.append({
                    'name': pattern['name'],
                    'target': pattern['target'],
                    'confidence': pattern['confidence'],
                    'reason': pattern['reason'],
                    'speed': 'ultra_fast'
                })
        
        return patterns
    
    def _get_result_type(self, number):
        """Get result type from number"""
        if number == 0:
            return 'zero'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def _get_color_name(self, number):
        """Get color name"""
        if number == 0:
            return 'GREEN'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'RED'
        else:
            return 'BLACK'
    
    def add_manual_result(self, result_data):
        """Add manual result ultra-fast"""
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
        """Change staking strategy ultra-fast"""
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
        """Emergency stop ultra-fast"""
        self.bot.emergency_stop()
        self.running = False

# Global ultra-fast bot instance
ultra_fast_web_bot = UltraFastWebBot()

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

@app.route('/ultra_fast')
def ultra_fast():
    """Ultra-fast dashboard page"""
    return render_template('ultra_fast.html')

@app.route('/api/status')
def api_status():
    """API endpoint for bot status"""
    status = ultra_fast_web_bot.bot.get_current_status()
    return jsonify({
        "running": ultra_fast_web_bot.running,
        "strategy": status['stake_controller_status']['strategy'],
        "session_stats": status['session_stats'],
        "risk_assessment": status['stake_controller_status']['risk_assessment'],
        "speed_metrics": status['betting_speed'],
        "performance": status['performance']
    })

@app.route('/api/start', methods=['POST'])
def api_start():
    """API endpoint to start ultra-fast bot"""
    try:
        success = ultra_fast_web_bot.start_ultra_fast_web_mode()
        if success:
            return jsonify({"success": True, "message": "Ultra-fast bot started successfully"})
        else:
            return jsonify({"success": False, "message": "Bot is already running"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/stop', methods=['POST'])
def api_stop():
    """API endpoint to stop ultra-fast bot"""
    try:
        success = ultra_fast_web_bot.stop_ultra_fast_web_mode()
        if success:
            return jsonify({"success": True, "message": "Ultra-fast bot stopped successfully"})
        else:
            return jsonify({"success": False, "message": "Bot is not running"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/manual_result', methods=['POST'])
def api_manual_result():
    """API endpoint to add manual result"""
    try:
        data = request.get_json()
        success = ultra_fast_web_bot.add_manual_result(data)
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
        success = ultra_fast_web_bot.change_strategy(strategy)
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
        ultra_fast_web_bot.emergency_stop()
        return jsonify({"success": True, "message": "Emergency stop activated"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/speed_metrics')
def api_speed_metrics():
    """Get ultra-fast speed metrics"""
    try:
        metrics = ultra_fast_web_bot.bot.get_speed_metrics()
        return jsonify({
            "success": True,
            "speed_metrics": metrics
        })
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/comprehensive_analysis')
def api_comprehensive_analysis():
    """Get comprehensive real-time analysis"""
    try:
        analysis = ultra_fast_web_bot.bot.pattern_detector.get_comprehensive_analysis()
        return jsonify({
            "success": True,
            "analysis": analysis
        })
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

# Socket.IO events
@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    print('🚀 Client connected to ultra-fast bot interface')
    emit('connected', {'message': 'Connected to Ultra-Fast Betika Bot'})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print('Client disconnected from ultra-fast bot interface')

@socketio.on('get_status')
def handle_get_status():
    """Handle status request"""
    status = ultra_fast_web_bot.bot.get_current_status()
    emit('ultra_fast_status_update', status)

@socketio.on('request_analysis')
def handle_request_analysis():
    """Handle analysis request"""
    analysis = ultra_fast_web_bot.bot.pattern_detector.get_comprehensive_analysis()
    emit('comprehensive_analysis', analysis)

if __name__ == '__main__':
    print("⚡ Starting Ultra-Fast Betika Bot Web Interface...")
    print("🚀 Features: Ultra-Fast Analysis, Real-Time Updates, Maximum Speed")
    print("📊 Update Rate: Every 200ms")
    print("🌐 Dashboard will be available at: http://localhost:5000")
    
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
