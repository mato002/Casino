"""
Chrome Web Interface with Real Browser Automation
Web interface for Chrome-based betting bot
"""

from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
import threading
import time
import json
from datetime import datetime

from casino_bot.core.chrome_betting_bot import ChromeBettingBot, ChromeWebInterface
from casino_bot.controllers.smart_stake_controller import StakingStrategy

app = Flask(__name__)
app.config['SECRET_KEY'] = 'chrome_bot_secret'
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

class ChromeWebBot:
    def __init__(self):
        self.chrome_bot = None
        self.chrome_interface = ChromeWebInterface()
        self.running = False
        self.update_thread = None
        
        # Chrome-specific metrics
        self.chrome_metrics = {
            'browser_status': 'inactive',
            'login_status': 'logged_out',
            'current_url': None,
            'last_screenshot': None,
            'automation_active': False,
            'bet_placements': 0,
            'chrome_response_time': 0
        }
        
        print("🌐 Chrome Web Interface initialized")
    
    def start_chrome_web_mode(self, username: str = None, password: str = None, headless: bool = False):
        """Start Chrome bot in web mode"""
        if self.running:
            return False
        
        try:
            self.chrome_bot = ChromeBettingBot(headless=headless, username=username, password=password)
            
            # Start Chrome bot
            result = self.chrome_bot.start_chrome_bot()
            
            if result['success']:
                self.running = True
                
                # Start update thread
                self.update_thread = threading.Thread(target=self._chrome_updates, daemon=True)
                self.update_thread.start()
                
                print("🌐 Chrome Web Interface started successfully")
                return True
            else:
                print(f"❌ Chrome Web Interface failed: {result['message']}")
                return False
                
        except Exception as e:
            print(f"❌ Chrome Web Interface error: {e}")
            return False
    
    def stop_chrome_web_mode(self):
        """Stop Chrome web mode"""
        self.running = False
        
        if self.chrome_bot:
            self.chrome_bot.stop_chrome_bot()
            self.chrome_bot = None
        
        if self.update_thread:
            self.update_thread.join(timeout=5)
        
        print("🔒 Chrome Web Interface stopped")
        return True
    
    def _chrome_updates(self):
        """Chrome-specific real-time updates"""
        print("🌐 Chrome update loop started")
        
        while self.running:
            try:
                if self.chrome_bot and self.chrome_bot.running:
                    # Get Chrome status
                    status = self.chrome_bot.get_chrome_status()
                    
                    # Update Chrome metrics
                    self.chrome_metrics.update({
                        'browser_status': 'active' if status['chrome_status']['driver_active'] else 'inactive',
                        'login_status': 'logged_in' if status['logged_in'] else 'logged_out',
                        'current_url': status['chrome_status']['current_url'],
                        'automation_active': status['running'],
                        'bet_placements': status['metrics']['total_bets_placed'],
                        'chrome_response_time': status['metrics']['chrome_response_time']
                    })
                    
                    # Prepare Chrome data
                    chrome_data = {
                        'timestamp': time.time(),
                        'chrome_status': status,
                        'chrome_metrics': self.chrome_metrics,
                        'browser_active': status['chrome_status']['driver_active'],
                        'logged_in': status['logged_in'],
                        'current_page': {
                            'url': status['chrome_status']['current_url'],
                            'title': 'Betika' if status['chrome_status']['current_url'] else 'Unknown'
                        },
                        'betting_metrics': status['metrics'],
                        'automation_features': {
                            'real_browser': True,
                            'chrome_automation': True,
                            'screenshot_capability': True,
                            'human_like_behavior': True,
                            'direct_bet_placement': True
                        }
                    }
                    
                    # Emit to clients
                    socketio.emit('chrome_update', chrome_data)
                
                time.sleep(1)  # Update every second
                
            except Exception as e:
                print(f"❌ Chrome update error: {e}")
                time.sleep(2)
    
    def login_to_betika(self, username: str, password: str) -> Dict:
        """Login to Betika via Chrome"""
        try:
            if not self.chrome_bot:
                return {'success': False, 'message': 'Chrome bot not started'}
            
            if self.chrome_bot.logged_in:
                return {'success': False, 'message': 'Already logged in'}
            
            result = self.chrome_bot.chrome.login_to_betika(username, password)
            
            if result['success']:
                self.chrome_bot.logged_in = True
                self.chrome_bot.username = username
                
                # Navigate to casino
                self.chrome_bot.chrome.navigate_to_casino()
                
                # Find and open roulette game
                games = self.chrome_bot.chrome.find_roulette_games()
                if games:
                    self.chrome_bot.chrome.open_roulette_game(games[0])
                
                print(f"✅ Logged in as {username}")
            
            return result
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def place_chrome_bet(self, target: str, stake: float) -> Dict:
        """Place bet via Chrome automation"""
        try:
            if not self.chrome_bot or not self.chrome_bot.logged_in:
                return {'success': False, 'message': 'Not logged in'}
            
            result = self.chrome_bot.manual_bet(target, stake)
            
            if result['success']:
                self.chrome_metrics['bet_placements'] += 1
                print(f"💰 Chrome bet placed: {stake} KSh on {target}")
            
            return result
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def get_chrome_balance(self) -> Dict:
        """Get balance via Chrome"""
        try:
            if not self.chrome_bot or not self.chrome_bot.logged_in:
                return {'success': False, 'message': 'Not logged in'}
            
            return self.chrome_bot.get_chrome_balance()
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def take_chrome_screenshot(self) -> Dict:
        """Take screenshot via Chrome"""
        try:
            if not self.chrome_bot:
                return {'success': False, 'message': 'Chrome bot not active'}
            
            filename = self.chrome_bot.take_debug_screenshot()
            
            if filename:
                self.chrome_metrics['last_screenshot'] = filename
                return {'success': True, 'filename': filename}
            else:
                return {'success': False, 'message': 'Screenshot failed'}
                
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def get_page_info(self) -> Dict:
        """Get current page information"""
        try:
            if not self.chrome_bot:
                return {'success': False, 'message': 'Chrome bot not active'}
            
            return self.chrome_bot.get_page_info()
            
        except Exception as e:
            return {'success': False, 'message': str(e)}
    
    def navigate_to_url(self, url: str) -> Dict:
        """Navigate to specific URL"""
        try:
            if not self.chrome_bot or not self.chrome_bot.chrome.driver:
                return {'success': False, 'message': 'Chrome driver not active'}
            
            self.chrome_bot.chrome.driver.get(url)
            time.sleep(3)
            
            return {'success': True, 'message': f'Navigated to {url}'}
            
        except Exception as e:
            return {'success': False, 'message': str(e)}

