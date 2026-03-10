// Admin Panel JavaScript

let adminSocket;
let systemMetrics = {
    cpu: 25,
    memory: 45,
    network: 12,
    uptime: 0,
    activeUsers: 0,
    totalSessions: 0,
    totalBets: 0
};

// Initialize admin panel
function initAdminPanel() {
    initAdminSocket();
    startMetricsUpdate();
    initializeCharts();
    setupEventListeners();
}

// Initialize admin socket connection
function initAdminSocket() {
    adminSocket = io('/admin');
    
    adminSocket.on('connect', function() {
        console.log('Admin panel connected');
        addLogEntry('Admin panel connected', 'success');
    });
    
    adminSocket.on('disconnect', function() {
        console.log('Admin panel disconnected');
        addLogEntry('Admin panel disconnected', 'warning');
    });
    
    adminSocket.on('system_update', function(data) {
        updateSystemMetrics(data);
    });
    
    adminSocket.on('log_entry', function(data) {
        addLogEntry(data.message, data.type);
    });
    
    adminSocket.on('alert', function(data) {
        showAlert(data.message, data.type);
    });
}

// Update system metrics
function updateSystemMetrics(data) {
    if (data.cpu !== undefined) systemMetrics.cpu = data.cpu;
    if (data.memory !== undefined) systemMetrics.memory = data.memory;
    if (data.network !== undefined) systemMetrics.network = data.network;
    if (data.uptime !== undefined) systemMetrics.uptime = data.uptime;
    if (data.activeUsers !== undefined) systemMetrics.activeUsers = data.activeUsers;
    if (data.totalSessions !== undefined) systemMetrics.totalSessions = data.totalSessions;
    if (data.totalBets !== undefined) systemMetrics.totalBets = data.totalBets;
    
    updateMetricsDisplay();
}

// Update metrics display
function updateMetricsDisplay() {
    document.getElementById('activeUsers').textContent = systemMetrics.activeUsers;
    document.getElementById('totalSessions').textContent = systemMetrics.totalSessions;
    document.getElementById('totalBets').textContent = systemMetrics.totalBets;
    document.getElementById('systemUptime').textContent = formatUptime(systemMetrics.uptime);
    
    document.getElementById('cpuUsage').textContent = `${systemMetrics.cpu}%`;
    document.getElementById('memUsage').textContent = `${systemMetrics.memory}%`;
    document.getElementById('netUsage').textContent = `${systemMetrics.network}%`;
    
    // Update progress bars
    updateProgressBar('cpu', systemMetrics.cpu);
    updateProgressBar('memory', systemMetrics.memory);
    updateProgressBar('network', systemMetrics.network);
}

// Update progress bar
function updateProgressBar(type, value) {
    const bars = document.querySelectorAll('.progress-bar-custom');
    if (type === 'cpu' && bars[0]) bars[0].style.width = `${value}%`;
    if (type === 'memory' && bars[1]) bars[1].style.width = `${value}%`;
    if (type === 'network' && bars[2]) bars[2].style.width = `${value}%`;
}

// Format uptime
function formatUptime(seconds) {
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    
    if (hours > 0) {
        return `${hours}h ${minutes}m`;
    } else {
        return `${minutes}m`;
    }
}

// Start metrics update
function startMetricsUpdate() {
    // Simulate metrics updates
    setInterval(() => {
        // Simulate metric changes
        systemMetrics.cpu = Math.max(10, Math.min(90, systemMetrics.cpu + (Math.random() - 0.5) * 10));
        systemMetrics.memory = Math.max(20, Math.min(80, systemMetrics.memory + (Math.random() - 0.5) * 5));
        systemMetrics.network = Math.max(5, Math.min(50, systemMetrics.network + (Math.random() - 0.5) * 8));
        systemMetrics.activeUsers = Math.max(0, systemMetrics.activeUsers + Math.floor((Math.random() - 0.5) * 5));
        systemMetrics.totalSessions = Math.max(0, systemMetrics.totalSessions + Math.floor(Math.random() * 3));
        systemMetrics.totalBets = Math.max(0, systemMetrics.totalBets + Math.floor(Math.random() * 10));
        systemMetrics.uptime += 1;
        
        updateMetricsDisplay();
    }, 5000);
}

