// Mobile Dashboard JavaScript

let mobileSocket;
let mobileData = {
    lastResult: null,
    currentBet: null,
    sessionStats: {},
    recentResults: [],
    activePatterns: []
};

// Initialize mobile dashboard
function initMobileDashboard() {
    initMobileSocket();
    setupMobileEventListeners();
    startMobileAnimations();
}

// Initialize mobile socket connection
function initMobileSocket() {
    mobileSocket = io();
    
    mobileSocket.on('connect', function() {
        console.log('Mobile dashboard connected');
        updateMobileStatus('ONLINE', true);
        showMobileNotification('Connected to Betika Mobile', 'success');
    });
    
    mobileSocket.on('disconnect', function() {
        console.log('Mobile dashboard disconnected');
        updateMobileStatus('OFFLINE', false);
        showMobileNotification('Disconnected', 'warning');
    });
    
    mobileSocket.on('bot_update', function(data) {
        updateMobileDashboard(data);
    });
}

// Update mobile dashboard
function updateMobileDashboard(data) {
    mobileData = { ...mobileData, ...data };
    
    updateLastResult(data.last_result);
    updateCurrentBet(data.current_bet);
    updateSessionStats(data.session_stats);
    updateRecentResults(data.recent_results);
    updateActivePatterns(data.active_patterns);
    
    // Add haptic feedback if available
    if (navigator.vibrate) {
        navigator.vibrate(50);
    }
}

