"""
Adaptive Pattern Detector with Machine Learning
Self-learning patterns that improve over time
"""

import numpy as np
from typing import Optional, List, Dict, Tuple
from collections import Counter, deque
import json
import pickle
import os
from datetime import datetime, timedelta
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib

from ..utils.result_collector import ResultCollector, ResultType, GameResult

class AdaptivePatternDetector:
    def __init__(self, result_collector: ResultCollector):
        self.result_collector = result_collector
        
        # Enhanced data structures
        self.color_history = deque(maxlen=1000)  # Increased to 1000
        self.number_history = deque(maxlen=1000)
        self.pattern_history = deque(maxlen=500)
        
        # Machine Learning components
        self.ml_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.feature_history = []
        self.target_history = []
        
        # Pattern performance tracking
        self.pattern_performance = {}
        self.pattern_success_rates = {}
        self.pattern_usage_count = {}
        
        # Adaptive weights
        self.adaptive_weights = {
            'streak_patterns': 0.85,
            'gap_patterns': 0.75,
            'frequency_patterns': 0.80,
            'mathematical_patterns': 0.90,
            'ml_predictions': 0.95
        }
        
        # Learning parameters
        self.learning_rate = 0.01
        self.min_samples_for_learning = 50
        self.retrain_interval = 100
        self.samples_since_retrain = 0
        
        # Model persistence
        self.model_file = "data/pattern_model.pkl"
        self.scaler_file = "data/pattern_scaler.pkl"
        self.performance_file = "data/pattern_performance.json"
        
        # Load existing models if available
        self.load_models()
        
        print("🧠 Adaptive Pattern Detector initialized with ML capabilities")
    
    def extract_features(self, results: List[GameResult]) -> np.ndarray:
        """Extract advanced features for ML model"""
        if len(results) < 10:
            return np.array([])
        
        features = []
        
        # Basic features
        numbers = [r.number for r in results if r.number is not None]
        colors = [self._get_color_by_number(n) for n in numbers]
        
        # Statistical features
        features.extend([
            len(set(numbers[-5:])),  # Unique numbers in last 5
            len(set(colors[-5:])),   # Unique colors in last 5
            sum(1 for c in colors[-10:] if c == 'red'),  # Red count
            sum(1 for c in colors[-10:] if c == 'black'), # Black count
            sum(1 for c in colors[-10:] if c == 'green'), # Green count
        ])
        
        # Streak features
        current_streak = self._get_current_streak(colors)
        features.extend([
            current_streak['length'],
            1 if current_streak['color'] == 'red' else 0,
            1 if current_streak['color'] == 'black' else 0,
            1 if current_streak['color'] == 'green' else 0,
        ])
        
        # Gap features
        gap_features = self._get_gap_features(numbers)
        features.extend(gap_features)
        
        # Frequency features
        freq_features = self._get_frequency_features(numbers)
        features.extend(freq_features)
        
        # Mathematical features
        math_features = self._get_mathematical_features(numbers)
        features.extend(math_features)
        
        # Position features
        pos_features = self._get_position_features(numbers)
        features.extend(pos_features)
        
        return np.array(features)
    
    def _get_current_streak(self, colors: List[str]) -> Dict:
        """Get current streak information"""
        if not colors:
            return {'length': 0, 'color': None}
        
        current_color = colors[-1]
        streak_length = 1
        
        for i in range(len(colors) - 2, -1, -1):
            if colors[i] == current_color:
                streak_length += 1
            else:
                break
        
        return {'length': streak_length, 'color': current_color}
    
    def _get_gap_features(self, numbers: List[int]) -> List[float]:
        """Extract gap-based features"""
        features = []
        
        # Gap between same numbers
        for gap_length in [2, 3, 4]:
            gap_count = 0
            for i in range(len(numbers) - gap_length):
                if numbers[i] == numbers[i + gap_length]:
                    gap_count += 1
            features.append(gap_count)
        
        # Average gap between similar colors
        colors = [self._get_color_by_number(n) for n in numbers]
        red_gaps = []
        black_gaps = []
        
        for i, color in enumerate(colors):
            if color == 'red':
                for j in range(i + 1, len(colors)):
                    if colors[j] == 'red':
                        red_gaps.append(j - i)
                        break
            elif color == 'black':
                for j in range(i + 1, len(colors)):
                    if colors[j] == 'black':
                        black_gaps.append(j - i)
                        break
        
        features.append(np.mean(red_gaps) if red_gaps else 0)
        features.append(np.mean(black_gaps) if black_gaps else 0)
        
        return features
    
    def _get_frequency_features(self, numbers: List[int]) -> List[float]:
        """Extract frequency-based features"""
        features = []
        
        # Number frequency
        number_counts = Counter(numbers)
        features.append(max(number_counts.values()) if number_counts else 0)
        features.append(len(number_counts))
        
        # Color frequency
        colors = [self._get_color_by_number(n) for n in numbers]
        color_counts = Counter(colors)
        features.append(color_counts.get('red', 0))
        features.append(color_counts.get('black', 0))
        features.append(color_counts.get('green', 0))
        
        # Hot/cold indicators
        if len(numbers) >= 20:
            recent = numbers[-10:]
            older = numbers[-20:-10]
            recent_counts = Counter(recent)
            older_counts = Counter(older)
            
            hot_numbers = [n for n, c in recent_counts.items() if c >= 2]
            cold_numbers = [n for n in range(1, 37) if n not in recent_counts]
            
            features.append(len(hot_numbers))
            features.append(len(cold_numbers))
        else:
            features.extend([0, 0])
        
        return features
    
    def _get_mathematical_features(self, numbers: List[int]) -> List[float]:
        """Extract mathematical features"""
        features = []
        
        if len(numbers) < 3:
            return [0] * 8
        
        # Basic statistics
        features.extend([
            np.mean(numbers),
            np.std(numbers),
            np.median(numbers),
            min(numbers),
            max(numbers)
        ])
        
        # Parity features
        odd_count = sum(1 for n in numbers if n % 2 == 1)
        even_count = len(numbers) - odd_count
        features.extend([odd_count, even_count])
        
        # Range features
        low_count = sum(1 for n in numbers if 1 <= n <= 18)
        high_count = len(numbers) - low_count
        features.extend([low_count, high_count])
        
        return features[:8]  # Limit to 8 features
    
    def _get_position_features(self, numbers: List[int]) -> List[float]:
        """Extract wheel position features"""
        features = []
        
        # Dozen distribution
        dozens = [
            sum(1 for n in numbers if 1 <= n <= 12),
            sum(1 for n in numbers if 13 <= n <= 24),
            sum(1 for n in numbers if 25 <= n <= 36)
        ]
        features.extend(dozens)
        
        # Column distribution
        columns = [
            sum(1 for n in numbers if n % 3 == 1),
            sum(1 for n in numbers if n % 3 == 2),
            sum(1 for n in numbers if n % 3 == 0)
        ]
        features.extend(columns)
        
        # Wheel sections (simplified)
        sections = [
            sum(1 for n in numbers if n in {0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36}),
            sum(1 for n in numbers if n in {1, 14, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26}),
            sum(1 for n in numbers if n in {4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10})
        ]
        features.extend(sections)
        
        return features
    
    def adaptive_analyze(self, results: List[GameResult]) -> Dict:
        """Adaptive analysis with ML integration"""
        if len(results) < 5:
            return {'should_bet': False, 'confidence': 0, 'reason': 'Insufficient data'}
        
        # Extract features
        features = self.extract_features(results)
        if len(features) == 0:
            return {'should_bet': False, 'confidence': 0, 'reason': 'Feature extraction failed'}
        
        # Traditional pattern analysis
        traditional_patterns = self._traditional_analysis(results)
        
        # ML prediction
        ml_prediction = self._ml_predict(features)
        
        # Combine predictions with adaptive weights
        combined_confidence = 0
        best_target = None
        best_pattern = None
        best_reason = ""
        
        # Weight traditional patterns
        if traditional_patterns['should_bet']:
            weight = self.adaptive_weights['streak_patterns']
            combined_confidence += traditional_patterns['confidence'] * weight
            best_target = traditional_patterns['target']
            best_pattern = traditional_patterns['pattern']
            best_reason = traditional_patterns['reason']
        
        # Weight ML prediction
        if ml_prediction['confidence'] > 0:
            weight = self.adaptive_weights['ml_predictions']
            combined_confidence += ml_prediction['confidence'] * weight
            
            if ml_prediction['confidence'] > traditional_patterns.get('confidence', 0):
                best_target = ml_prediction['target']
                best_pattern = 'ml_prediction'
                best_reason = f"ML prediction: {ml_prediction['reason']}"
        
        # Normalize confidence
        total_weight = sum(self.adaptive_weights.values())
        combined_confidence = min(combined_confidence / total_weight, 1.0)
        
        # Update performance tracking
        self._update_performance_tracking(best_pattern, combined_confidence)
        
        # Adaptive learning
        self._adaptive_learning(results, features, best_target)
        
        return {
            'should_bet': combined_confidence > 0.65,
            'target': best_target,
            'confidence': combined_confidence,
            'pattern': best_pattern,
            'reason': best_reason,
            'ml_confidence': ml_prediction['confidence'],
            'traditional_confidence': traditional_patterns.get('confidence', 0),
            'adaptive_weights': self.adaptive_weights.copy()
        }
    
    def _traditional_analysis(self, results: List[GameResult]) -> Dict:
        """Traditional pattern analysis"""
        colors = [self._get_color_by_number(r.number) for r in results if r.number is not None]
        
        if len(colors) < 3:
            return {'should_bet': False, 'confidence': 0}
        
        # Check for streaks
        for streak_length in [3, 4, 5]:
            if len(colors) >= streak_length:
                last_streak = colors[-streak_length:]
                if all(c == last_streak[0] for c in last_streak) and last_streak[0] != 'green':
                    opposite = 'black' if last_streak[0] == 'red' else 'red'
                    confidence = 0.8 + (streak_length - 3) * 0.1
                    
                    return {
                        'should_bet': True,
                        'target': opposite,
                        'confidence': confidence,
                        'pattern': f'{streak_length}_streak',
                        'reason': f'{streak_length} {last_streak[0]} streak detected'
                    }
        
        return {'should_bet': False, 'confidence': 0}
    
    def _ml_predict(self, features: np.ndarray) -> Dict:
        """ML-based prediction"""
        try:
            if len(self.feature_history) < self.min_samples_for_learning:
                return {'confidence': 0, 'target': None, 'reason': 'Insufficient training data'}
            
            # Scale features
            features_scaled = self.scaler.transform(features.reshape(1, -1))
            
            # Predict
            prediction = self.ml_model.predict(features_scaled)[0]
            probabilities = self.ml_model.predict_proba(features_scaled)[0]
            
            # Map prediction to target
            target_mapping = {0: 'red', 1: 'black', 2: 'green'}
            target = target_mapping.get(prediction, 'red')
            
            confidence = max(probabilities)
            
            return {
                'confidence': confidence,
                'target': target,
                'reason': f'ML prediction with {confidence:.2f} confidence'
            }
            
        except Exception as e:
            print(f"ML prediction error: {e}")
            return {'confidence': 0, 'target': None, 'reason': 'ML model error'}
    
    def _update_performance_tracking(self, pattern: str, confidence: float):
        """Update pattern performance tracking"""
        if pattern is None:
            return
        
        if pattern not in self.pattern_performance:
            self.pattern_performance[pattern] = {
                'uses': 0,
                'successes': 0,
                'total_confidence': 0,
                'avg_confidence': 0,
                'success_rate': 0
            }
        
        self.pattern_performance[pattern]['uses'] += 1
        self.pattern_performance[pattern]['total_confidence'] += confidence
        self.pattern_performance[pattern]['avg_confidence'] = (
            self.pattern_performance[pattern]['total_confidence'] / 
            self.pattern_performance[pattern]['uses']
        )
        
        # Adaptive weight adjustment
        if self.pattern_performance[pattern]['success_rate'] > 0.7:
            # Increase weight for successful patterns
            pattern_type = self._get_pattern_type(pattern)
            if pattern_type in self.adaptive_weights:
                self.adaptive_weights[pattern_type] = min(
                    self.adaptive_weights[pattern_type] + 0.01, 1.0
                )
        elif self.pattern_performance[pattern]['success_rate'] < 0.4:
            # Decrease weight for unsuccessful patterns
            pattern_type = self._get_pattern_type(pattern)
            if pattern_type in self.adaptive_weights:
                self.adaptive_weights[pattern_type] = max(
                    self.adaptive_weights[pattern_type] - 0.01, 0.1
                )
    
    def _get_pattern_type(self, pattern: str) -> str:
        """Get pattern type for weight adjustment"""
        if 'streak' in pattern:
            return 'streak_patterns'
        elif 'gap' in pattern:
            return 'gap_patterns'
        elif 'frequency' in pattern:
            return 'frequency_patterns'
        elif 'math' in pattern:
            return 'mathematical_patterns'
        elif 'ml' in pattern:
            return 'ml_predictions'
        else:
            return 'streak_patterns'
    
    def _adaptive_learning(self, results: List[GameResult], features: np.ndarray, predicted_target: str):
        """Adaptive learning from results"""
        if len(results) < 2:
            return
        
        # Get actual result
        actual_result = results[-1]
        actual_color = self._get_color_by_number(actual_result.number)
        
        # Create target label
        target_mapping = {'red': 0, 'black': 1, 'green': 2}
        actual_target = target_mapping.get(actual_color, 0)
        
        # Store for training
        self.feature_history.append(features)
        self.target_history.append(actual_target)
        
        # Update pattern success
        if predicted_target:
            success = 1 if predicted_target == actual_color else 0
            self._update_pattern_success(predicted_target, success)
        
        # Retrain model periodically
        self.samples_since_retrain += 1
        if (self.samples_since_retrain >= self.retrain_interval and 
            len(self.feature_history) >= self.min_samples_for_learning):
            self._retrain_model()
    
    def _update_pattern_success(self, pattern: str, success: int):
        """Update pattern success tracking"""
        if pattern not in self.pattern_performance:
            return
        
        if success:
            self.pattern_performance[pattern]['successes'] += 1
        
        total_uses = self.pattern_performance[pattern]['uses']
        total_successes = self.pattern_performance[pattern]['successes']
        self.pattern_performance[pattern]['success_rate'] = total_successes / total_uses
    
    def _retrain_model(self):
        """Retrain ML model with new data"""
        try:
            if len(self.feature_history) < self.min_samples_for_learning:
                return
            
            # Prepare training data
            X = np.array(self.feature_history)
            y = np.array(self.target_history)
            
            # Scale features
            X_scaled = self.scaler.fit_transform(X)
            
            # Train model
            self.ml_model.fit(X_scaled, y)
            
            # Save models
            self.save_models()
            
            # Reset counter
            self.samples_since_retrain = 0
            
            print(f"🧠 ML model retrained with {len(X)} samples")
            
        except Exception as e:
            print(f"Model retraining error: {e}")
    
    def _get_color_by_number(self, number: int) -> str:
        """Get color by number"""
        if number == 0:
            return 'green'
        elif number in [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]:
            return 'red'
        else:
            return 'black'
    
    def save_models(self):
        """Save ML models and performance data"""
        try:
            os.makedirs('data', exist_ok=True)
            
            # Save ML model
            joblib.dump(self.ml_model, self.model_file)
            joblib.dump(self.scaler, self.scaler_file)
            
            # Save performance data
            with open(self.performance_file, 'w') as f:
                json.dump({
                    'pattern_performance': self.pattern_performance,
                    'adaptive_weights': self.adaptive_weights,
                    'samples_trained': len(self.feature_history)
                }, f, indent=2)
            
            print("💾 Models and performance data saved")
            
        except Exception as e:
            print(f"Error saving models: {e}")
    
    def load_models(self):
        """Load existing ML models and performance data"""
        try:
            # Load ML model
            if os.path.exists(self.model_file):
                self.ml_model = joblib.load(self.model_file)
                print("📂 ML model loaded")
            
            # Load scaler
            if os.path.exists(self.scaler_file):
                self.scaler = joblib.load(self.scaler_file)
                print("📂 Scaler loaded")
            
            # Load performance data
            if os.path.exists(self.performance_file):
                with open(self.performance_file, 'r') as f:
                    data = json.load(f)
                    self.pattern_performance = data.get('pattern_performance', {})
                    self.adaptive_weights = data.get('adaptive_weights', self.adaptive_weights)
                    samples_trained = data.get('samples_trained', 0)
                    print(f"📂 Performance data loaded ({samples_trained} samples)")
            
        except Exception as e:
            print(f"Error loading models: {e}")
    
    def get_performance_summary(self) -> Dict:
        """Get comprehensive performance summary"""
        return {
            'patterns_tracked': len(self.pattern_performance),
            'samples_trained': len(self.feature_history),
            'adaptive_weights': self.adaptive_weights.copy(),
            'pattern_performance': self.pattern_performance.copy(),
            'model_accuracy': self._calculate_model_accuracy(),
            'best_patterns': self._get_best_patterns()
        }
    
    def _calculate_model_accuracy(self) -> float:
        """Calculate model accuracy"""
        if len(self.feature_history) < 10:
            return 0.0
        
        try:
            X = np.array(self.feature_history)
            y = np.array(self.target_history)
            X_scaled = self.scaler.transform(X)
            
            accuracy = self.ml_model.score(X_scaled, y)
            return accuracy
            
        except:
            return 0.0
    
    def _get_best_patterns(self) -> List[Dict]:
        """Get best performing patterns"""
        patterns = []
        
        for pattern, perf in self.pattern_performance.items():
            if perf['uses'] >= 5:  # Minimum uses
                patterns.append({
                    'name': pattern,
                    'success_rate': perf['success_rate'],
                    'uses': perf['uses'],
                    'avg_confidence': perf['avg_confidence']
                })
        
        # Sort by success rate
        patterns.sort(key=lambda x: x['success_rate'], reverse=True)
        
        return patterns[:5]  # Top 5 patterns