// Initialize charts
function initializeCharts() {
    // Performance chart
    const perfCtx = document.getElementById('performanceChart');
    if (perfCtx) {
        new Chart(perfCtx.getContext('2d'), {
            type: 'line',
            data: {
                labels: [],
                datasets: [{
                    label: 'CPU',
                    data: [],
                    borderColor: '#ff4757',
                    backgroundColor: 'rgba(255, 71, 87, 0.1)',
                    tension: 0.4
                }, {
                    label: 'Memory',
                    data: [],
                    borderColor: '#00ff88',
                    backgroundColor: 'rgba(0, 255, 136, 0.1)',
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: { color: '#ffffff' }
                    }
                },
                scales: {
                    x: {
                        grid: { color: 'rgba(255, 255, 255, 0.1)' },
                        ticks: { color: '#ffffff' }
                    },
                    y: {
                        grid: { color: 'rgba(255, 255, 255, 0.1)' },
                        ticks: { color: '#ffffff' }
                    }
                }
            }
        });
    }
    
    // User activity chart
    const userCtx = document.getElementById('userActivityChart');
    if (userCtx) {
        new Chart(userCtx.getContext('2d'), {
            type: 'bar',
            data: {
                labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                datasets: [{
                    label: 'Active Users',
                    data: [45, 52, 38, 65, 59, 80, 72],
                    backgroundColor: 'rgba(102, 126, 234, 0.6)',
                    borderColor: '#667eea',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: { color: '#ffffff' }
                    }
                },
                scales: {
                    x: {
                        grid: { color: 'rgba(255, 255, 255, 0.1)' },
                        ticks: { color: '#ffffff' }
                    },
                    y: {
                        grid: { color: 'rgba(255, 255, 255, 0.1)' },
                        ticks: { color: '#ffffff' }
                    }
                }
            }
        });
    }
}

// Setup event listeners
function setupEventListeners() {
    // Configuration form
    document.getElementById('baseStake')?.addEventListener('change', validateConfig);
    document.getElementById('maxStake')?.addEventListener('change', validateConfig);
    document.getElementById('monitorInterval')?.addEventListener('change', validateConfig);
    
    // Auto-refresh toggle
    document.getElementById('autoRefresh')?.addEventListener('change', function(e) {
        if (e.target.checked) {
            startAutoRefresh();
        } else {
            stopAutoRefresh();
        }
    });
    
    // Export data button
    document.getElementById('exportData')?.addEventListener('click', exportSystemData);
    
    // Import data button
    document.getElementById('importData')?.addEventListener('change', handleDataImport);
}

// Validate configuration
function validateConfig() {
    const baseStake = parseInt(document.getElementById('baseStake').value);
    const maxStake = parseInt(document.getElementById('maxStake').value);
    const interval = parseInt(document.getElementById('monitorInterval').value);
    
    let valid = true;
    
    if (baseStake < 1 || baseStake > 1000) {
        showFieldError('baseStake', 'Base stake must be between 1 and 1000');
        valid = false;
    }
    
    if (maxStake < baseStake || maxStake > 100000) {
        showFieldError('maxStake', 'Max stake must be greater than base stake and less than 100000');
        valid = false;
    }
    
    if (interval < 1 || interval > 60) {
        showFieldError('monitorInterval', 'Interval must be between 1 and 60 seconds');
        valid = false;
    }
    
    return valid;
}

// Show field error
function showFieldError(fieldId, message) {
    const field = document.getElementById(fieldId);
    field.classList.add('is-invalid');
    
    let feedback = field.parentNode.querySelector('.invalid-feedback');
    if (!feedback) {
        feedback = document.createElement('div');
        feedback.className = 'invalid-feedback';
        field.parentNode.appendChild(feedback);
    }
    feedback.textContent = message;
    
    setTimeout(() => {
        field.classList.remove('is-invalid');
    }, 3000);
}

