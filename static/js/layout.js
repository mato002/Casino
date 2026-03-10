// Betika Pro Layout JavaScript
class BetikaLayout {
    constructor() {
        this.socket = io();
        this.botRunning = false;
        this.startTime = null;
        this.runtimeInterval = null;
        
        this.init();
    }

    init() {
        this.setupSocketListeners();
        this.setupEventListeners();
        this.updateRuntime();
        this.setupMobileMenu();
    }

    setupSocketListeners() {
        // Socket connection
        this.socket.on('connect', () => {
            console.log('Connected to Betika Bot server');
            this.updateFooterStatus('Connected', 'success');
        });

        this.socket.on('disconnect', () => {
            console.log('Disconnected from Betika Bot server');
            this.updateFooterStatus('Disconnected', 'danger');
            this.updateBotStatus(false);
        });

        // Bot updates
        this.socket.on('bot_update', (data) => {
            this.updateDashboard(data);
        });

        this.socket.on('connected', (data) => {
            console.log('Server message:', data.message);
        });
    }

    setupEventListeners() {
        // Bot toggle switch
        const botToggle = document.getElementById('botToggle');
        if (botToggle) {
            botToggle.addEventListener('change', (e) => {
                if (e.target.checked) {
                    this.startBot();
                } else {
                    this.stopBot();
                }
            });
        }

        // Fullscreen toggle
        window.toggleFullscreen = () => {
            if (!document.fullscreenElement) {
                document.documentElement.requestFullscreen();
            } else {
                if (document.exitFullscreen) {
                    document.exitFullscreen();
                }
            }
        };

        // Mobile menu toggle
        window.toggleSidebar = () => {
            const sidebar = document.querySelector('.main-sidebar');
            if (sidebar) {
                sidebar.classList.toggle('show');
            }
        };
    }

    setupMobileMenu() {
        // Add mobile menu button if needed
        if (window.innerWidth <= 768) {
            this.addMobileMenuButton();
        }

        // Handle window resize
        window.addEventListener('resize', () => {
            if (window.innerWidth > 768) {
                const sidebar = document.querySelector('.main-sidebar');
                if (sidebar) {
                    sidebar.classList.remove('show');
                }
            }
        });
    }

    addMobileMenuButton() {
        const navbar = document.querySelector('.navbar .d-flex');
        if (navbar && !document.getElementById('mobileMenuBtn')) {
            const menuBtn = document.createElement('button');
            menuBtn.id = 'mobileMenuBtn';
            menuBtn.className = 'btn btn-outline-light btn-sm me-2 d-md-none';
            menuBtn.innerHTML = '<i class="fas fa-bars"></i>';
            menuBtn.onclick = () => toggleSidebar();
            navbar.insertBefore(menuBtn, navbar.firstChild);
        }
    }

    async startBot() {
        try {
            const response = await fetch('/api/start', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                }
            });
            
