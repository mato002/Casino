// BETIKA PRO DASHBOARD - Professional Trading Interface

let socket;
let botRunning = false;
let sessionStartTime = null;
let performanceChart = null;
let distributionChart = null;
let hotColdChart = null;
let performanceData = {
    labels: [],
    wins: [],
    losses: [],
    profits: []
};
let distributionData = {
    red: 0,
    black: 0,
    zero: 0
};
let hotColdData = {
    hot: [],
    cold: []
};

// Initialize socket connection
function initSocket() {
    socket = io();
    
    socket.on('connect', function() {
        console.log('Connected to Betika Pro server');
        updateConnectionStatus(true);
        showNotification('Connected to Betika Pro Dashboard', 'success');
    });
    
    socket.on('disconnect', function() {
        console.log('Disconnected from server');
        updateConnectionStatus(false);
        showNotification('Disconnected from server', 'warning');
    });
    
    socket.on('bot_update', function(data) {
        console.log('Received bot update:', data);
        updateDashboard(data);
    });
    
    socket.on('connected', function(data) {
        console.log(data.message);
    });
}

// Update dashboard with real-time data
function updateDashboard(data) {
    console.log('Updating dashboard with data:', data);
    
    // Update last result with professional animation
    updateLastResult(data.last_result);
    
    // Update current position
    updateCurrentPosition(data.current_bet);
    
    // Update session statistics
    updateSessionStats(data.session_stats);
    
    // Update stake status
    updateStakeStatus(data.stake_status);
    
    // Update recent results timeline
    updateRecentResults(data.recent_results);
    
    // Update active patterns
    updateActivePatterns(data.active_patterns);
    
    // Update risk metrics
    updateRiskMetrics(data.session_stats);
    
    // Update performance chart
    updatePerformanceChart(data.session_stats);
    
    // Update advanced analytics
    updateAdvancedAnalytics(data.recent_results);
    
    // Update trading signals
    updateTradingSignals(data.active_patterns);
    
    // Update market overview
    updateMarketOverview(data.recent_results);
}