# Global Chrome bot instance
chrome_web_bot = ChromeWebBot()

# Routes
@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('index.html')

@app.route('/chrome')
def chrome():
    """Chrome dashboard page"""
    return render_template('chrome.html')

@app.route('/api/chrome/status')
def api_chrome_status():
    """API endpoint for Chrome bot status"""
    if chrome_web_bot.chrome_bot:
        status = chrome_web_bot.chrome_bot.get_chrome_status()
        return jsonify({
            "running": chrome_web_bot.running,
            "chrome_status": status,
            "chrome_metrics": chrome_web_bot.chrome_metrics
        })
    else:
        return jsonify({
            "running": False,
            "chrome_status": None,
            "chrome_metrics": chrome_web_bot.chrome_metrics
        })

@app.route('/api/chrome/start', methods=['POST'])
def api_chrome_start():
    """API endpoint to start Chrome bot"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        headless = data.get('headless', False)
        
        success = chrome_web_bot.start_chrome_web_mode(username, password, headless)
        
        if success:
            return jsonify({"success": True, "message": "Chrome bot started successfully"})
        else:
            return jsonify({"success": False, "message": "Chrome bot start failed"})
            
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/chrome/stop', methods=['POST'])
def api_chrome_stop():
    """API endpoint to stop Chrome bot"""
    try:
        success = chrome_web_bot.stop_chrome_web_mode()
        
        if success:
            return jsonify({"success": True, "message": "Chrome bot stopped successfully"})
        else:
            return jsonify({"success": False, "message": "Chrome bot not running"})
            
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/chrome/login', methods=['POST'])
def api_chrome_login():
    """API endpoint to login to Betika"""
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({"success": False, "message": "Username and password required"})
        
        result = chrome_web_bot.login_to_betika(username, password)
        return jsonify(result)
        
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/chrome/bet', methods=['POST'])
def api_chrome_bet():
    """API endpoint to place bet via Chrome"""
    try:
        data = request.get_json()
        target = data.get('target')
        stake = data.get('stake', 100)
        
        if not target:
            return jsonify({"success": False, "message": "Target is required"})
        
        result = chrome_web_bot.place_chrome_bet(target, stake)
        return jsonify(result)
        
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/chrome/balance')
def api_chrome_balance():
    """API endpoint to get balance via Chrome"""
    try:
        result = chrome_web_bot.get_chrome_balance()
        return jsonify(result)
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/chrome/screenshot', methods=['POST'])
def api_chrome_screenshot():
    """API endpoint to take screenshot"""
    try:
        result = chrome_web_bot.take_chrome_screenshot()
        return jsonify(result)
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/chrome/page_info')
def api_chrome_page_info():
    """API endpoint to get page information"""
    try:
        result = chrome_web_bot.get_page_info()
        return jsonify(result)
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/chrome/navigate', methods=['POST'])
def api_chrome_navigate():
    """API endpoint to navigate to URL"""
    try:
        data = request.get_json()
        url = data.get('url')
        
        if not url:
            return jsonify({"success": False, "message": "URL is required"})
        
        result = chrome_web_bot.navigate_to_url(url)
        return jsonify(result)
        
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/chrome/pause', methods=['POST'])
def api_chrome_pause():
    """API endpoint to pause Chrome bot"""
    try:
        if chrome_web_bot.chrome_bot:
            chrome_web_bot.chrome_bot.pause_bot()
            return jsonify({"success": True, "message": "Chrome bot paused"})
        else:
            return jsonify({"success": False, "message": "Chrome bot not active"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

@app.route('/api/chrome/resume', methods=['POST'])
def api_chrome_resume():
    """API endpoint to resume Chrome bot"""
    try:
        if chrome_web_bot.chrome_bot:
            chrome_web_bot.chrome_bot.resume_bot()
            return jsonify({"success": True, "message": "Chrome bot resumed"})
        else:
            return jsonify({"success": False, "message": "Chrome bot not active"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

# Socket.IO events
@socketio.on('connect')
def handle_connect():
    """Handle client connection"""
    print('🌐 Client connected to Chrome bot interface')
    emit('chrome_connected', {'message': 'Connected to Chrome Betika Bot'})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle client disconnection"""
    print('Client disconnected from Chrome bot interface')

@socketio.on('get_chrome_status')
def handle_get_chrome_status():
    """Handle Chrome status request"""
    if chrome_web_bot.chrome_bot:
        status = chrome_web_bot.chrome_bot.get_chrome_status()
        emit('chrome_status_update', status)
    else:
        emit('chrome_status_update', {'running': False})

@socketio.on('request_chrome_screenshot')
def handle_request_chrome_screenshot():
    """Handle screenshot request"""
    result = chrome_web_bot.take_chrome_screenshot()
    emit('chrome_screenshot_result', result)

@socketio.on('chrome_manual_bet')
def handle_chrome_manual_bet(data):
    """Handle manual Chrome bet request"""
    target = data.get('target')
    stake = data.get('stake', 100)
    
    result = chrome_web_bot.place_chrome_bet(target, stake)
    emit('chrome_bet_result', result)

if __name__ == '__main__':
    print("🌐 Starting Chrome Betika Bot Web Interface...")
    print("🚀 Features: Real Browser Automation, Chrome WebDriver, Direct Bet Placement")
    print("📊 Dashboard will be available at: http://localhost:5000/chrome")
    print("🌐 Chrome Interface: http://localhost:5000")
    
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)
