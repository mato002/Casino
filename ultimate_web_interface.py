"""
Ultimate Web Interface - No Limitations
Maximum performance with unlimited features
"""

from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import threading
import time
import json
import asyncio
from datetime import datetime
import psutil
import GPUtil

from casino_bot.core.ultimate_betting_bot import UltimateBettingBot
from casino_bot.controllers.smart_stake_controller import StakingStrategy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ultimate_bot_secret'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

class UltimateWebBot:
    def __init__(self):
        self.bot = UltimateBettingBot()
        self.running = False
        self.bot_thread = None
        self.update_thread = None
        
        # Ultimate performance tracking
        self.performance_stats = {
            'requests_per_second': 0,
            'response_time_ms': 0,
            'cpu_usage': 0,
            'memory_usage': 0,
            'gpu_usage': 0,
            'active_connections': 0,
            'data_throughput': 0
        }
        
        # Real-time data cache
        self.ultimate_cache = {}
        self.cache_timestamp = 0
        self.update_interval = 0.05  # 50ms updates
        
        print("🚀 Ultimate Web Interface initialized")
    
    def start_ultimate_web_mode(self):
        """Start ultimate web mode"""
        if self.running:
            return False
        
        self.running = True
        
        # Start ultimate bot
        bot_thread = threading.Thread(target=self.bot.start_ultimate_mode, daemon=True)
        bot_thread.start()
        
        # Start ultra-fast updates
        self.update_thread = threading.Thread(target=self._ultimate_updates, daemon=True)
        self.update_thread.start()
        
        return True
    
    def stop_ultimate_web_mode(self):
        """Stop ultimate web mode"""
        self.running = False
        self.bot.stop_ultimate_mode()
        if self.update_thread:
            self.update_thread.join(timeout=1)
        return True
    
    def _ultimate_updates(self):
        """Ultimate real-time updates"""
        print("🚀 Ultimate update loop started")
        
        while self.running:
            try:
                start_time = time.time()
                
                # Get ultimate status
                status = self.bot.get_ultimate_status()
                
                # Get system performance
                system_stats = self._get_system_performance()
                
                # Prepare ultimate data
                ultimate_data = {
                    'timestamp': time.time(),
                    'bot_status': status,
                    'system_performance': system_stats,
                    'web_performance': self.performance_stats,
                    'cache_info': {
                        'cache_size': len(self.ultimate_cache),
                        'cache_timestamp': self.cache_timestamp,
                        'update_interval': self.update_interval
                    },
                    'features': {
                        'real_time_updates': True,
                        'unlimited_betting': True,
                        'multi_account': True,
                        'ml_patterns': True,
                        'arbitrage': True,
                        'risk_management': True
                    }
                }
                
                # Update cache
                self.ultimate_cache = ultimate_data
                self.cache_timestamp = time.time()
                
                # Emit to all clients
                socketio.emit('ultimate_update', ultimate_data)
                
                # Calculate performance metrics
                update_time = time.time() - start_time
                self.performance_stats['response_time_ms'] = update_time * 1000
                
                # Ultimate speed - minimal delay
                time.sleep(self.update_interval)
                
            except Exception as e:
                print(f"❌ Ultimate update error: {e}")
                time.sleep(0.1)
    
    def _get_system_performance(self) -> Dict:
        """Get system performance metrics"""
        try:
            # CPU usage
            cpu_usage = psutil.cpu_percent(interval=None)
            
            # Memory usage
            memory = psutil.virtual_memory()
            memory_usage = memory.percent
            
            # GPU usage (if available)
            gpu_usage = 0
            try:
                gpus = GPUtil.getGPUs()
                if gpus:
                    gpu_usage = gpus[0].load * 100
            except:
                pass
            
            # Network stats
            network = psutil.net_io_counters()
            
            return {
                'cpu_usage': cpu_usage,
                'memory_usage': memory_usage,
                'memory_total_gb': memory.total / (1024**3),
                'memory_used_gb': memory.used / (1024**3),
                'gpu_usage': gpu_usage,
                'network_bytes_sent': network.bytes_sent,
                'network_bytes_recv': network.bytes_recv,
                'active_threads': threading.active_count(),
                'process_count': len(psutil.pids())
            }
            
        except Exception as e:
            print(f"❌ System performance error: {e}")
            return {}
    
    def add_manual_result(self, result_data):
        """Add manual result"""
        try:
            if 'number' in result_data:
                number = int(result_data['number'])
                self.bot.manual_add_result(number)
                return True
            elif 'type' in result_data:
                # Convert type to number
                result_type = result_data['type'].lower()
                import random
                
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
        """Emergency stop"""
        self.bot.emergency_stop()
        self.running = False

# Global ultimate bot instance
ultimate_web_bot = UltimateWebBot()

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