// Export system data
function exportSystemData() {
    const data = {
        timestamp: new Date().toISOString(),
        metrics: systemMetrics,
        configuration: getConfiguration(),
        logs: getRecentLogs()
    };
    
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    
    const a = document.createElement('a');
    a.href = url;
    a.download = `betika-admin-export-${Date.now()}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    
    URL.revokeObjectURL(url);
    
    addLogEntry('System data exported successfully', 'success');
}

// Handle data import
function handleDataImport(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    const reader = new FileReader();
    reader.onload = function(e) {
        try {
            const data = JSON.parse(e.target.result);
            
            // Validate and import data
            if (data.configuration) {
                setConfiguration(data.configuration);
            }
            
            if (data.metrics) {
                systemMetrics = { ...systemMetrics, ...data.metrics };
                updateMetricsDisplay();
            }
            
            addLogEntry('System data imported successfully', 'success');
            
        } catch (error) {
            addLogEntry('Failed to import data: ' + error.message, 'error');
        }
    };
    
    reader.readAsText(file);
}

// Get configuration
function getConfiguration() {
    return {
        baseStake: document.getElementById('baseStake')?.value || 10,
        maxStake: document.getElementById('maxStake')?.value || 5000,
        monitorInterval: document.getElementById('monitorInterval')?.value || 5,
        logLevel: document.getElementById('logLevel')?.value || 'INFO',
        autoStart: document.getElementById('autoStart')?.checked || false,
        debugMode: document.getElementById('debugMode')?.checked || false
    };
}

// Set configuration
function setConfiguration(config) {
    if (config.baseStake !== undefined) document.getElementById('baseStake').value = config.baseStake;
    if (config.maxStake !== undefined) document.getElementById('maxStake').value = config.maxStake;
    if (config.monitorInterval !== undefined) document.getElementById('monitorInterval').value = config.monitorInterval;
    if (config.logLevel !== undefined) document.getElementById('logLevel').value = config.logLevel;
    if (config.autoStart !== undefined) document.getElementById('autoStart').checked = config.autoStart;
    if (config.debugMode !== undefined) document.getElementById('debugMode').checked = config.debugMode;
}

// Get recent logs
function getRecentLogs() {
    const logEntries = [];
    const logElements = document.querySelectorAll('#systemLog .log-entry');
    
    logElements.forEach(element => {
        const text = element.textContent;
        const match = text.match(/\[([^\]]+)\] (.+)/);
        if (match) {
            logEntries.push({
                timestamp: match[1],
                message: match[2],
                type: element.className.replace('log-entry log-', '')
            });
        }
    });
    
    return logEntries;
}

// Add log entry (from previous implementation)
function addLogEntry(message, type = 'info') {
    const log = document.getElementById('systemLog');
    if (!log) return;
    
    const timestamp = new Date().toLocaleString();
    const entry = document.createElement('div');
    entry.className = `log-entry log-${type}`;
    entry.textContent = `[${timestamp}] ${message}`;
    
    log.appendChild(entry);
    log.scrollTop = log.scrollHeight;
    
    // Limit log entries
    while (log.children.length > 100) {
        log.removeChild(log.firstChild);
    }
}

// Show alert
function showAlert(message, type = 'info') {
    const alertsContainer = document.querySelector('.admin-card .card-body');
    if (!alertsContainer) return;
    
    const alert = document.createElement('div');
    alert.className = 'alert-custom mb-2';
    alert.innerHTML = `
        <div class="d-flex align-items-center">
            <i class="fas fa-${getAlertIcon(type)} me-2 text-${type}"></i>
            <span>${message}</span>
        </div>
    `;
    
    alertsContainer.insertBefore(alert, alertsContainer.firstChild);
    
    // Remove after 5 seconds
    setTimeout(() => {
        if (alert.parentNode) {
            alert.remove();
        }
    }, 5000);
}

// Get alert icon
function getAlertIcon(type) {
    const icons = {
        'info': 'info-circle',
        'success': 'check-circle',
        'warning': 'exclamation-triangle',
        'error': 'exclamation-circle',
        'danger': 'times-circle'
    };
    return icons[type] || 'info-circle';
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initAdminPanel();
});

// Make functions globally available
window.initAdminPanel = initAdminPanel;
window.addLogEntry = addLogEntry;
window.showAlert = showAlert;
window.exportSystemData = exportSystemData;