            const result = await response.json();
            if (result.success) {
                this.updateBotStatus(true);
                this.showNotification('Bot started successfully', 'success');
            } else {
                this.updateBotStatus(false);
                this.showNotification(result.message || 'Failed to start bot', 'error');
            }
        } catch (error) {
            console.error('Error starting bot:', error);
            this.updateBotStatus(false);
            this.showNotification('Error starting bot', 'error');
        }
    }

    async stopBot() {
        try {
            const response = await fetch('/api/stop', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                }
            });
            
            const result = await response.json();
            if (result.success) {
                this.updateBotStatus(false);
                this.showNotification('Bot stopped successfully', 'warning');
            } else {
                this.showNotification(result.message || 'Failed to stop bot', 'error');
            }
        } catch (error) {
            console.error('Error stopping bot:', error);
            this.showNotification('Error stopping bot', 'error');
        }
    }

    updateBotStatus(running) {
        this.botRunning = running;
        const botStatus = document.getElementById('botStatus');
        const botToggle = document.getElementById('botToggle');
        
        if (botStatus) {
            botStatus.textContent = running ? 'ONLINE' : 'OFFLINE';
            botStatus.className = running ? 'status-text online' : 'status-text';
        }
        
        if (botToggle) {
            botToggle.checked = running;
        }

        if (running) {
            this.startTime = new Date();
            this.startRuntimeCounter();
        } else {
            this.stopRuntimeCounter();
        }

        this.updateFooterStatus(running ? 'Online' : 'Offline', running ? 'success' : 'secondary');
    }

    updateFooterStatus(status, type) {
        const footerStatus = document.getElementById('footerStatus');
        if (footerStatus) {
            footerStatus.textContent = status;
            footerStatus.className = `badge bg-${type}`;
        }
    }

    startRuntimeCounter() {
        this.runtimeInterval = setInterval(() => {
            this.updateRuntime();
        }, 1000);
    }

    stopRuntimeCounter() {
        if (this.runtimeInterval) {
            clearInterval(this.runtimeInterval);
            this.runtimeInterval = null;
        }
    }

    updateRuntime() {
        const runtimeElement = document.getElementById('footerRuntime');
        if (runtimeElement) {
            if (this.startTime && this.botRunning) {
                const now = new Date();
                const diff = now - this.startTime;
                const hours = Math.floor(diff / 3600000);
                const minutes = Math.floor((diff % 3600000) / 60000);
                const seconds = Math.floor((diff % 60000) / 1000);
                
                runtimeElement.textContent = 
                    `${hours.toString().padStart(2, '0')}:${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
            } else {
                runtimeElement.textContent = '00:00:00';
            }
        }
    }

    updateDashboard(data) {
        // Update sidebar stats
        this.updateSidebarStats(data.session_stats);
        
        // Update balance if available
        if (data.account_balance) {
            this.updateBalance(data.account_balance);
        }

        // Update bot status if running
        if (data.session_stats && data.session_stats.start_time) {
            this.updateBotStatus(true);
        }
    }

    updateSidebarStats(stats) {
        if (!stats) return;

        // Total bets
        const totalBetsElement = document.getElementById('sidebarTotalBets');
        if (totalBetsElement) {
            totalBetsElement.textContent = stats.total_bets || 0;
        }

        // Win rate
        const winRateElement = document.getElementById('sidebarWinRate');
        if (winRateElement) {
            const winRate = stats.total_bets > 0 ? 
                ((stats.wins / stats.total_bets) * 100).toFixed(1) : '0.0';
            winRateElement.textContent = `${winRate}%`;
        }

        // P/L
        const plElement = document.getElementById('sidebarPL');
        if (plElement) {
            const pl = stats.total_profit || 0;
            plElement.textContent = `${pl >= 0 ? '+' : ''}${pl}`;
            plElement.style.color = pl >= 0 ? '#28a745' : '#dc3545';
        }
    }

    updateBalance(balance) {
        const balanceElements = document.querySelectorAll('.balance-display');
        balanceElements.forEach(element => {
            element.textContent = `KSh ${balance.toLocaleString()}`;
        });
    }

    showNotification(message, type = 'info') {
        // Create toast notification
        const toast = document.createElement('div');
        toast.className = `toast align-items-center text-white bg-${type} border-0`;
        toast.setAttribute('role', 'alert');
        toast.setAttribute('aria-live', 'assertive');
        toast.setAttribute('aria-atomic', 'true');
        
        toast.innerHTML = `
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        `;

        // Add to container or create one
        let container = document.querySelector('.toast-container');
        if (!container) {
            container = document.createElement('div');
            container.className = 'toast-container position-fixed top-0 end-0 p-3';
            document.body.appendChild(container);
        }

        container.appendChild(toast);
        
        // Show toast
        const bsToast = new bootstrap.Toast(toast);
        bsToast.show();

        // Remove after hidden
        toast.addEventListener('hidden.bs.toast', () => {
            toast.remove();
        });
    }

    // Global functions for onclick handlers
    window.startBot = () => this.startBot();
    window.stopBot = () => this.stopBot();
}

// Initialize layout when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    window.betikaLayout = new BetikaLayout();
});

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = BetikaLayout;
}