// Update last result with professional display
function updateLastResult(result) {
    const display = document.getElementById('lastResultDisplay');
    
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
                <div class="text-muted small mt-2">
                    <i class="fas fa-clock me-1"></i>${result.timestamp}
                </div>
            </div>
        `;
        
        // Add pulse animation
        setTimeout(() => {
            display.querySelector('.result-number').style.animation = 'resultPulse 2s ease-in-out infinite';
        }, 100);
    } else {
        display.innerHTML = `
            <div class="no-result">
                <i class="fas fa-spinner fa-spin"></i>
                <p>Waiting for next result...</p>
            </div>
        `;
    }
}

// Update current position display
function updateCurrentPosition(bet) {
    const display = document.getElementById('currentBetDisplay');
    
    if (bet) {
        display.innerHTML = `
            <div class="active-position slide-in">
                <div class="position-amount">KSh ${bet.stake}</div>
                <div class="position-target">
                    <i class="fas fa-chart-line me-2"></i>
                    BETTING ON: ${bet.target.toUpperCase()}
                </div>
                <div class="position-time">
                    <i class="fas fa-clock me-1"></i>
                    Placed at: ${bet.timestamp}
                </div>
            </div>
        `;
    } else {
        display.innerHTML = `
            <div class="no-position">
                <i class="fas fa-pause-circle"></i>
                <p>No active position</p>
            </div>
        `;
    }
}

// Update session statistics with professional calculations
function updateSessionStats(stats) {
    const totalBets = stats.total_bets || 0;
    const wins = stats.wins || 0;
    const losses = stats.losses || 0;
    const profit = stats.total_profit || 0;
    
    // Update basic stats
    document.getElementById('totalBets').textContent = totalBets;
    document.getElementById('wins').textContent = wins;
    document.getElementById('losses').textContent = losses;
    
    // Calculate and update win rate
    const winRate = totalBets > 0 ? ((wins / totalBets) * 100).toFixed(1) : 0;
    document.getElementById('winRate').textContent = `${winRate}%`;
    
    // Update profit with color coding
    const profitElement = document.getElementById('totalProfit');
    profitElement.textContent = `${profit >= 0 ? '+' : ''}${profit}`;
    
    // Color code based on performance
    if (profit > 0) {
        profitElement.style.color = '#00ff88';
        profitElement.style.textShadow = '0 0 10px rgba(0, 255, 136, 0.5)';
    } else if (profit < 0) {
        profitElement.style.color = '#ff4757';
        profitElement.style.textShadow = '0 0 10px rgba(255, 71, 87, 0.5)';
    } else {
        profitElement.style.color = '#ffffff';
        profitElement.style.textShadow = 'none';
    }
    
    // Update streak
    const streak = calculateStreak(wins, losses);
    document.getElementById('streak').textContent = streak;
    
    // Update current stake
    updateCurrentStake();
}

// Calculate win/loss streak
function calculateStreak(wins, losses) {
    // This is a simplified calculation - in real implementation, track actual streak
    const netWins = wins - losses;
    if (netWins > 0) return `+${netWins}`;
    else if (netWins < 0) return `${netWins}`;
    else return '0';
}

// Update current stake
function updateCurrentStake() {
    // This would come from the actual stake controller
    const currentStake = 10; // Placeholder
    document.getElementById('currentStake').textContent = currentStake;
}

// Update stake status
function updateStakeStatus(status) {
    if (status) {
        // Update stake display based on status
        const stakeElement = document.getElementById('currentStake');
        if (status.includes('No losses')) {
            stakeElement.style.color = '#00ff88';
        } else if (status.includes('consecutive losses')) {
            stakeElement.style.color = '#ff4757';
        }
    }
}

// Update recent results with timeline
function updateRecentResults(results) {
    const display = document.getElementById('recentResults');
    
    if (results && results.length > 0) {
        let html = '';
        results.forEach((result, index) => {
            if (result.number !== null) {
                let colorClass = 'red';
                if (result.number === 0) {
                    colorClass = 'green';
                } else if ([2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35].includes(result.number)) {
                    colorClass = 'black';
                }
                
                html += `<div class="result-chip ${colorClass}" title="${result.type} - ${result.timestamp}">${result.number}</div>`;
            }
        });
        display.innerHTML = html;
    } else {
        display.innerHTML = '<div class="text-muted">No results yet</div>';
    }
}

// Update active patterns with professional display
function updateActivePatterns(patterns) {
    const display = document.getElementById('activePatterns');
    
    if (patterns && patterns.length > 0) {
        let html = '';
        patterns.forEach(pattern => {
            const confidenceClass = pattern.confidence === 'high' ? 'pattern-high' : 'pattern-medium';
            const icon = pattern.confidence === 'high' ? 'fas fa-fire' : 'fas fa-chart-line';
            
            html += `
                <div class="pattern-item ${confidenceClass}">
                    <div class="pattern-name">
                        <i class="${icon} me-2"></i>
                        ${pattern.name.replace('_', ' ').toUpperCase()}
                    </div>
                    <div class="pattern-target">
                        TARGET: ${pattern.target ? pattern.target.toUpperCase() : 'NONE'}
                    </div>
                    <div class="text-muted small mt-1">
                        Confidence: ${pattern.confidence.toUpperCase()}
                    </div>
                </div>
            `;
        });
        display.innerHTML = html;
    } else {
        display.innerHTML = `
            <div class="text-muted text-center py-4">
                <i class="fas fa-search fa-2x mb-2"></i>
                <p>Analyzing patterns...</p>
            </div>
        `;
    }
}

// Update risk metrics
function updateRiskMetrics(stats) {
    const losses = stats.losses || 0;
    const consecutiveLosses = losses; // Simplified - track actual consecutive losses
    
    // Update consecutive losses
    document.getElementById('consecutiveLosses').textContent = consecutiveLosses;
    
    // Update risk level
    const riskLevel = document.getElementById('riskLevel');
    if (consecutiveLosses === 0) {
        riskLevel.className = 'risk-fill risk-low';
    } else if (consecutiveLosses <= 2) {
        riskLevel.className = 'risk-fill risk-medium';
    } else if (consecutiveLosses <= 4) {
        riskLevel.className = 'risk-fill risk-high';
    } else {
        riskLevel.className = 'risk-fill risk-critical';
    }
    
    // Update session time
    updateSessionTime();
}

// Update session time
function updateSessionTime() {
    if (!sessionStartTime) {
        sessionStartTime = new Date();
    }
    
    const now = new Date();
    const duration = Math.floor((now - sessionStartTime) / 1000);
    const minutes = Math.floor(duration / 60);
    const seconds = duration % 60;
    
    document.getElementById('sessionTime').textContent = 
        `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
}

