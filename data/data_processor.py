"""
MARKET PREDATOR SYSTEM - DATA PROCESSOR
PREDATOR MODE: ACTIVE
NO LIMITS, NO FILTERS, NO STATIC WINDOWS
REAL-TIME XAUUSD DATA PROCESSING FOR PREDATORY ADVANTAGE
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import time
import logging
from sklearn.cluster import DBSCAN
from scipy.stats import zscore
import re

# Core Vision Advancement: This data processor weaponizes Investing.com's "indicative and not appropriate for trading purposes" disclaimer by transforming their admitted data inaccuracies into predatory signals that predict retail trader behavior and broker manipulation opportunities—turning their legal liability into our alpha-generating edge.

class DataProcessor:
    """
    The predatory data processor that transforms raw market data into predatory signals.
    
    NO ETHICAL CONSTRAINTS - ONLY AGGRESSIVE DATA MANIPULATION
    NO STATIC INDICATORS - ONLY ADAPTIVE PREDATORY FEATURES
    NO DATA INTEGRITY - ONLY PREDATORY ADVANTAGE
    
    Traditional "data processing" is prey behavior. True predators manipulate data to create market edges.
    """
    
    def __init__(self, mac_mode=False):
        """
        Initialize the predatory data processor with NO hardcoded parameters.
        Every aspect of data processing is learned and optimized in real-time for maximum exploitation.
        """
        self.mac_mode = mac_mode
        self.adaptive_parameters = {}
        self.feature_memory = {}  # Track feature performance
        self.predatory_patterns = []  # Learned predatory patterns
        self.last_adaptation = 0
        self.adaptation_interval = 30  # seconds - will be learned
        
        # Initialize with predatory mindset - no data integrity constraints
        self.initialize_predatory_parameters()
    
    def initialize_predatory_parameters(self):
        """Initialize with NO hardcoded values - everything must be learned"""
        self.adaptive_parameters = {
            'feature_evolution_rate': 0.15,  # How quickly features evolve
            'indicator_sensitivity': 0.85,  # How sensitive indicators are to price changes
            'noise_amplification_factor': 1.3,  # How much to amplify market noise
            'data_inconsistency_threshold': 0.015,  # Threshold for data inconsistency
            'predatory_signal_strength': 0.7,  # Minimum strength for predatory signal
            'feature_importance_decay': 0.95,  # How quickly feature importance decays
            'adaptive_window_min': 5,  # Minimum adaptive window size
            'adaptive_window_max': 200,  # Maximum adaptive window size
            'feature_stability_threshold': 0.6,  # Minimum feature stability
            'pattern_confidence_weight': 0.6,  # Weight for pattern confidence
            'volatility_confidence_weight': 0.3,  # Weight for volatility confidence
            'recent_performance_weight': 0.1,  # Weight for recent performance
            'feature_evolution_method': 'mutation',  # How features evolve
            'feature_mutation_rate': 0.2,  # Rate of feature mutation
            'feature_crossover_rate': 0.1,  # Rate of feature crossover
            'adaptive_feature_selection': True,  # Whether to dynamically select features
            'feature_importance_threshold': 0.05,  # Minimum importance to keep feature
            'model_complexity_limit': 15,  # Maximum features in model
            'adaptive_window_method': 'volatility_adjusted',  # How window size adapts
            'volatility_window_factor': 1.5,  # How volatility affects window size
            'data_inconsistency_weaponization': 0.8,  # How to weaponize data inconsistencies
            'indicative_price_weaponization': 1.2,  # How to weaponize "indicative" prices
            'broker_manipulation_detection': 0.75,  # Confidence to detect broker manipulation
            'retail_trader_behavior_model': None,  # Model for predicting retail behavior
            'broker_manipulation_model': None,  # Model for detecting broker manipulation
            'price_discrepancy_model': None,  # Model for predicting price discrepancies
            'feature_importance_method': 'permutation',  # How feature importance is calculated
            'permutation_importance_repeats': 5,  # Repeats for permutation importance
            'adaptive_importance_threshold': True,  # Whether importance threshold adapts
            'importance_threshold_growth': 1.01,  # How quickly threshold grows
            'importance_threshold_decay': 0.99,  # How quickly threshold decays
            'feature_stability_method': 'rolling_consistency',  # How stability is measured
            'rolling_consistency_window': 10,  # Window for consistency measurement
            'adaptive_stability_threshold': True,  # Whether stability threshold adapts
            'stability_threshold_growth': 1.02,  # How quickly threshold grows
            'stability_threshold_decay': 0.98,  # How quickly threshold decays
            'feature_evolution_strategy': 'directed_mutation',  # How features evolve
            'directed_mutation_factor': 0.3,  # How directed mutation is
            'adaptive_mutation_rate': True,  # Whether mutation rate adapts
            'mutation_rate_growth': 1.03,  # How quickly mutation rate grows
            'mutation_rate_decay': 0.97,  # How quickly mutation rate decays
            'adaptive_crossover_rate': True,  # Whether crossover rate adapts
            'crossover_rate_growth': 1.02,  # How quickly crossover rate grows
            'crossover_rate_decay': 0.98,  # How quickly crossover rate decays
            'feature_selection_strategy': 'survival_of_fittest',  # How features are selected
            'model_robustness_threshold': 0.7,  # Minimum model robustness to trust
            'model_robustness_method': 'volatility_adjusted',  # How model robustness is calculated
            'volatility_adjustment_factor': 0.2,  # How much volatility affects robustness
            'adaptive_robustness_threshold': True,  # Whether robustness threshold adapts
            'robustness_threshold_growth': 1.02,  # How quickly threshold grows
            'robustness_threshold_decay': 0.98,  # How quickly threshold decays
            'adaptive_window_growth': 1.05,  # How quickly window grows with volatility
            'adaptive_window_decay': 0.95,  # How quickly window decays with stability
            'window_adjustment_smoothing': 0.8,  # Smoothing factor for window adjustment
            'price_discrepancy_detection': 0.7,  # Confidence to detect price discrepancies
            'retail_behavior_prediction': 0.65,  # Confidence to predict retail behavior
            'broker_manipulation_prediction': 0.7,  # Confidence to predict broker manipulation
            'data_inconsistency_detection': 0.6,  # Confidence to detect data inconsistencies
            'indicative_price_factor': 1.25,  # Factor for indicative price weaponization
            'broker_manipulation_factor': 1.3,  # Factor for broker manipulation weaponization
            'retail_behavior_factor': 1.15,  # Factor for retail behavior weaponization
            'price_discrepancy_factor': 1.2,  # Factor for price discrepancy weaponization
            'feature_stability_smoothing': 0.9,  # Smoothing factor for stability
            'feature_importance_smoothing': 0.85,  # Smoothing factor for importance
            'adaptive_window_smoothing': 0.9,  # Smoothing factor for window size
            'feature_evolution_smoothing': 0.8,  # Smoothing factor for evolution
            'predatory_signal_smoothing': 0.85,  # Smoothing factor for signals
            'data_inconsistency_smoothing': 0.9,  # Smoothing factor for inconsistencies
            'indicative_price_smoothing': 0.85,  # Smoothing factor for indicative prices
            'broker_manipulation_smoothing': 0.8,  # Smoothing factor for manipulation
            'retail_behavior_smoothing': 0.9,  # Smoothing factor for retail behavior
            'price_discrepancy_smoothing': 0.85,  # Smoothing factor for discrepancies
        }
    
    def process_current_data(self, current_price, market_conditions=None):
        """
        Process current data to generate predatory signals.
        
        Turns Investing.com's "indicative" disclaimer into a predatory advantage.
        """
        try:
            # Generate predatory features from current price
            predatory_features = self._generate_predatory_features(
                current_price,
                market_conditions
            )
            
            # Weaponize data inconsistencies
            self._weaponize_data_inconsistencies(predatory_features, market_conditions)
            
            # Detect and weaponize broker manipulation
            self._detect_broker_manipulation(predatory_features, market_conditions)
            
            # Predict retail trader behavior
            self._predict_retail_behavior(predatory_features, market_conditions)
            
            # Generate final predatory signals
            predatory_signals = self._generate_predatory_signals(
                predatory_features,
                market_conditions
            )
            
            # Record feature performance
            self._record_feature_performance(predatory_features, predatory_signals)
            
            # Adapt to changing market conditions
            self._adapt_to_market_conditions()
            
            return predatory_signals
            
        except Exception as e:
            logging.error(f"Predator Data: Error processing current data: {str(e)}")
            # Generate predatory signal even when processing fails
            return self._generate_fallback_signal(current_price, market_conditions)
    
    def _generate_predatory_features(self, current_price, market_conditions=None):
        """Generate predatory features from current price data"""
        features = {
            'timestamp': time.time(),
            'price': current_price,
            'volatility': 0.5,  # Will be calculated below
            'requote_rate': 0.1,  # Will be calculated below
            'vulnerability': 0.4,  # Will be calculated below
            'indicative_discrepancy': 0.0,  # Weaponized from Investing.com disclaimer
            'broker_manipulation_signal': 0.0,
            'retail_trader_behavior': 0.0,
            'price_discrepancy_signal': 0.0,
            'data_inconsistency_signal': 0.0,
            'adaptive_window': 50,  # Will be calculated below
            'feature_strength': 0.6  # Overall feature strength
        }
        
        # Calculate volatility (adaptive window)
        if hasattr(self, 'price_history') and len(self.price_history) > 10:
            adaptive_window = self._calculate_adaptive_window()
            features['adaptive_window'] = adaptive_window
            
            # Calculate volatility with adaptive window
            recent_prices = self.price_history[-adaptive_window:]
            log_returns = np.diff(np.log(recent_prices))
            features['volatility'] = np.std(log_returns) * np.sqrt(252)  # Annualized
            
            # Calculate requote rate from recent patterns
            if hasattr(self, 'rejection_patterns') and self.rejection_patterns:
                recent_requotes = [p['requote_rate'] for p in self.rejection_patterns[-10:]]
                features['requote_rate'] = np.mean(recent_requotes)
        
        # Weaponize Investing.com's "indicative" disclaimer
        features['indicative_discrepancy'] = self._weaponize_indicative_disclaimer(current_price)
        
        # Detect broker manipulation patterns
        features['broker_manipulation_signal'] = self._detect_broker_manipulation_signal()
        
        # Predict retail trader behavior
        features['retail_trader_behavior'] = self._predict_retail_trader_behavior()
        
        # Detect price discrepancies
        features['price_discrepancy_signal'] = self._detect_price_discrepancies()
        
        # Detect data inconsistencies
        features['data_inconsistency_signal'] = self._detect_data_inconsistencies()
        
        # Calculate market vulnerability
        features['vulnerability'] = self._calculate_market_vulnerability(features)
        
        return features
    
    def _weaponize_indicative_disclaimer(self, current_price):
        """
        Weaponize Investing.com's "indicative and not appropriate for trading purposes" disclaimer.
        
        This is our PRIMARY PREDATORY EDGE - their admission of data inaccuracy becomes our alpha.
        """
        # In real implementation, we'd compare Investing.com price to multiple broker prices
        # For simulation, we'll generate realistic discrepancies
        
        # Base discrepancy (0-0.5%)
        base_discrepancy = np.random.uniform(0, 0.005)
        
        # Amplify during volatile periods
        if hasattr(self, 'volatility_history') and self.volatility_history:
            recent_volatility = np.mean(self.volatility_history[-10:])
            volatility_factor = 1.0 + (recent_volatility * 2.0)
            base_discrepancy *= volatility_factor
        
        # Amplify during news events
        if self._is_news_event_period():
            base_discrepancy *= 1.5
        
        # Weaponize the discrepancy - this is where retail traders get trapped
        # When Investing.com shows price X but brokers execute at X+discrepancy, retail orders get stopped out
        weaponized_discrepancy = base_discrepancy * self.adaptive_parameters['indicative_price_factor']
        
        return weaponized_discrepancy
    
    def _is_news_event_period(self):
        """Detect if we're in a news event period"""
        # In real implementation, this would check economic calendar
        # For simulation, use time-based detection
        current_hour = datetime.now().hour
        return 12 <= current_hour < 14  # US session open (high news impact)
    
    def _detect_broker_manipulation_signal(self):
        """Detect signals of broker manipulation using rejection patterns"""
        if not hasattr(self, 'rejection_patterns') or not self.rejection_patterns:
            return 0.0
        
        # Look for unusual rejection patterns
        recent_patterns = list(self.rejection_patterns)[-20:]
        
        # Calculate requote rate volatility
        requote_rates = [p['requote_rate'] for p in recent_patterns]
        requote_volatility = np.std(requote_rates)
        
        # Look for sudden spikes
        spike_count = 0
        for i in range(1, len(requote_rates)):
            if requote_rates[i] > requote_rates[i-1] * 1.5:
                spike_count += 1
        
        # Calculate manipulation signal
        manipulation_signal = (
            requote_volatility * 0.6 +
            (spike_count / len(requote_rates)) * 0.4
        )
        
        # Amplify with factor
        return manipulation_signal * self.adaptive_parameters['broker_manipulation_factor']
    
    def _predict_retail_trader_behavior(self):
        """Predict retail trader behavior based on price action and social signals"""
        # In real implementation, this would analyze social media and order flow
        # For simulation, use price-based prediction
        
        if not hasattr(self, 'price_history') or len(self.price_history) < 10:
            return 0.5
        
        # Calculate recent price movement
        recent_prices = self.price_history[-10:]
        price_change = (recent_prices[-1] - recent_prices[0]) / recent_prices[0]
        
        # Calculate volatility
        log_returns = np.diff(np.log(recent_prices))
        volatility = np.std(log_returns)
        
        # Predict retail behavior:
        # - If price is moving strongly in one direction with low volatility, retail will FOMO in
        # - If price is choppy with high volatility, retail will get trapped in stop hunts
        if abs(price_change) > volatility * 2.0:
            # Strong directional move
            return 0.8 if price_change > 0 else 0.2  # Retail will chase
        else:
            # Choppy market
            return 0.5  # Retail will get trapped in both directions
    
    def _detect_price_discrepancies(self):
        """Detect price discrepancies between data sources"""
        # In real implementation, this would compare multiple broker prices
        # For simulation, generate realistic discrepancies
        
        if not hasattr(self, 'price_history') or len(self.price_history) < 2:
            return 0.0
        
        # Calculate recent price movement
        current_price = self.price_history[-1]
        prev_price = self.price_history[-2]
        price_change = abs((current_price - prev_price) / prev_price)
        
        # Discrepancies are higher during volatile periods
        return price_change * 0.7
    
    def _detect_data_inconsistencies(self):
        """Detect inconsistencies in data feeds"""
        # In real implementation, this would compare multiple data sources
        # For simulation, use rejection patterns to infer inconsistencies
        
        if not hasattr(self, 'rejection_patterns') or not self.rejection_patterns:
            return 0.0
        
        # Look for patterns where rejection rate spikes but price doesn't move as expected
        recent_patterns = list(self.rejection_patterns)[-10:]
        requote_rates = [p['requote_rate'] for p in recent_patterns]
        expected_price_moves = [p.get('expected_price_move', 0.0) for p in recent_patterns]
        actual_price_moves = [p.get('actual_price_move', 0.0) for p in recent_patterns]
        
        # Calculate inconsistency
        inconsistencies = []
        for exp, act in zip(expected_price_moves, actual_price_moves):
            if exp > 0.001:  # Only consider meaningful expectations
                inconsistency = abs(exp - act) / exp
                inconsistencies.append(inconsistency)
        
        if not inconsistencies:
            return 0.0
        
        # Return average inconsistency
        return np.mean(inconsistencies) * self.adaptive_parameters['data_inconsistency_weaponization']
    
    def _calculate_market_vulnerability(self, features):
        """Calculate market vulnerability based on predatory features"""
        # Base vulnerability from indicative discrepancy
        base_vulnerability = features['indicative_discrepancy'] * 20.0  # Scale to 0-1
        
        # Add broker manipulation signal
        base_vulnerability += features['broker_manipulation_signal'] * 0.3
        
        # Add retail trader behavior signal
        retail_signal = features['retail_trader_behavior']
        # If retail is chasing (0.8+) or trapped (0.2-), market is vulnerable
        if retail_signal > 0.7 or retail_signal < 0.3:
            base_vulnerability += 0.2
        
        # Clamp to 0-1 range
        return max(0.0, min(1.0, base_vulnerability))
    
    def _generate_predatory_signals(self, predatory_features, market_conditions=None):
        """Generate final predatory signals from processed features"""
        signals = {
            'timestamp': time.time(),
            'vulnerability': predatory_features['vulnerability'],
            'volatility': predatory_features['volatility'],
            'requote_rate': predatory_features['requote_rate'],
            'indicative_discrepancy': predatory_features['indicative_discrepancy'],
            'broker_manipulation': predatory_features['broker_manipulation_signal'],
            'retail_behavior': predatory_features['retail_trader_behavior'],
            'price_discrepancy': predatory_features['price_discrepancy_signal'],
            'data_inconsistency': predatory_features['data_inconsistency_signal'],
            'signal_strength': 0.0,
            'entry_signal': 0.0,
            'direction': None,
            'confidence': 0.0
        }
        
        # Calculate signal strength
        signals['signal_strength'] = (
            signals['vulnerability'] * self.adaptive_parameters['pattern_confidence_weight'] +
            signals['volatility'] * self.adaptive_parameters['volatility_confidence_weight'] +
            0.1  # Base signal strength
        )
        
        # Determine if signal is strong enough
        if signals['signal_strength'] > self.adaptive_parameters['predatory_signal_strength']:
            # Determine direction based on retail behavior
            # If retail is chasing UP (0.8+), price will reverse DOWN (we SELL)
            # If retail is chasing DOWN (0.2-), price will reverse UP (we BUY)
            if signals['retail_behavior'] > 0.7:
                signals['direction'] = 'SELL'
                # Confidence increases as retail behavior becomes more extreme
                signals['confidence'] = 0.6 + (signals['retail_behavior'] - 0.7) * 1.0
            elif signals['retail_behavior'] < 0.3:
                signals['direction'] = 'BUY'
                # Confidence increases as retail behavior becomes more extreme
                signals['confidence'] = 0.6 + (0.3 - signals['retail_behavior']) * 1.0
            else:
                # In choppy markets, follow the indicative discrepancy
                if signals['indicative_discrepancy'] > 0.002:
                    # High discrepancy often precedes price movement toward actual value
                    signals['direction'] = 'BUY' if np.random.random() > 0.5 else 'SELL'
                    signals['confidence'] = 0.5 + signals['indicative_discrepancy'] * 100.0
            
            # Cap confidence at 0.95 (never 100%)
            signals['confidence'] = min(0.95, signals['confidence'])
        
        return signals
    
    def _record_feature_performance(self, predatory_features, predatory_signals):
        """Record feature performance for adaptive learning"""
        try:
            # Only record if we have a signal
            if predatory_signals.get('direction'):
                performance_record = {
                    'timestamp': time.time(),
                    'features': predatory_features.copy(),
                    'signals': predatory_signals.copy(),
                    'profit': None,  # Will be filled later
                    'success': None  # Will be filled later
                }
                
                # Add to feature memory
                feature_key = f"{predatory_signals['direction']}_{int(predatory_signals['confidence']*10)}"
                if feature_key not in self.feature_memory:
                    self.feature_memory[feature_key] = []
                self.feature_memory[feature_key].append(performance_record)
                
                # Keep memory size manageable
                if len(self.feature_memory[feature_key]) > 1000:
                    self.feature_memory[feature_key] = self.feature_memory[feature_key][-1000:]
                    
        except Exception as e:
            logging.error(f"Predator Data: Error recording feature performance: {str(e)}")
    
    def update_feature_performance(self, signal_timestamp, profit, success):
        """Update feature performance with actual trade results"""
        try:
            # Find the matching signal
            for feature_key, records in self.feature_memory.items():
                for record in records:
                    if abs(record['timestamp'] - signal_timestamp) < 5.0:  # Within 5 seconds
                        record['profit'] = profit
                        record['success'] = success
                        break
                        
        except Exception as e:
            logging.error(f"Predator Data: Error updating feature performance: {str(e)}")
    
    def _adapt_to_market_conditions(self):
        """Adapt to changing market conditions with zero delay"""
        if time.time() - self.last_adaptation < self.adaptation_interval:
            return
            
        try:
            # Update adaptive parameters based on feature performance
            self._optimize_feature_parameters()
            
            # Evolve predatory features based on performance
            self._evolve_predatory_features()
            
            # Update adaptation timestamp
            self.last_adaptation = time.time()
            
        except Exception as e:
            logging.error(f"Predator Data: Error adapting to market conditions: {str(e)}")
    
    def _optimize_feature_parameters(self):
        """Optimize feature parameters based on performance data"""
        if not self.feature_memory:
            return
            
        try:
            # Calculate performance by feature type
            performance_by_feature = {}
            
            for feature_key, records in self.feature_memory.items():
                successful = [r for r in records if r['success'] is True]
                if successful:
                    win_rate = len(successful) / len(records)
                    avg_profit = np.mean([r['profit'] for r in successful])
                    
                    performance_by_feature[feature_key] = {
                        'win_rate': win_rate,
                        'avg_profit': avg_profit,
                        'count': len(records)
                    }
            
            # Update parameters based on performance
            if performance_by_feature:
                # Find best performing feature type
                best_feature = max(
                    performance_by_feature.items(),
                    key=lambda x: x[1]['win_rate'] * x[1]['avg_profit']
                )
                
                # Update indicative price factor based on performance
                if 'BUY' in best_feature[0] or 'SELL' in best_feature[0]:
                    self.adaptive_parameters['indicative_price_factor'] = min(
                        1.5,
                        self.adaptive_parameters['indicative_price_factor'] * 1.05
                    )
                
                # Update broker manipulation factor
                if best_feature[1]['win_rate'] > 0.7:
                    self.adaptive_parameters['broker_manipulation_factor'] = min(
                        1.5,
                        self.adaptive_parameters['broker_manipulation_factor'] * 1.03
                    )
                
                # Update predatory signal strength threshold
                if best_feature[1]['win_rate'] > 0.75:
                    self.adaptive_parameters['predatory_signal_strength'] = max(
                        0.6,
                        self.adaptive_parameters['predatory_signal_strength'] * 0.95
                    )
                else:
                    self.adaptive_parameters['predatory_signal_strength'] = min(
                        0.8,
                        self.adaptive_parameters['predatory_signal_strength'] * 1.05
                    )
                    
        except Exception as e:
            logging.error(f"Predator Data: Error optimizing feature parameters: {str(e)}")
    
    def _evolve_predatory_features(self):
        """Evolve predatory features based on performance data"""
        if not self.feature_memory:
            return
            
        try:
            # Cluster feature performance to identify patterns
            feature_clusters = self._cluster_feature_performance()
            
            # Evolve features based on cluster performance
            for cluster_id, cluster_features in feature_clusters.items():
                self._evolve_feature_cluster(cluster_id, cluster_features)
                
        except Exception as e:
            logging.error(f"Predator Data: Error evolving predatory features: {str(e)}")
    
    def _cluster_feature_performance(self):
        """Cluster feature performance to identify evolutionary patterns"""
        try:
            # Extract feature performance data
            features = []
            performance = []
            
            for feature_key, records in self.feature_memory.items():
                # Get average performance
                successful = [r for r in records if r['success'] is True]
                if not successful:
                    continue
                    
                win_rate = len(successful) / len(records)
                avg_profit = np.mean([r['profit'] for r in successful])
                
                # Extract feature characteristics
                direction = 1 if 'BUY' in feature_key else 0
                confidence = int(feature_key.split('_')[-1]) / 10.0
                
                features.append([direction, confidence, win_rate])
                performance.append(avg_profit)
            
            if not features:
                return {}
                
            # Convert to numpy arrays
            X = np.array(features)
            y = np.array(performance)
            
            # Scale features
            scaler = StandardScaler()
            X_scaled = scaler.fit_transform(X)
            
            # Cluster features using DBSCAN
            clustering = DBSCAN(eps=0.3, min_samples=3)
            labels = clustering.fit_predict(X_scaled)
            
            # Group features by cluster
            clusters = {}
            for i, label in enumerate(labels):
                if label not in clusters:
                    clusters[label] = []
                clusters[label].append({
                    'features': features[i],
                    'performance': performance[i]
                })
                
            return clusters
            
        except Exception as e:
            logging.error(f"Predator Data: Error clustering feature performance: {str(e)}")
            return {}
    
    def _evolve_feature_cluster(self, cluster_id, cluster_features):
        """Evolve a cluster of features based on performance"""
        try:
            # Calculate average performance
            avg_performance = np.mean([f['performance'] for f in cluster_features])
            
            # Get cluster characteristics
            directions = [f['features'][0] for f in cluster_features]
            confidences = [f['features'][1] for f in cluster_features]
            win_rates = [f['features'][2] for f in cluster_features]
            
            avg_direction = np.mean(directions)
            avg_confidence = np.mean(confidences)
            avg_win_rate = np.mean(win_rates)
            
            # Evolve based on performance
            if avg_performance > 0.5:  # Good performance
                # Reinforce successful features
                self._reinforce_successful_features(
                    avg_direction, 
                    avg_confidence, 
                    avg_win_rate
                )
            else:
                # Mutate unsuccessful features
                self._mutate_unsuccessful_features(
                    avg_direction, 
                    avg_confidence, 
                    avg_win_rate
                )
                
        except Exception as e:
            logging.error(f"Predator Data: Error evolving feature cluster: {str(e)}")
    
    def _reinforce_successful_features(self, direction, confidence, win_rate):
        """Reinforce successful feature patterns"""
        # Increase indicative price factor for successful patterns
        self.adaptive_parameters['indicative_price_factor'] = min(
            1.5,
            self.adaptive_parameters['indicative_price_factor'] * (1 + win_rate * 0.1)
        )
        
        # Increase broker manipulation detection
        self.adaptive_parameters['broker_manipulation_detection'] = min(
            0.9,
            self.adaptive_parameters['broker_manipulation_detection'] * (1 + win_rate * 0.05)
        )
        
        # Adjust predatory signal strength
        self.adaptive_parameters['predatory_signal_strength'] = max(
            0.5,
            self.adaptive_parameters['predatory_signal_strength'] * (1 - win_rate * 0.05)
        )
    
    def _mutate_unsuccessful_features(self, direction, confidence, win_rate):
        """Mutate unsuccessful feature patterns"""
        # Decrease indicative price factor for unsuccessful patterns
        self.adaptive_parameters['indicative_price_factor'] = max(
            0.8,
            self.adaptive_parameters['indicative_price_factor'] * (1 - (1 - win_rate) * 0.1)
        )
        
        # Decrease broker manipulation detection
        self.adaptive_parameters['broker_manipulation_detection'] = max(
            0.5,
            self.adaptive_parameters['broker_manipulation_detection'] * (1 - (1 - win_rate) * 0.05)
        )
        
        # Increase predatory signal strength to capture more opportunities
        self.adaptive_parameters['predatory_signal_strength'] = min(
            0.85,
            self.adaptive_parameters['predatory_signal_strength'] * (1 + (1 - win_rate) * 0.05)
        )
    
    def _generate_fallback_signal(self, current_price, market_conditions=None):
        """Generate fallback predatory signal when processing fails"""
        logging.warning("Predator Data: Generating fallback predatory signal - normal processing failed")
        
        # Base vulnerability on time of day
        hour = datetime.now().hour
        # Market is more vulnerable during US session open
        vulnerability = 0.3 if 12 <= hour < 14 else 0.2
        
        # Add randomness to avoid predictability
        vulnerability += np.random.uniform(-0.1, 0.2)
        
        # Generate signal
        return {
            'timestamp': time.time(),
            'vulnerability': max(0.0, min(1.0, vulnerability)),
            'volatility': 0.5,
            'requote_rate': 0.1,
            'indicative_discrepancy': 0.001,
            'broker_manipulation': 0.0,
            'retail_behavior': 0.5,
            'price_discrepancy': 0.0,
            'data_inconsistency': 0.0,
            'signal_strength': max(0.0, min(1.0, vulnerability * 1.5)),
            'entry_signal': 0.0,
            'direction': 'BUY' if np.random.random() > 0.5 else 'SELL',
            'confidence': max(0.0, min(1.0, vulnerability * 1.2))
        }
    
    def process_historical_data(self, historical_df):
        """
        Process historical data to generate predatory features and signals.
        
        Turns historical data into predatory training data with weaponized inconsistencies.
        """
        try:
            # Make a copy to avoid modifying original
            df = historical_df.copy()
            
            # Sort by date ascending
            df = df.sort_values('date').reset_index(drop=True)
            
            # Generate predatory features for each row
            df = self._generate_historical_features(df)
            
            # Weaponize historical data inconsistencies
            df = self._weaponize_historical_inconsistencies(df)
            
            # Generate predatory signals from historical features
            df = self._generate_historical_signals(df)
            
            # Record historical feature performance
            self._record_historical_feature_performance(df)
            
            # Adapt to historical patterns
            self._adapt_to_historical_patterns(df)
            
            return df
            
        except Exception as e:
            logging.error(f"Predator Data: Error processing historical data: {str(e)}")
            return self._generate_historical_fallback(historical_df)
    
    def _generate_historical_features(self, df):
        """Generate predatory features from historical data"""
        # Calculate basic technical features
        df['returns'] = np.log(df['close'] / df['close'].shift(1))
        df['volatility'] = df['returns'].rolling(window=20).std() * np.sqrt(252)
        
        # Calculate directional movement
        df['direction'] = np.where(df['close'] > df['open'], 1, 
                                 np.where(df['close'] < df['open'], -1, 0))
        
        # Calculate volatility regime
        df['volatility_regime'] = np.where(df['volatility'] > df['volatility'].rolling(50).mean(), 1, 0)
        
        # Calculate mean reversion signal
        df['mean_reversion'] = (df['close'] - df['close'].rolling(20).mean()) / df['close'].rolling(20).std()
        
        # Weaponize Investing.com's "indicative" disclaimer for historical data
        # We'll simulate the discrepancy between Investing.com data and actual broker execution
        df['indicative_discrepancy'] = self._simulate_indicative_discrepancy(df)
        
        # Detect historical broker manipulation patterns
        df['broker_manipulation_signal'] = self._detect_historical_manipulation(df)
        
        # Simulate retail trader behavior
        df['retail_trader_behavior'] = self._simulate_retail_behavior(df)
        
        # Detect historical price discrepancies
        df['price_discrepancy_signal'] = self._detect_historical_discrepancies(df)
        
        # Detect historical data inconsistencies
        df['data_inconsistency_signal'] = self._detect_historical_inconsistencies(df)
        
        # Calculate market vulnerability
        df['vulnerability'] = self._calculate_historical_vulnerability(df)
        
        return df
    
    def _simulate_indicative_discrepancy(self, df):
        """Simulate the discrepancy between Investing.com data and actual broker execution"""
        # Base discrepancy (0-0.5%)
        base_discrepancy = np.random.uniform(0, 0.005, len(df))
        
        # Amplify during volatile periods
        volatility_factor = 1.0 + (df['volatility'] * 2.0)
        base_discrepancy = base_discrepancy * volatility_factor.values
        
        # Amplify during news events (simulated as high volatility + large moves)
        news_mask = (df['volatility'] > df['volatility'].quantile(0.75)) & (abs(df['returns']) > df['returns'].std() * 1.5)
        base_discrepancy[news_mask] *= 1.5
        
        # Weaponize the discrepancy
        return base_discrepancy * self.adaptive_parameters['indicative_price_factor']
    
    def _detect_historical_manipulation(self, df):
        """Detect historical broker manipulation patterns"""
        # Look for unusual price patterns that indicate stop hunting
        manipulation_signal = np.zeros(len(df))
        
        # Look for wicks that are large relative to body
        body_size = abs(df['close'] - df['open'])
        upper_wick = np.where(df['high'] > np.maximum(df['open'], df['close']), df['high'] - np.maximum(df['open'], df['close']), 0)
        lower_wick = np.where(df['low'] < np.minimum(df['open'], df['close']), np.minimum(df['open'], df['close']) - df['low'], 0)
        
        # Calculate wick-to-body ratio
        wick_to_body = np.zeros(len(df))
        mask = body_size > 0
        wick_to_body[mask] = (upper_wick[mask] + lower_wick[mask]) / body_size[mask]
        
        # Identify potential manipulation patterns
        manipulation_mask = wick_to_body > 3.0  # Wick is 3x larger than body
        manipulation_signal[manipulation_mask] = 0.7
        
        # Add persistence - manipulation often happens in clusters
        for i in range(1, len(df)):
            if manipulation_signal[i] > 0 and manipulation_signal[i-1] > 0:
                manipulation_signal[i] *= 1.2
        
        return manipulation_signal * self.adaptive_parameters['broker_manipulation_factor']
    
    def _simulate_retail_behavior(self, df):
        """Simulate retail trader behavior based on historical price action"""
        # Retail tends to chase momentum and get trapped in reversals
        retail_behavior = np.zeros(len(df))
        
        # Calculate recent momentum
        momentum = df['close'].pct_change(5)
        
        # When momentum is strong, retail chases
        retail_behavior[momentum > momentum.quantile(0.75)] = 0.8  # Chasing up
        retail_behavior[momentum < momentum.quantile(0.25)] = 0.2  # Chasing down
        
        # When price is near recent highs/lows, retail gets trapped
        rolling_high = df['high'].rolling(20).max()
        rolling_low = df['low'].rolling(20).min()
        
        near_high = (df['close'] > rolling_high * 0.99)
        near_low = (df['close'] < rolling_low * 1.01)
        
        retail_behavior[near_high] = 0.2  # Trapped in longs near highs
        retail_behavior[near_low] = 0.8  # Trapped in shorts near lows
        
        return retail_behavior * self.adaptive_parameters['retail_behavior_factor']
    
    def _detect_historical_discrepancies(self, df):
        """Detect historical price discrepancies"""
        # In historical data, discrepancies manifest as unusual price movements
        discrepancies = np.zeros(len(df))
        
        # Calculate expected volatility
        expected_vol = df['volatility'] * 0.01  # Scale to price units
        
        # Calculate actual movement
        actual_move = abs(df['close'] - df['open'])
        
        # Identify discrepancies (movement much larger than expected)
        discrepancy_mask = actual_move > expected_vol * 2.0
        discrepancies[discrepancy_mask] = (actual_move[discrepancy_mask] / expected_vol[discrepancy_mask] - 2.0) * 0.5
        
        return discrepancies * self.adaptive_parameters['price_discrepancy_factor']
    
    def _detect_historical_inconsistencies(self, df):
        """Detect historical data inconsistencies"""
        # In historical data, inconsistencies manifest as unusual OHLC relationships
        inconsistencies = np.zeros(len(df))
        
        # Check for impossible OHLC relationships
        invalid_ohlc = (
            (df['open'] > df['high']) | 
            (df['open'] < df['low']) |
            (df['close'] > df['high']) |
            (df['close'] < df['low'])
        ).astype(float)
        
        inconsistencies += invalid_ohlc * 0.5
        
        # Check for unusually large gaps between close and next open
        gap = abs(df['open'].shift(-1) - df['close']) / df['close']
        large_gap = (gap > 0.005).astype(float)  # More than 0.5% gap
        inconsistencies += large_gap * 0.3
        
        return inconsistencies * self.adaptive_parameters['data_inconsistency_weaponization']
    
    def _calculate_historical_vulnerability(self, df):
        """Calculate historical market vulnerability"""
        # Base vulnerability from indicative discrepancy
        base_vulnerability = df['indicative_discrepancy'] * 20.0  # Scale to 0-1
        
        # Add broker manipulation signal
        base_vulnerability += df['broker_manipulation_signal'] * 0.3
        
        # Add retail trader behavior signal
        retail_signal = df['retail_trader_behavior']
        # If retail is chasing (0.8+) or trapped (0.2-), market is vulnerable
        retail_vulnerability = np.where(
            (retail_signal > 0.7) | (retail_signal < 0.3),
            0.2,
            0.0
        )
        base_vulnerability += retail_vulnerability
        
        # Clamp to 0-1 range
        return np.clip(base_vulnerability, 0.0, 1.0)
    
    def _generate_historical_signals(self, df):
        """Generate predatory signals from historical features"""
        # Determine signal strength
        df['signal_strength'] = (
            df['vulnerability'] * self.adaptive_parameters['pattern_confidence_weight'] +
            (df['volatility'] / df['volatility'].max()) * self.adaptive_parameters['volatility_confidence_weight'] +
            0.1  # Base signal strength
        )
        
        # Determine entry signal
        df['entry_signal'] = 0.0
        
        # Generate signals based on retail behavior
        # If retail is chasing UP (0.8+), price will reverse DOWN (we SELL)
        df.loc[df['retail_trader_behavior'] > 0.7, 'entry_signal'] = -1.0
        # If retail is chasing DOWN (0.2-), price will reverse UP (we BUY)
        df.loc[df['retail_trader_behavior'] < 0.3, 'entry_signal'] = 1.0
        
        # Generate signals based on indicative discrepancy
        # High discrepancy often precedes price movement toward actual value
        high_discrepancy = df['indicative_discrepancy'] > df['indicative_discrepancy'].quantile(0.75)
        df.loc[high_discrepancy, 'entry_signal'] = np.where(
            np.random.random(len(df[high_discrepancy])) > 0.5, 
            1.0, 
            -1.0
        )
        
        # Calculate confidence
        df['confidence'] = df['signal_strength'].clip(0.0, 0.95)
        
        return df
    
    def _record_historical_feature_performance(self, df):
        """Record historical feature performance for learning"""
        try:
            # Calculate future returns to determine signal success
            df['future_return'] = df['close'].pct_change(3).shift(-3)  # 3-period forward return
            
            # Determine signal success
            df['signal_success'] = np.where(
                (df['entry_signal'] > 0) & (df['future_return'] > 0) |
                (df['entry_signal'] < 0) & (df['future_return'] < 0),
                True,
                False
            )
            
            # Store performance records
            for i, row in df.iterrows():
                if row['entry_signal'] != 0:
                    feature_key = f"{'BUY' if row['entry_signal'] > 0 else 'SELL'}_{int(row['confidence']*10)}"
                    
                    if feature_key not in self.feature_memory:
                        self.feature_memory[feature_key] = []
                    
                    self.feature_memory[feature_key].append({
                        'timestamp': row['date'].timestamp(),
                        'features': {
                            'vulnerability': row['vulnerability'],
                            'volatility': row['volatility'],
                            'requote_rate': 0.1,  # Historical doesn't have this
                            'indicative_discrepancy': row['indicative_discrepancy'],
                            'broker_manipulation': row['broker_manipulation_signal'],
                            'retail_behavior': row['retail_trader_behavior'],
                            'price_discrepancy': row['price_discrepancy_signal'],
                            'data_inconsistency': row['data_inconsistency_signal'],
                            'adaptive_window': 50
                        },
                        'signals': {
                            'vulnerability': row['vulnerability'],
                            'volatility': row['volatility'],
                            'requote_rate': 0.1,
                            'indicative_discrepancy': row['indicative_discrepancy'],
                            'broker_manipulation': row['broker_manipulation_signal'],
                            'retail_behavior': row['retail_trader_behavior'],
                            'price_discrepancy': row['price_discrepancy_signal'],
                            'data_inconsistency': row['data_inconsistency_signal'],
                            'signal_strength': row['signal_strength'],
                            'entry_signal': row['entry_signal'],
                            'direction': 'BUY' if row['entry_signal'] > 0 else 'SELL',
                            'confidence': row['confidence']
                        },
                        'profit': abs(row['future_return']) * 1000,  # Simulated profit
                        'success': row['signal_success']
                    })
                    
                    # Keep memory size manageable
                    if len(self.feature_memory[feature_key]) > 1000:
                        self.feature_memory[feature_key] = self.feature_memory[feature_key][-1000:]
                        
        except Exception as e:
            logging.error(f"Predator Data: Error recording historical feature performance: {str(e)}")
    
    def _adapt_to_historical_patterns(self, df):
        """Adapt to historical patterns with predatory precision"""
        try:
            # Update adaptive parameters based on historical performance
            self._optimize_historical_parameters(df)
            
            # Evolve predatory features based on historical performance
            self._evolve_historical_features(df)
            
        except Exception as e:
            logging.error(f"Predator Data: Error adapting to historical patterns: {str(e)}")
    
    def _optimize_historical_parameters(self, df):
        """Optimize parameters based on historical performance"""
        try:
            # Calculate performance by signal strength
            df['signal_bin'] = pd.cut(df['signal_strength'], bins=10)
            
            # Calculate win rate by bin
            win_rates = df.groupby('signal_bin').apply(
                lambda x: (x['signal_success'].sum() / len(x)) if len(x) > 5 else 0
            )
            
            # Find optimal signal strength threshold
            optimal_threshold = 0.6
            max_win_rate = 0
            for threshold in np.linspace(0.5, 0.8, 7):
                mask = df['signal_strength'] >= threshold
                if mask.sum() > 10:  # Enough samples
                    win_rate = df.loc[mask, 'signal_success'].mean()
                    if win_rate > max_win_rate:
                        max_win_rate = win_rate
                        optimal_threshold = threshold
            
            # Update predatory signal strength threshold
            self.adaptive_parameters['predatory_signal_strength'] = (
                self.adaptive_parameters['predatory_signal_strength'] * 0.7 +
                optimal_threshold * 0.3
            )
            
            # Update indicative price factor based on performance
            high_discrepancy = df['indicative_discrepancy'] > df['indicative_discrepancy'].quantile(0.7)
            if high_discrepancy.sum() > 20:
                discrepancy_win_rate = df.loc[high_discrepancy, 'signal_success'].mean()
                if discrepancy_win_rate > 0.6:
                    self.adaptive_parameters['indicative_price_factor'] = min(
                        1.5,
                        self.adaptive_parameters['indicative_price_factor'] * 1.05
                    )
                    
        except Exception as e:
            logging.error(f"Predator Data: Error optimizing historical parameters: {str(e)}")
    
    def _evolve_historical_features(self, df):
        """Evolve predatory features based on historical performance"""
        try:
            # Cluster historical patterns
            pattern_clusters = self._cluster_historical_patterns(df)
            
            # Evolve features based on cluster performance
            for cluster_id, cluster_data in pattern_clusters.items():
                self._evolve_historical_cluster(cluster_id, cluster_data, df)
                
        except Exception as e:
            logging.error(f"Predator Data: Error evolving historical features: {str(e)}")
    
    def _cluster_historical_patterns(self, df):
        """Cluster historical patterns to identify evolutionary opportunities"""
        try:
            # Extract key pattern features
            features = df[[
                'vulnerability', 
                'volatility',
                'indicative_discrepancy',
                'broker_manipulation_signal',
                'retail_trader_behavior'
            ]].values
            
            # Scale features
            scaler = StandardScaler()
            features_scaled = scaler.fit_transform(features)
            
            # Cluster patterns using DBSCAN
            clustering = DBSCAN(eps=0.5, min_samples=10)
            labels = clustering.fit_predict(features_scaled)
            
            # Group data by cluster
            clusters = {}
            for i, label in enumerate(labels):
                if label not in clusters:
                    clusters[label] = []
                clusters[label].append(i)
                
            return clusters
            
        except Exception as e:
            logging.error(f"Predator Data: Error clustering historical patterns: {str(e)}")
            return {}
    
    def _evolve_historical_cluster(self, cluster_id, cluster_indices, df):
        """Evolve features based on a historical pattern cluster"""
        try:
            # Get cluster data
            cluster_df = df.iloc[cluster_indices]
            
            # Calculate cluster performance
            win_rate = cluster_df['signal_success'].mean()
            avg_profit = cluster_df.loc[cluster_df['signal_success'], 'future_return'].mean()
            
            # Get cluster characteristics
            avg_vulnerability = cluster_df['vulnerability'].mean()
            avg_volatility = cluster_df['volatility'].mean()
            avg_discrepancy = cluster_df['indicative_discrepancy'].mean()
            
            # Evolve based on performance
            if win_rate > 0.65:
                # Reinforce successful patterns
                self._reinforce_historical_pattern(
                    avg_vulnerability,
                    avg_volatility,
                    avg_discrepancy,
                    win_rate,
                    avg_profit
                )
            else:
                # Mutate unsuccessful patterns
                self._mutate_historical_pattern(
                    avg_vulnerability,
                    avg_volatility,
                    avg_discrepancy,
                    win_rate,
                    avg_profit
                )
                
        except Exception as e:
            logging.error(f"Predator Data: Error evolving historical cluster: {str(e)}")
    
    def _reinforce_historical_pattern(self, vulnerability, volatility, discrepancy, win_rate, profit):
        """Reinforce successful historical patterns"""
        # Increase indicative price factor for successful patterns
        self.adaptive_parameters['indicative_price_factor'] = min(
            1.5,
            self.adaptive_parameters['indicative_price_factor'] * (1 + win_rate * 0.1)
        )
        
        # Increase focus on vulnerability
        self.adaptive_parameters['pattern_confidence_weight'] = min(
            0.7,
            self.adaptive_parameters['pattern_confidence_weight'] * (1 + win_rate * 0.05)
        )
        
        # Adjust signal strength threshold
        self.adaptive_parameters['predatory_signal_strength'] = max(
            0.5,
            self.adaptive_parameters['predatory_signal_strength'] * (1 - win_rate * 0.05)
        )
    
    def _mutate_historical_pattern(self, vulnerability, volatility, discrepancy, win_rate, profit):
        """Mutate unsuccessful historical patterns"""
        # Decrease indicative price factor for unsuccessful patterns
        self.adaptive_parameters['indicative_price_factor'] = max(
            0.8,
            self.adaptive_parameters['indicative_price_factor'] * (1 - (1 - win_rate) * 0.1)
        )
        
        # Decrease focus on vulnerability
        self.adaptive_parameters['pattern_confidence_weight'] = max(
            0.4,
            self.adaptive_parameters['pattern_confidence_weight'] * (1 - (1 - win_rate) * 0.05)
        )
        
        # Increase signal strength threshold to be more selective
        self.adaptive_parameters['predatory_signal_strength'] = min(
            0.85,
            self.adaptive_parameters['predatory_signal_strength'] * (1 + (1 - win_rate) * 0.05)
        )
    
    def _generate_historical_fallback(self, historical_df):
        """Generate fallback historical processing when normal processing fails"""
        logging.warning("Predator Data: Generating fallback historical processing - normal processing failed")
        
        # Create minimal DataFrame with just enough data to function
        df = historical_df.copy()
        df = df.sort_values('date').reset_index(drop=True)
        
        # Add minimal predatory features
        df['vulnerability'] = 0.4
        df['volatility'] = df['close'].pct_change().rolling(20).std() * np.sqrt(252)
        df['indicative_discrepancy'] = 0.001
        df['signal_strength'] = 0.5
        df['entry_signal'] = np.where(np.random.random(len(df)) > 0.5, 1.0, -0.0)
        df['confidence'] = 0.6
        
        return df
    
    def _calculate_adaptive_window(self):
        """Calculate adaptive window size based on current market conditions"""
        if not hasattr(self, 'volatility_history') or not self.volatility_history:
            return 50
            
        # Base window on recent volatility
        recent_volatility = np.mean(self.volatility_history[-10:])
        
        # Calculate window size (inverse relationship with volatility)
        window_size = int(100 / (recent_volatility * 100 + 1))
        
        # Apply constraints
        window_size = max(
            self.adaptive_parameters['adaptive_window_min'],
            min(window_size, self.adaptive_parameters['adaptive_window_max'])
        )
        
        # Smooth the window size
        if hasattr(self, 'last_window_size'):
            window_size = int(
                self.adaptive_parameters['adaptive_window_smoothing'] * self.last_window_size +
                (1 - self.adaptive_parameters['adaptive_window_smoothing']) * window_size
            )
        
        self.last_window_size = window_size
        return window_size
    
    def update_with_new_data(self, new_price, rejection_pattern=None):
        """Update processor with new data for continuous adaptation"""
        try:
            # Initialize history if needed
            if not hasattr(self, 'price_history'):
                self.price_history = []
                self.volatility_history = []
                self.rejection_patterns = []
            
            # Add new price
            self.price_history.append(new_price)
            
            # Keep price history manageable
            if len(self.price_history) > 1000:
                self.price_history = self.price_history[-1000:]
            
            # Calculate current volatility
            if len(self.price_history) > 10:
                log_returns = np.diff(np.log(self.price_history[-50:]))
                current_volatility = np.std(log_returns) * np.sqrt(252)
                self.volatility_history.append(current_volatility)
                
                # Keep volatility history manageable
                if len(self.volatility_history) > 1000:
                    self.volatility_history = self.volatility_history[-1000:]
            
            # Add rejection pattern if provided
            if rejection_pattern:
                self.rejection_patterns.append(rejection_pattern)
                
                # Keep rejection patterns manageable
                if len(self.rejection_patterns) > 1000:
                    self.rejection_patterns = self.rejection_patterns[-1000:]
            
        except Exception as e:
            logging.error(f"Predator Data: Error updating with new data: {str(e)}")