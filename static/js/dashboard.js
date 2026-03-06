// Betika Bot Dashboard JavaScript

let socket;
let botRunning = false;

// Initialize socket connection
function initSocket() {
    socket = io();
    
    socket.on('connect', function() {
        console.log('Connected to Betika Bot server');
        updateConnectionStatus(true);
    });
    
    socket.on('disconnect', function() {
        console.log('Disconnected from server');
        updateConnectionStatus(false);
    });
    
    socket.on('bot_update', function(data) {
        updateDashboard(data);
    });
    
    socket.on('connected', function(data) {
        console.log(data.message);
    });
}

// Update dashboard with real-time data
function updateDashboard(data) {
    // Update last result
    updateLastResult(data.last_result);
    
    // Update current bet
    updateCurrentBet(data.current_bet);
    
    // Update session stats
    updateSessionStats(data.session_stats);
    
    // Update stake status
    updateStakeStatus(data.stake_status);
    
    // Update recent results
    updateRecentResults(data.recent_results);
    
    // Update active patterns
    updateActivePatterns(data.active_patterns);
}

// Update last result display
function updateLastResult(result) {
    const display = document.getElementById('lastResultDisplay');
    const timestamp = document.getElementById('resultTimestamp');
    
    if (result && result.number !== null) {
        let colorClass = 'number-red';
        let colorName = 'RED';
        
        if (result.number === 0) {
            colorClass = 'number-green';
            colorName = 'GREEN';
        } else if ([2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35].includes(result.number)) {
            colorClass = 'number-black';
            colorName = 'BLACK';
        }
        
        display.innerHTML = `
            <div class="fade-in">
                <div class="result-number ${colorClass}">${result.number}</div>
                <div class="result-type">${colorName}</div>
            </div>
        `;
        
        timestamp.textContent = `Time: ${result.timestamp}`;
    } else {
        display.innerHTML = '<div class="no-result">Waiting for result...</div>';
        timestamp.textContent = '';
    }
}

// Update current bet display
function updateCurrentBet(bet) {
    const display = document.getElementById('currentBetDisplay');
    
    if (bet) {
        display.innerHTML = `
            <div class="current-bet slide-in">
                <div class="bet-amount">${bet.stake} KSh</div>
                <div class="bet-target">Betting on: ${bet.target.toUpperCase()}</div>
                <div class="text-muted small">Placed at: ${bet.timestamp}</div>
            </div>
        `;
    } else {
        display.innerHTML = '<p class="text-muted">No active bet</p>';
    }
}

// Update session statistics
function updateSessionStats(stats) {
    document.getElementById('totalBets').textContent = stats.total_bets || 0;
    document.getElementById('wins').textContent = stats.wins || 0;
    document.getElementById('losses').textContent = stats.losses || 0;
    
    const profitElement = document.getElementById('totalProfit');
    const profit = stats.total_profit || 0;
    profitElement.textContent = `${profit >= 0 ? '+' : ''}${profit} KSh`;
    
    // Color code profit
    if (profit > 0) {
        profitElement.className = 'stat-value-lg text-success';
    } else if (profit < 0) {
        profitElement.className = 'stat-value-lg text-danger';
    } else {
        profitElement.className = 'stat-value-lg';
    }
}

// Update stake status
function updateStakeStatus(status) {
    const display = document.getElementById('stakeStatus');
    if (status) {
        display.innerHTML = `<p class="mb-0"><strong>${status}</strong></p>`;
    }
}

// Update recent results
function updateRecentResults(results) {
    const display = document.getElementById('recentResults');
    
    if (results && results.length > 0) {
        let html = '';
        results.forEach(result => {
            if (result.number !== null) {
                let colorClass = 'red';
                if (result.number === 0) {
                    colorClass = 'green';
                } else if ([2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35].includes(result.number)) {
                    colorClass = 'black';
                }
                
                html += `<div class="result-chip ${colorClass}" title="${result.type}">${result.number}</div>`;
            }
        });
        display.innerHTML = html;
    } else {
        display.innerHTML = '<p class="text-muted">No results yet</p>';
    }
}