// Initialize performance chart
function initPerformanceChart() {
    const ctx = document.getElementById('performanceChart').getContext('2d');
    performanceChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: performanceData.labels,
            datasets: [
                {
                    label: 'Wins',
                    data: performanceData.wins,
                    borderColor: '#00ff88',
                    backgroundColor: 'rgba(0, 255, 136, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'Losses',
                    data: performanceData.losses,
                    borderColor: '#ff4757',
                    backgroundColor: 'rgba(255, 71, 87, 0.1)',
                    tension: 0.4,
                    fill: true
                },
                {
                    label: 'Profit (KSh)',
                    data: performanceData.profits,
                    borderColor: '#ffc107',
                    backgroundColor: 'rgba(255, 193, 7, 0.1)',
                    tension: 0.4,
                    fill: true,
                    yAxisID: 'y1'
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: 'index',
                intersect: false,
            },
            plugins: {
                legend: {
                    display: true,
                    labels: {
                        color: '#ffffff',
                        font: {
                            size: 12
                        }
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(15, 15, 30, 0.9)',
                    titleColor: '#ffffff',
                    bodyColor: '#ffffff',
                    borderColor: 'rgba(255, 255, 255, 0.1)',
                    borderWidth: 1
                }
            },
            scales: {
                x: {
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)',
                        borderColor: 'rgba(255, 255, 255, 0.2)'
                    },
                    ticks: {
                        color: '#ffffff'
                    }
                },
                y: {
                    type: 'linear',
                    display: true,
                    position: 'left',
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)',
                        borderColor: 'rgba(255, 255, 255, 0.2)'
                    },
                    ticks: {
                        color: '#ffffff'
                    }
                },
                y1: {
                    type: 'linear',
                    display: true,
                    position: 'right',
                    grid: {
                        drawOnChartArea: false,
                    },
                    ticks: {
                        color: '#ffffff'
                    }
                }
            }
        }
    });
}

// Initialize distribution chart
function initDistributionChart() {
    const ctx = document.getElementById('distributionChart').getContext('2d');
    distributionChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Red', 'Black', 'Zero'],
            datasets: [{
                data: [distributionData.red, distributionData.black, distributionData.zero],
                backgroundColor: [
                    '#ff4757',
                    '#2f3542',
                    '#00ff88'
                ],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true,
                    position: 'bottom',
                    labels: {
                        color: '#ffffff',
                        font: {
                            size: 12
                        }
                    }
                }
            }
        }
    });
}

