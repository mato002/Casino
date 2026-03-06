"""
Betika Account Management Module
Handles login, session management, and account state
"""

import time
import json
import os
from typing import Optional, Dict, Any
from dataclasses import dataclass, asdict
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

@dataclass
class AccountCredentials:
    """Store account credentials securely"""
    phone: str
    password: str
    remember_me: bool = True

@dataclass 
class AccountState:
    """Current state of the Betika account"""
    is_logged_in: bool = False
    username: Optional[str] = None
    balance: Optional[float] = None
    last_login: Optional[float] = None
    session_active: bool = False
    login_attempts: int = 0
    max_login_attempts: int = 3

class BetikaAccountManager:
    """Manages Betika account operations"""
    
    def __init__(self, driver: webdriver.Chrome):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        
        # Account state
        self.state = AccountState()
        self.credentials: Optional[AccountCredentials] = None
        
        # URLs
        self.login_url = "https://www.betika.com/en-ke/login"
        self.home_url = "https://www.betika.com/en-ke/"
        
        # Selectors for login elements
        self.selectors = {
            'login_button': [
                "button.login-btn",
                "button[data-action='login']",
                ".login-button",
                "a[href*='login']",
                ".sign-in-btn"
            ],
            'phone_input': [
                "input[name='phone']",
                "input[name='mobile']",
                "input[type='tel']",
                "input[placeholder*='phone']",
                "input[placeholder*='mobile']",
                "#phone",
                "#mobile"
            ],
            'password_input': [
                "input[name='password']",
                "input[type='password']",
                "input[placeholder*='password']",
                "#password"
            ],
            'remember_checkbox': [
                "input[name='remember']",
                "input[type='checkbox']",
                ".remember-me"
            ],
            'submit_login': [
                "button[type='submit']",
                "button.login-submit",
                "button[data-action='submit-login']",
                ".submit-login",
                "button:contains('Login')",
                "button:contains('Sign In')"
            ],
            'logout_button': [
                "button.logout-btn",
                "a[href*='logout']",
                ".logout",
                "button[data-action='logout']"
            ],
            'user_menu': [
                ".user-menu",
                ".account-menu",
                ".profile-menu",
                ".user-dropdown"
            ],
            'username_display': [
                ".username",
                ".user-name",
                ".account-name",
                "[data-username]"
            ]
        }
        
        # Load saved session if available
        self._load_session()
    
    def set_credentials(self, phone: str, password: str, remember_me: bool = True):
        """Set account credentials"""
        self.credentials = AccountCredentials(
            phone=phone,
            password=password,
            remember_me=remember_me
        )
        
        if remember_me:
            self._save_credentials()
    
    def login(self, phone: str = None, password: str = None) -> bool:
        """
        Login to Betika account
        Returns True if login successful
        """
        try:
            # Use provided credentials or stored ones
            login_phone = phone or (self.credentials.phone if self.credentials else None)
            login_password = password or (self.credentials.password if self.credentials else None)
            
            if not login_phone or not login_password:
                print("❌ No credentials provided for login")
                return False
            
            print(f"🔐 Attempting to login to Betika...")
            
            # Check if already logged in
            if self._check_current_login_status():
                print("✅ Already logged in!")
                return True
            
            # Navigate to login page
            if not self._navigate_to_login():
                print("❌ Failed to navigate to login page")
                return False
            
            # Fill login form
            if not self._fill_login_form(login_phone, login_password):
                print("❌ Failed to fill login form")
                return False
            
            # Submit login
            if not self._submit_login():
                print("❌ Failed to submit login")
                return False
            
            # Verify login success
            if self._verify_login_success():
                print("✅ Login successful!")
                self._update_login_state(True)
                return True
            else:
                print("❌ Login verification failed")
                self.state.login_attempts += 1
                return False
                
        except Exception as e:
            print(f"❌ Login error: {e}")
            self.state.login_attempts += 1
            return False
    
    def logout(self) -> bool:
        """Logout from Betika account"""
        try:
            print("🔐 Logging out from Betika...")
            
            # Find and click logout button
            for selector in self.selectors['logout_button']:
                try:
                    logout_elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for element in logout_elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            time.sleep(2)
                            
                            # Verify logout
                            if not self._check_current_login_status():
                                print("✅ Logout successful!")
                                self._update_login_state(False)
                                return True
                
                except Exception:
                    continue
            
            # Try accessing user menu first
            if self._access_user_menu():
                # Try logout again
                return self.logout()
            
            print("❌ Could not find logout button")
            return False
            
        except Exception as e:
            print(f"❌ Logout error: {e}")
            return False
    
    def _navigate_to_login(self) -> bool:
        """Navigate to the login page"""
        try:
            print("   🌐 Navigating to login page...")
            
            # Try direct navigation first
            try:
                self.driver.get(self.login_url)
                time.sleep(3)
                
                # Check if we're on login page
                if self._is_on_login_page():
                    return True
            except Exception:
                pass
            
            # Navigate to home and find login button
            self.driver.get(self.home_url)
            time.sleep(3)
            
            # Look for login button
            for selector in self.selectors['login_button']:
                try:
                    login_buttons = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for button in login_buttons:
                        if button.is_displayed() and button.is_enabled():
                            button.click()
                            time.sleep(3)
                            
                            if self._is_on_login_page():
                                return True
                
                except Exception:
                    continue
            
            return False
            
        except Exception as e:
            print(f"   ❌ Error navigating to login: {e}")
            return False
    
    def _is_on_login_page(self) -> bool:
        """Check if currently on login page"""
        try:
            # Look for login form elements
            for selector in self.selectors['phone_input']:
                try:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if element.is_displayed():
                        return True
                except Exception:
                    continue
            
            return False
            
        except Exception:
            return False
    
    def _fill_login_form(self, phone: str, password: str) -> bool:
        """Fill the login form with credentials"""
        try:
            print("   📝 Filling login form...")
            
            # Find and fill phone input
            phone_filled = False
            for selector in self.selectors['phone_input']:
                try:
                    phone_input = self.wait.until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    
                    if phone_input.is_displayed() and phone_input.is_enabled():
                        phone_input.clear()
                        phone_input.send_keys(phone)
                        phone_filled = True
                        print(f"   📱 Phone number entered")
                        break
                
                except Exception:
                    continue
            
            if not phone_filled:
                print("   ❌ Could not find phone input field")
                return False
            
            # Find and fill password input
            password_filled = False
            for selector in self.selectors['password_input']:
                try:
                    password_input = self.driver.find_element(By.CSS_SELECTOR, selector)
                    
                    if password_input.is_displayed() and password_input.is_enabled():
                        password_input.clear()
                        password_input.send_keys(password)
                        password_filled = True
                        print(f"   🔐 Password entered")
                        break
                
                except Exception:
                    continue
            
            if not password_filled:
                print("   ❌ Could not find password input field")
                return False
            
            # Check remember me if available
            for selector in self.selectors['remember_checkbox']:
                try:
                    checkbox = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if checkbox.is_displayed() and not checkbox.is_selected():
                        checkbox.click()
                        break
                except Exception:
                    continue
            
            return True
            
        except Exception as e:
            print(f"   ❌ Error filling login form: {e}")
            return False
    
    def _submit_login(self) -> bool:
        """Submit the login form"""
        try:
            print("   🚀 Submitting login form...")
            
            for selector in self.selectors['submit_login']:
                try:
                    submit_buttons = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for button in submit_buttons:
                        if button.is_displayed() and button.is_enabled():
                            button.click()
                            time.sleep(3)
                            print(f"   ✅ Login form submitted")
                            return True
                
                except Exception:
                    continue
            
            # Try pressing Enter on password field
            try:
                password_input = self.driver.find_element(By.CSS_SELECTOR, "input[type='password']")
                password_input.submit()
                time.sleep(3)
                print(f"   ✅ Login form submitted via Enter")
                return True
            except Exception:
                pass
            
            return False
            
        except Exception as e:
            print(f"   ❌ Error submitting login: {e}")
            return False
    
    def _verify_login_success(self) -> bool:
        """Verify that login was successful"""
        try:
            print("   🔍 Verifying login success...")
            
            # Wait for page to load
            time.sleep(5)
            
            # Check if we're no longer on login page
            if not self._is_on_login_page():
                # Look for user indicators
                if self._get_username() or self._check_current_login_status():
                    return True
            
            return False
            
        except Exception as e:
            print(f"   ❌ Error verifying login: {e}")
            return False
    
    def _check_current_login_status(self) -> bool:
        """Check if currently logged in"""
        try:
            # Look for user indicators
            if self._get_username():
                return True
            
            # Look for logout button
            for selector in self.selectors['logout_button']:
                try:
                    element = self.driver.find_element(By.CSS_SELECTOR, selector)
                    if element.is_displayed():
                        return True
                except Exception:
                    continue
            
            # Check URL - if not on login page, likely logged in
            current_url = self.driver.current_url.lower()
            if 'login' not in current_url and 'betika.com' in current_url:
                return True
            
            return False
            
        except Exception:
            return False
    
    def _get_username(self) -> Optional[str]:
        """Get the username of the logged-in user"""
        try:
            for selector in self.selectors['username_display']:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for element in elements:
                        if element.is_displayed():
                            username = element.text.strip()
                            if username and len(username) > 2:
                                return username
                
                except Exception:
                    continue
            
            return None
            
        except Exception:
            return None
    
    def _access_user_menu(self) -> bool:
        """Access the user menu/dropdown"""
        try:
            for selector in self.selectors['user_menu']:
                try:
                    menu_elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    
                    for element in menu_elements:
                        if element.is_displayed() and element.is_enabled():
                            element.click()
                            time.sleep(2)
                            return True
                
                except Exception:
                    continue
            
            return False
            
        except Exception:
            return False
    
    def _update_login_state(self, is_logged_in: bool):
        """Update the account state after login attempt"""
        self.state.is_logged_in = is_logged_in
        self.state.last_login = time.time() if is_logged_in else None
        self.state.session_active = is_logged_in
        
        if is_logged_in:
            self.state.username = self._get_username()
            self.state.login_attempts = 0
        else:
            self.state.username = None
        
        # Save session state
        self._save_session()
    
    def get_account_state(self) -> AccountState:
        """Get current account state"""
        # Refresh login status
        self.state.is_logged_in = self._check_current_login_status()
        if self.state.is_logged_in:
            self.state.username = self._get_username()
        
        return self.state
    
    def is_logged_in(self) -> bool:
        """Check if user is logged in"""
        return self._check_current_login_status()
    
    def get_balance(self) -> Optional[float]:
        """Get account balance"""
        try:
            # This would be implemented in the betting automation module
            # For now, return None
            return None
        except Exception:
            return None
    
    def _save_credentials(self):
        """Save credentials to file (encrypted in production)"""
        if not self.credentials or not self.credentials.remember_me:
            return
        
        try:
            cred_file = "betika_credentials.json"
            cred_data = {
                'phone': self.credentials.phone,
                'password': self.credentials.password,
                'remember_me': self.credentials.remember_me
            }
            
            with open(cred_file, 'w') as f:
                json.dump(cred_data, f)
            
            print("💾 Credentials saved locally")
            
        except Exception as e:
            print(f"⚠️ Could not save credentials: {e}")
    
    def _load_credentials(self) -> bool:
        """Load credentials from file"""
        try:
            cred_file = "betika_credentials.json"
            if not os.path.exists(cred_file):
                return False
            
            with open(cred_file, 'r') as f:
                cred_data = json.load(f)
            
            self.credentials = AccountCredentials(**cred_data)
            print("📁 Credentials loaded from file")
            return True
            
        except Exception as e:
            print(f"⚠️ Could not load credentials: {e}")
            return False
    
    def _save_session(self):
        """Save session state"""
        try:
            session_file = "betika_session.json"
            session_data = asdict(self.state)
            
            with open(session_file, 'w') as f:
                json.dump(session_data, f)
                
        except Exception:
            pass
    
    def _load_session(self):
        """Load session state"""
        try:
            session_file = "betika_session.json"
            if not os.path.exists(session_file):
                return
            
            with open(session_file, 'r') as f:
                session_data = json.load(f)
            
            self.state = AccountState(**session_data)
            
            # Load credentials if remember me was set
            if self._load_credentials():
                print("📁 Previous session loaded")
                
        except Exception:
            pass
    
    def auto_login(self) -> bool:
        """Attempt automatic login using saved credentials"""
        if not self.credentials:
            print("❌ No saved credentials available")
            return False
        
        return self.login()