// Update active patterns
function updateActivePatterns(patterns) {
    const display = document.getElementById('activePatterns');
    
    if (patterns && patterns.length > 0) {
        let html = '';
        patterns.forEach(pattern => {
            const confidenceClass = pattern.confidence === 'high' ? 'pattern-high' : 'pattern-medium';
            html += `<div class="pattern-item ${confidenceClass}">
                <i class="fas fa-brain"></i> ${pattern.name.replace('_', ' ').toUpperCase()}
                <br><small>Bet: ${pattern.target}</small>
            </div>`;
        });
        display.innerHTML = html;
    } else {
        display.innerHTML = '<p class="text-muted">No patterns detected</p>';
    }
}

// Update connection status
function updateConnectionStatus(connected) {
    const statusElement = document.getElementById('botStatus');
    if (connected) {
        statusElement.textContent = 'Connected';
        statusElement.className = 'bot-running';
    } else {
        statusElement.textContent = 'Disconnected';
        statusElement.className = 'bot-stopped';
    }
}

// Bot control functions
function startBot() {
    fetch('/api/start', { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                botRunning = true;
                document.getElementById('botToggle').checked = true;
                showNotification('Bot started successfully!', 'success');
            } else {
                showNotification(data.message, 'warning');
            }
        })
        .catch(error => {
            showNotification('Error starting bot', 'danger');
        });
}

function stopBot() {
    fetch('/api/stop', { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                botRunning = false;
                document.getElementById('botToggle').checked = false;
                showNotification('Bot stopped', 'info');
            }
        })
        .catch(error => {
            showNotification('Error stopping bot', 'danger');
        });
}

function resetSession() {
    if (confirm('Are you sure you want to reset the session? This will clear all statistics.')) {
        location.reload();
    }
}

// Manual result entry
function addManualResult() {
    const input = document.getElementById('manualInput');
    const value = input.value.trim().toLowerCase();
    
    if (!value) {
        showNotification('Please enter a result', 'warning');
        return;
    }
    
    let resultData = {};
    
    // Check if it's a number
    if (!isNaN(value) && value >= 0 && value <= 36) {
        resultData = { number: parseInt(value) };
    } else {
        // Check if it's a valid color/type
        const validTypes = ['red', 'black', 'odd', 'even', 'low', 'high', 'zero'];
        if (validTypes.includes(value)) {
            resultData = { type: value };
        } else {
            showNotification('Invalid result. Use numbers 0-36 or colors/types', 'danger');
            return;
        }
    }
    
    // Send to server
    fetch('/api/manual_result', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(resultData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            input.value = '';
            showNotification('Result added successfully', 'success');
        } else {
            showNotification('Error adding result', 'danger');
        }
    })
    .catch(error => {
        showNotification('Error adding result', 'danger');
    });
}

// Quick add buttons
function quickAddResult(type) {
    const resultData = { type: type };
    
    fetch('/api/manual_result', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(resultData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification(`${type.charAt(0).toUpperCase() + type.slice(1)} result added`, 'success');
        } else {
            showNotification('Error adding result', 'danger');
        }
    })
    .catch(error => {
        showNotification('Error adding result', 'danger');
    });
}

// Show notification
function showNotification(message, type) {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    notification.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(notification);
    
    // Auto remove after 3 seconds
    setTimeout(() => {
        if (notification.parentNode) {
            notification.remove();
        }
    }, 3000);
}

// Bot toggle handler
document.getElementById('botToggle').addEventListener('change', function() {
    if (this.checked) {
        startBot();
    } else {
        stopBot();
    }
});

// Enter key handler for manual input
document.getElementById('manualInput').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        addManualResult();
    }
});

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initSocket();
    
    // Check initial bot status
    fetch('/api/status')
        .then(response => response.json())
        .then(data => {
            botRunning = data.running;
            document.getElementById('botToggle').checked = botRunning;
            if (botRunning) {
                document.getElementById('botStatus').textContent = 'Bot Running';
                document.getElementById('botStatus').className = 'bot-running';
            }
        })
        .catch(error => {
            console.log('Could not fetch bot status');
        });
});