// Initialize hot/cold chart
function initHotColdChart() {
    const ctx = document.getElementById('hotColdChart').getContext('2d');
    hotColdChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Hot Numbers', 'Cold Numbers'],
            datasets: [{
                label: 'Frequency',
                data: [hotColdData.hot.length, hotColdData.cold.length],
                backgroundColor: [
                    'rgba(255, 71, 87, 0.6)',
                    'rgba(0, 255, 136, 0.6)'
                ],
                borderColor: [
                    '#ff4757',
                    '#00ff88'
                ],
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    },
                    ticks: {
                        color: '#ffffff'
                    }
                },
                x: {
                    grid: {
                        color: 'rgba(255, 255, 255, 0.1)'
                    },
                    ticks: {
                        color: '#ffffff'
                    }
                }
            }
        }
    });
}

// Update distribution chart
function updateDistributionChart() {
    if (distributionChart) {
        distributionChart.data.datasets[0].data = [distributionData.red, distributionData.black, distributionData.zero];
        distributionChart.update();
    }
}

// Update hot/cold chart
function updateHotColdChart() {
    if (hotColdChart) {
        hotColdChart.data.datasets[0].data = [hotColdData.hot.length, hotColdData.cold.length];
        hotColdChart.update();
    }
}

// Update performance chart
function updatePerformanceChart(stats) {
    const totalBets = stats.total_bets || 0;
    const wins = stats.wins || 0;
    const losses = stats.losses || 0;
    const profit = stats.total_profit || 0;
    
    // Add new data point
    const currentTime = new Date().toLocaleTimeString();
    
    // Keep only last 20 data points
    if (performanceData.labels.length >= 20) {
        performanceData.labels.shift();
        performanceData.wins.shift();
        performanceData.losses.shift();
        performanceData.profits.shift();
    }
    
    performanceData.labels.push(currentTime);
    performanceData.wins.push(wins);
    performanceData.losses.push(losses);
    performanceData.profits.push(profit);
    
    // Update chart
    if (performanceChart) {
        performanceChart.update();
    }
}

// Update advanced analytics
function updateAdvancedAnalytics(recentResults) {
    if (!recentResults || recentResults.length === 0) return;
    
    // Reset distribution data
    distributionData = { red: 0, black: 0, zero: 0 };
    hotColdData = { hot: [], cold: [] };
    
    // Count occurrences
    const numberCounts = {};
    recentResults.forEach(result => {
        if (result.number === 0) {
            distributionData.zero++;
        } else if ([1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36].includes(result.number)) {
            distributionData.red++;
        } else {
            distributionData.black++;
        }
        
        // Count individual numbers
        if (result.number !== null) {
            numberCounts[result.number] = (numberCounts[result.number] || 0) + 1;
        }
    });
    
    // Determine hot/cold numbers
    const sortedNumbers = Object.entries(numberCounts).sort((a, b) => b[1] - a[1]);
    hotColdData.hot = sortedNumbers.slice(0, 5).map(([num]) => parseInt(num));
    hotColdData.cold = sortedNumbers.slice(-5).map(([num]) => parseInt(num));
    
    // Update distribution chart
    updateDistributionChart();
    
    // Update hot/cold chart
    updateHotColdChart();
}

// Update trading signals
function updateTradingSignals(activePatterns) {
    const signalsContainer = document.getElementById('tradingSignals');
    
    if (!activePatterns || activePatterns.length === 0) {
        signalsContainer.innerHTML = `
            <div class="signal-item signal-neutral">
                <div class="signal-icon">
                    <i class="fas fa-circle"></i>
                </div>
                <div class="signal-content">
                    <div class="signal-title">WAITING FOR SIGNAL</div>
                    <div class="signal-desc">Analyzing market patterns...</div>
                    <div class="signal-time">${new Date().toLocaleTimeString()}</div>
                </div>
            </div>
        `;
        return;
    }
    
    // Get highest confidence pattern
    const bestPattern = activePatterns.reduce((best, current) => 
        (current.confidence === 'high' ? current : best), activePatterns[0]);
    
    const signalType = bestPattern.target === 'red' || bestPattern.target === 'dozen_1' ? 'signal-buy' : 'signal-sell';
    const signalIcon = bestPattern.target === 'red' || bestPattern.target === 'dozen_1' ? 'fa-arrow-up' : 'fa-arrow-down';
    const signalTitle = bestPattern.target === 'red' || bestPattern.target === 'dozen_1' ? 'BUY SIGNAL' : 'SELL SIGNAL';
    
    signalsContainer.innerHTML = `
        <div class="signal-item ${signalType}">
            <div class="signal-icon">
                <i class="fas ${signalIcon}"></i>
            </div>
            <div class="signal-content">
                <div class="signal-title">${signalTitle}</div>
                <div class="signal-desc">${bestPattern.name.replace('_', ' ').toUpperCase()}: ${bestPattern.target?.toUpperCase()}</div>
                <div class="signal-time">${new Date().toLocaleTimeString()}</div>
            </div>
        </div>
    `;
}