@app.route('/ultimate')
def ultimate():
    """Ultimate dashboard page"""
    return render_template('ultimate.html')

@app.route('/api/status')
def api_status():
    """API endpoint for bot status"""
    status = ultimate_web_bot.bot.get_ultimate_status()
    return jsonify({
        "running": ultimate_web_bot.running,
        "ultimate_mode": status['ultimate_mode'],
        "metrics": status['metrics'],
        "accounts": status['accounts'],
        "features": status['features']
    })

@app.route('/api/start', methods=['POST'])
def api_start():
    """API endpoint to start ultimate bot"""
    try:
        success = ultimate_web_bot.start_ultimate_web_mode()
        if success:
            return jsonify({"success": True, "message": "Ultimate bot started successfully"})
        else:
            return jsonify({"success": False, "message": "Bot is already running"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/stop', methods=['POST'])
def api_stop():
    """API endpoint to stop ultimate bot"""
    try:
        success = ultimate_web_bot.stop_ultimate_web_mode()
        if success:
            return jsonify({"success": True, "message": "Ultimate bot stopped successfully"})
        else:
            return jsonify({"success": False, "message": "Bot is not running"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/manual_result', methods=['POST'])
def api_manual_result():
    """API endpoint to add manual result"""
    try:
        data = request.get_json()
        success = ultimate_web_bot.add_manual_result(data)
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
        success = ultimate_web_bot.change_strategy(strategy)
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
        ultimate_web_bot.emergency_stop()
        return jsonify({"success": True, "message": "Emergency stop activated"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/system_performance')
def api_system_performance():
    """Get system performance metrics"""
    try:
        performance = ultimate_web_bot._get_system_performance()
        return jsonify({
            "success": True,
            "performance": performance
        })
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/ultimate_metrics')
def api_ultimate_metrics():
    """Get ultimate performance metrics"""
    try:
        status = ultimate_web_bot.bot.get_ultimate_status()
        return jsonify({
            "success": True,
            "metrics": status['metrics'],
            "config": status['config'],
            "pattern_performance": status['pattern_performance']
        })
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/create_account', methods=['POST'])
def api_create_account():
    """Create new account"""
    try:
        data = request.get_json()
        username = data.get('username', f'bot_{int(time.time())}')
        password = data.get('password', f'pass_{int(time.time())}')
        balance = data.get('balance', 10000)
        
        account_id = ultimate_web_bot.bot.betting_engine.create_account(
            username, password, balance
        )
        
        if account_id:
            return jsonify({
                "success": True,
                "account_id": account_id,
                "message": f"Account {username} created successfully"
            })
        else:
            return jsonify({"success": False, "message": "Account creation failed"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/accounts')
def api_accounts():
    """Get all accounts"""
    try:
        accounts = ultimate_web_bot.bot.betting_engine.get_comprehensive_status()
        return jsonify({
            "success": True,
            "accounts": accounts['accounts']
        })
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

# Socket.IO events
@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    ultimate_web_bot.performance_stats['active_connections'] += 1
    print('🚀 Client connected to ultimate bot interface')
    emit('connected', {'message': 'Connected to Ultimate Betika Bot'})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    ultimate_web_bot.performance_stats['active_connections'] -= 1
    print('Client disconnected from ultimate bot interface')

@socketio.on('get_status')
def handle_get_status():
    """Handle status request"""
    status = ultimate_web_bot.bot.get_ultimate_status()
    emit('ultimate_status_update', status)

@socketio.on('request_ultimate_analysis')
def handle_request_ultimate_analysis():
    """Handle ultimate analysis request"""
    try:
        recent_results = ultimate_web_bot.bot.result_collector.get_recent_results(100)
        if len(recent_results) >= 3:
            analysis = ultimate_web_bot.bot.pattern_detector.adaptive_analyze(recent_results)
            emit('ultimate_analysis', analysis)
    except Exception as e:
        emit('error', {'message': str(e)})

@socketio.on('performance_test')
def handle_performance_test():
    """Handle performance test"""
    start_time = time.time()
    
    # Simulate intensive computation
    import random
    for _ in range(100000):
        random.random()
    
    end_time = time.time()
    duration = (end_time - start_time) * 1000
    
    emit('performance_result', {
        'duration_ms': duration,
        'timestamp': time.time()
    })

if __name__ == '__main__':
    print("🚀 Starting Ultimate Betika Bot Web Interface...")
    print("⚡ Features: Unlimited Betting, Multi-Account, ML Patterns, Real-Time API")
    print("📊 Update Rate: Every 50ms")
    print("🌐 Dashboard will be available at: http://localhost:5000")
    print("🎯 NO LIMITATIONS MODE ACTIVATED")
    
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