// Update last result with mobile optimizations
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
            </div>
        `;
        
        // Animate result appearance
        animateResultNumber();
        
        // Trigger mobile notification for important results
        if (result.number === 0) {
            showMobileNotification('ZERO HIT! 🎯', 'success');
        }
    } else {
        display.innerHTML = `
            <div class="loading-spinner"></div>
            <p class="text-muted mt-2">Waiting...</p>
        `;
    }
}

// Animate result number
function animateResultNumber() {
    const numberElement = document.querySelector('.result-number');
    if (numberElement) {
        numberElement.style.transform = 'scale(0)';
        numberElement.style.opacity = '0';
        
        setTimeout(() => {
            numberElement.style.transition = 'all 0.5s cubic-bezier(0.68, -0.55, 0.265, 1.55)';
            numberElement.style.transform = 'scale(1)';
            numberElement.style.opacity = '1';
        }, 100);
    }
}

// Update session stats
function updateSessionStats(stats) {
    const profit = stats.total_profit || 0;
    const totalBets = stats.total_bets || 0;
    const wins = stats.wins || 0;
    
    // Animate number changes
    animateNumber('totalProfit', profit >= 0 ? `+${profit}` : `${profit}`);
    animateNumber('totalBets', totalBets);
    animateNumber('currentStake', '10'); // Would come from stake controller
    
    const winRate = totalBets > 0 ? ((wins / totalBets) * 100).toFixed(1) : 0;
    animateNumber('winRate', `${winRate}%`);
    
    // Color code profit with animation
    const profitElement = document.getElementById('totalProfit');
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
}

// Animate number changes
function animateNumber(elementId, newValue) {
    const element = document.getElementById(elementId);
    if (!element) return;
    
    const oldValue = element.textContent;
    if (oldValue === newValue) return;
    
    element.style.transition = 'all 0.3s ease';
    element.style.transform = 'scale(1.1)';
    element.textContent = newValue;
    
    setTimeout(() => {
        element.style.transform = 'scale(1)';
    }, 300);
}

// Update current bet
function updateCurrentBet(bet) {
    const display = document.getElementById('currentBetDisplay');
    
    if (bet) {
        display.innerHTML = `
            <div class="text-center fade-in">
                <div style="font-size: 2rem; font-weight: 700; color: #00ff88;">
                    KSh ${bet.stake}
                </div>
                <div style="font-weight: 600;">
                    BETTING ON: ${bet.target.toUpperCase()}
                </div>
                <div class="text-muted small mt-2">
                    <i class="fas fa-clock me-1"></i>
                    ${bet.timestamp || 'Just now'}
                </div>
            </div>
        `;
        
        // Add pulse animation for active bets
        display.querySelector('div').classList.add('pulse');
    } else {
        display.innerHTML = '<p class="text-muted text-center">No active position</p>';
    }
}

// Update recent results
function updateRecentResults(results) {
    const display = document.getElementById('recentResults');
    
    if (results && results.length > 0) {
        let html = '';
        results.slice(-10).forEach((result, index) => {
            if (result.number !== null) {
                let colorClass = 'red';
                if (result.number === 0) {
                    colorClass = 'green';
                } else if ([2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35].includes(result.number)) {
                    colorClass = 'black';
                }
                
                html += `<div class="result-chip ${colorClass}" style="animation-delay: ${index * 0.1}s">${result.number}</div>`;
            }
        });
        display.innerHTML = html;
        
        // Scroll to latest result
        setTimeout(() => {
            display.scrollLeft = display.scrollWidth;
        }, 100);
    }
}

// Update active patterns
function updateActivePatterns(patterns) {
    const display = document.getElementById('activePatterns');
    
    if (patterns && patterns.length > 0) {
        let html = '';
        patterns.forEach(pattern => {
            const confidenceColor = pattern.confidence === 'high' ? '#ff4757' : '#ffc107';
            html += `
                <div class="pattern-chip" style="border: 1px solid ${confidenceColor}">
                    ${pattern.name.replace('_', ' ').toUpperCase()}
                </div>
            `;
        });
        display.innerHTML = html;
    } else {
        display.innerHTML = '<p class="text-muted">Analyzing patterns...</p>';
    }
}

// Update mobile status
function updateMobileStatus(status, connected) {
    const badge = document.getElementById('statusBadge');
    const botStatus = document.getElementById('botStatus');
    
    if (badge) badge.textContent = status;
    if (botStatus) botStatus.textContent = `Bot: ${status}`;
    
    if (connected) {
        if (badge) {
            badge.style.background = '#00ff88';
            badge.style.color = '#000';
        }
    } else {
        if (badge) {
            badge.style.background = '#ff4757';
            badge.style.color = '#fff';
        }
    }
}

// Toggle bot with mobile feedback
function toggleBot() {
    const toggle = document.getElementById('botToggle');
    const isActive = toggle.classList.contains('active');
    
    // Add haptic feedback
    if (navigator.vibrate) {
        navigator.vibrate(100);
    }
    
    if (isActive) {
        stopBot();
    } else {
        startBot();
    }
}

// Bot control functions with mobile enhancements
function startBot() {
    fetch('/api/start', { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                document.getElementById('botToggle').classList.add('active');
                showMobileNotification('Bot started! 🚀', 'success');
                
                // Play success sound if available
                playMobileSound('success');
            }
        })
        .catch(error => {
            showMobileNotification('Failed to start bot', 'error');
        });
}

function stopBot() {
    fetch('/api/stop', { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                document.getElementById('botToggle').classList.remove('active');
                showMobileNotification('Bot stopped', 'info');
                
                // Play stop sound if available
                playMobileSound('stop');
            }
        })
        .catch(error => {
            showMobileNotification('Failed to stop bot', 'error');
        });
}

// Manual result entry with mobile optimizations
function addManualResult() {
    const input = document.getElementById('manualInput');
    const value = input.value.trim().toLowerCase();
    
    if (!value) {
        showMobileNotification('Enter a result', 'warning');
        // Focus input and show keyboard
        input.focus();
        return;
    }
    
    let resultData = {};
    
    if (!isNaN(value) && value >= 0 && value <= 36) {
        resultData = { number: parseInt(value) };
    } else {
        const validTypes = ['red', 'black', 'odd', 'even', 'low', 'high', 'zero'];
        if (validTypes.includes(value)) {
            resultData = { type: value };
        } else {
            showMobileNotification('Invalid result', 'error');
            input.focus();
            return;
        }
    }
    
    // Show loading state
    input.disabled = true;
    input.value = 'Adding...';
    
    fetch('/api/manual_result', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(resultData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            input.value = '';
            showMobileNotification('Result added ✅', 'success');
            
            // Add visual feedback
            input.style.borderColor = '#00ff88';
            setTimeout(() => {
                input.style.borderColor = '';
            }, 1000);
        } else {
            showMobileNotification('Failed to add result', 'error');
        }
    })
    .catch(error => {
        showMobileNotification('Network error', 'error');
    })
    .finally(() => {
        input.disabled = false;
        input.placeholder = 'Enter result (0-36 or color)';
    });
}

// Quick add with mobile animations
function quickAddResult(type) {
    // Add haptic feedback
    if (navigator.vibrate) {
        navigator.vibrate(50);
    }
    
    // Animate button
    event.target.style.transform = 'scale(0.9)';
    setTimeout(() => {
        event.target.style.transform = '';
    }, 100);
    
    fetch('/api/manual_result', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type: type })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showMobileNotification(`${type.toUpperCase()} added`, 'success');
            playMobileSound('add');
        }
    });
}

// Switch view with mobile transitions
function switchView(view) {
    const buttons = document.querySelectorAll('.nav-btn');
    buttons.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
    
    // Add page transition
    document.body.style.opacity = '0.8';
    setTimeout(() => {
        document.body.style.opacity = '1';
        showMobileNotification(`${view.toUpperCase()} view`, 'info');
    }, 200);
}

// Mobile notification system
function showMobileNotification(message, type) {
    // Remove existing notifications
    const existing = document.querySelector('.mobile-notification');
    if (existing) {
        existing.remove();
    }
    
    const notification = document.createElement('div');
    notification.className = 'mobile-notification';
    
    const colors = {
        'success': '#00ff88',
        'error': '#ff4757',
        'warning': '#ffc107',
        'info': '#667eea'
    };
    
    notification.style.background = colors[type] || colors.info;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    // Auto remove with animation
    setTimeout(() => {
        notification.style.opacity = '0';
        notification.style.transform = 'translateX(-50%) translateY(-20px)';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// Play mobile sounds (placeholder)
function playMobileSound(type) {
    // In a real implementation, you would play actual sound files
    console.log(`Playing sound: ${type}`);
}

// Setup mobile event listeners
function setupMobileEventListeners() {
    // Enter key handler
    const manualInput = document.getElementById('manualInput');
    if (manualInput) {
        manualInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                addManualResult();
            }
        });
        
        // Focus/blur events for mobile keyboard
        manualInput.addEventListener('focus', function() {
            document.querySelector('.mobile-card').style.marginTop = '20px';
        });
        
        manualInput.addEventListener('blur', function() {
            document.querySelector('.mobile-card').style.marginTop = '0';
        });
    }
    
    // Touch events for better mobile interaction
    document.querySelectorAll('.quick-bet-btn').forEach(btn => {
        btn.addEventListener('touchstart', function() {
            this.style.transform = 'scale(0.95)';
        });
        
        btn.addEventListener('touchend', function() {
            this.style.transform = '';
        });
    });
    
    // Swipe gestures for navigation (basic implementation)
    let touchStartX = 0;
    let touchEndX = 0;
    
    document.addEventListener('touchstart', function(e) {
        touchStartX = e.changedTouches[0].screenX;
    });
    
    document.addEventListener('touchend', function(e) {
        touchEndX = e.changedTouches[0].screenX;
        handleSwipe();
    });
    
    function handleSwipe() {
        const swipeThreshold = 50;
        const diff = touchStartX - touchEndX;
        
        if (Math.abs(diff) > swipeThreshold) {
            if (diff > 0) {
                // Swipe left - next view
                console.log('Swipe left');
            } else {
                // Swipe right - previous view
                console.log('Swipe right');
            }
        }
    }
    
    // Orientation change handler
    window.addEventListener('orientationchange', function() {
        setTimeout(() => {
            // Adjust layout for new orientation
            document.body.style.height = window.innerHeight + 'px';
        }, 100);
    });
}

// Start mobile animations
function startMobileAnimations() {
    // Animate metric cards
    setInterval(() => {
        document.querySelectorAll('.metric-card').forEach((card, index) => {
            setTimeout(() => {
                card.style.transform = 'translateY(-2px)';
                setTimeout(() => {
                    card.style.transform = 'translateY(0)';
                }, 200);
            }, index * 100);
        });
    }, 5000);
    
    // Pulse active elements
    setInterval(() => {
        const activeElements = document.querySelectorAll('.pulse');
        activeElements.forEach(el => {
            el.style.opacity = '0.7';
            setTimeout(() => {
                el.style.opacity = '1';
            }, 500);
        });
    }, 2000);
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initMobileDashboard();
    
    // Set initial viewport height for mobile browsers
    document.body.style.height = window.innerHeight + 'px';
    
    // Prevent zoom on input focus
    const metaViewport = document.querySelector('meta[name="viewport"]');
    if (metaViewport) {
        metaViewport.content = 'width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=0';
    }
});

// Handle visibility change (app switching)
document.addEventListener('visibilitychange', function() {
    if (document.hidden) {
        console.log('App hidden - pause updates');
    } else {
        console.log('App visible - resume updates');
        // Refresh data when app becomes visible
        fetch('/api/status')
            .then(response => response.json())
            .then(data => {
                updateMobileDashboard(data);
            });
    }
});

// Make functions globally available
window.toggleBot = toggleBot;
window.addManualResult = addManualResult;
window.quickAddResult = quickAddResult;
window.switchView = switchView;
window.showMobileNotification = showMobileNotification;