// Update market overview
function updateMarketOverview(recentResults) {
    if (!recentResults || recentResults.length < 3) return;
    
    // Calculate trend
    const last10 = recentResults.slice(-10);
    const redCount = last10.filter(r => r.number !== null && [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36].includes(r.number)).length;
    const blackCount = last10.filter(r => r.number !== null && [2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35].includes(r.number)).length;
    
    let trend = 'NEUTRAL';
    let trendClass = 'neutral';
    if (redCount > blackCount + 2) {
        trend = 'RED DOMINANT';
        trendClass = 'trend-up';
    } else if (blackCount > redCount + 2) {
        trend = 'BLACK DOMINANT';
        trendClass = 'trend-down';
    }
    
    // Calculate volatility
    const uniqueNumbers = new Set(last10.map(r => r.number)).size;
    let volatility = 'LOW';
    if (uniqueNumbers > 7) {
        volatility = 'HIGH';
    } else if (uniqueNumbers > 5) {
        volatility = 'MEDIUM';
    }
    
    // Calculate momentum
    const last3 = recentResults.slice(-3);
    const sameColorCount = last3.filter((r, i) => {
        if (i === 0) return false;
        const prevColor = last3[i-1].number === 0 ? 'zero' : 
            [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36].includes(last3[i-1].number) ? 'red' : 'black';
        const currColor = r.number === 0 ? 'zero' : 
            [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36].includes(r.number) ? 'red' : 'black';
        return prevColor === currColor;
    }).length;
    
    let momentum = 'STABLE';
    if (sameColorCount >= 2) {
        momentum = 'STRONG';
    } else if (sameColorCount === 1) {
        momentum = 'MODERATE';
    }
    
    // Update DOM
    document.getElementById('marketTrend').textContent = trend;
    document.getElementById('marketTrend').className = `market-value ${trendClass}`;
    document.getElementById('volatility').textContent = volatility;
    document.getElementById('momentum').textContent = momentum;
}

// Update connection status
function updateConnectionStatus(connected) {
    const statusElement = document.getElementById('botStatus');
    if (connected) {
        statusElement.textContent = 'ONLINE';
        statusElement.className = 'status-text bot-running';
    } else {
        statusElement.textContent = 'OFFLINE';
        statusElement.className = 'status-text bot-stopped';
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
                updateConnectionStatus(true);
                showNotification('Bot started successfully!', 'success');
                
                // Start session timer
                sessionStartTime = new Date();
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
                updateConnectionStatus(false);
                showNotification('Bot stopped', 'info');
            }
        })
        .catch(error => {
            showNotification('Error stopping bot', 'danger');
        });
}

function resetSession() {
    if (confirm('Are you sure you want to reset the session? This will clear all statistics.')) {
        sessionStartTime = null;
        location.reload();
    }
}

// Manual result entry with professional validation
function addManualResult() {
    const input = document.getElementById('manualInput');
    const value = input.value.trim().toLowerCase();
    
    if (!value) {
        showNotification('Please enter a result', 'warning');
        return;
    }
    
    let resultData = {};
    
    // Validate number input
    if (!isNaN(value) && value >= 0 && value <= 36) {
        resultData = { number: parseInt(value) };
    } else {
        // Validate color/type input
        const validTypes = ['red', 'black', 'odd', 'even', 'low', 'high', 'zero'];
        if (validTypes.includes(value)) {
            resultData = { type: value };
        } else {
            showNotification('Invalid result. Use numbers 0-36 or colors/types', 'danger');
            return;
        }
    }
    
    // Send to server with loading state
    const button = event.target;
    const originalText = button.innerHTML;
    button.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Adding...';
    button.disabled = true;
    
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
            
            // Add visual feedback
            input.style.borderColor = '#00ff88';
            setTimeout(() => {
                input.style.borderColor = '';
            }, 1000);
        } else {
            showNotification('Error adding result', 'danger');
        }
    })
    .catch(error => {
        showNotification('Error adding result', 'danger');
    })
    .finally(() => {
        button.innerHTML = originalText;
        button.disabled = false;
    });
}

// Quick add buttons with animations
function quickAddResult(type) {
    const resultData = { type: type };
    
    // Add button animation
    event.target.style.transform = 'scale(0.95)';
    setTimeout(() => {
        event.target.style.transform = '';
    }, 100);
    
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

// Professional toast notifications
function showNotification(message, type = 'info') {
    const toastContainer = document.getElementById('toastContainer');
    
    const toastId = 'toast-' + Date.now();
    const iconMap = {
        'success': 'fas fa-check-circle',
        'danger': 'fas fa-exclamation-circle',
        'warning': 'fas fa-exclamation-triangle',
        'info': 'fas fa-info-circle'
    };
    
    const toast = document.createElement('div');
    toast.className = 'toast align-items-center border-0';
    toast.setAttribute('role', 'alert');
    toast.setAttribute('aria-live', 'assertive');
    toast.setAttribute('aria-atomic', 'true');
    toast.id = toastId;
    
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">
                <i class="${iconMap[type]} me-2"></i>
                ${message}
            </div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;
    
    toastContainer.appendChild(toast);
    
    const bsToast = new bootstrap.Toast(toast, {
        autohide: true,
        delay: 4000
    });
    
    bsToast.show();
    
    // Remove from DOM after hidden
    toast.addEventListener('hidden.bs.toast', () => {
        toast.remove();
    });
}

// Toggle fullscreen
function toggleFullscreen() {
    if (!document.fullscreenElement) {
        document.documentElement.requestFullscreen();
    } else {
        document.exitFullscreen();
    }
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

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + Enter to submit
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        const input = document.getElementById('manualInput');
        if (input.value.trim()) {
            addManualResult();
        }
    }
    
    // Space to start/stop bot when not in input
    if (e.key === ' ' && document.activeElement.tagName !== 'INPUT') {
        e.preventDefault();
        const toggle = document.getElementById('botToggle');
        toggle.checked = !toggle.checked;
        toggle.dispatchEvent(new Event('change'));
    }
    
    // Escape to reset session
    if (e.key === 'Escape' && e.shiftKey) {
        resetSession();
    }
});

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initSocket();
    initPerformanceChart();
    initDistributionChart();
    initHotColdChart();
    
    // Check initial bot status
    fetch('/api/status')
        .then(response => response.json())
        .then(data => {
            botRunning = data.running;
            document.getElementById('botToggle').checked = botRunning;
            if (botRunning) {
                updateConnectionStatus(true);
                sessionStartTime = new Date();
            }
        })
        .catch(error => {
            console.log('Could not fetch bot status');
        });
    
    // Start session time updater
    setInterval(updateSessionTime, 1000);
    
    // Add loading animation
    setTimeout(() => {
        document.body.style.opacity = '1';
    }, 100);
});

// Add smooth transitions
document.body.style.transition = 'opacity 0.3s ease-in-out';
