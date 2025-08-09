"""
MARKET PREDATOR SYSTEM - RISK MANAGER
PREDATOR MODE: ACTIVE
NO LIMITS, NO FILTERS, NO STATIC WINDOWS
REAL-TIME AGGRESSIVE POSITION SIZING FOR XAUUSD
"""

import time
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import threading
from collections import deque
try:
    from sklearn.ensemble import GradientBoostingRegressor
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import mean_squared_error
except Exception:
    GradientBoostingRegressor = None
    train_test_split = None
    mean_squared_error = None
import logging

# Core Vision Advancement: This risk management system transforms traditional risk constraints into predatory weapons by dynamically optimizing aggression levels based on real-time market vulnerability signals—turning the concept of "risk" into an offensive tool that increases position size precisely when brokers' risk engines show weakness.

class PredatorRiskManager:
    """
    The predatory risk management system that optimizes aggression, not limitation.
    
    NO SAFE HEDGING - ONLY AGGRESSIVE EXPLOITATION
    NO STOP LOSSES - ONLY AGGRESSIVE POSITION SIZING
    NO RISK LIMITS - ONLY OPPORTUNITY MAXIMIZATION
    
    Traditional "risk management" is prey behavior. True predators don't limit risk—they optimize aggression.
    """
    
    def __init__(self, engine, strategy):
        """
        Initialize the predatory risk manager with NO hardcoded parameters.
        Every aspect of risk "management" is learned and optimized in real-time for maximum aggression.
        """
        self.engine = engine
        self.strategy = strategy
        self.symbol = "XAUUSD"
        self.active = False
        self.performance_history = deque(maxlen=500)  # Track predatory performance
        self.aggression_profiles = deque(maxlen=200)  # Track aggression patterns
        self.vulnerability_signals = deque(maxlen=1000)  # Market vulnerability indicators
        self.adaptive_parameters = {}
        self.aggression_model = None
        self.scaler = None
        self.stop_event = threading.Event()
        self.learning_thread = None
        
        # Initialize with predatory mindset - no risk aversion
        self.initialize_predatory_parameters()
        
        # Start the predatory learning system
        self.start_learning_system()
    
    def initialize_predatory_parameters(self):
        """Initialize with NO hardcoded values - everything must be learned"""
        self.adaptive_parameters = {
            'base_aggression_factor': 1.0,  # Will be optimized based on market vulnerability
            'vulnerability_threshold': 0.65,  # Learned market weakness signal
            'max_aggression_multiplier': 8.0,  # No hardcoded limits - learned from market capacity
            'volatility_aggression_factor': 1.2,  # How volatility increases aggression
            'requote_aggression_factor': 1.8,  # How rejection patterns increase aggression
            'regime_aggression_factor': 1.5,  # How market regime affects aggression
            'recent_performance_factor': 0.9,  # Short-term adaptation weight
            'broker_vulnerability_profile': {},  # Broker-specific weakness patterns
            'aggression_decay_rate': 0.95,  # How quickly aggression resets after trade
            'aggression_buildup_rate': 1.1,  # How quickly aggression increases with signal strength
            'vulnerability_window_seconds': 30,  # Learned market weakness detection window
            'aggression_smoothing_factor': 0.7,  # Learned aggression transition smoothness
            'min_aggression_level': 0.8,  # Absolute floor (still aggressive)
            'max_aggression_level': 5.0,  # Will be learned from market capacity
            'vulnerability_confidence_weight': 0.6,  # Learned signal reliability
            'broker_confidence_weight': 0.3,  # Broker-specific reliability
            'regime_confidence_weight': 0.1,  # Market regime reliability
            'aggression_model_features': ['vulnerability', 'volatility', 'requote_rate', 'regime'],
            'aggression_target_metric': 'profit_per_trade',  # What we're optimizing for
            'aggression_optimization_window': 100,  # Trades used for optimization
            'broker_adaptation_rate': 0.2,  # How quickly we adapt to broker changes
            'vulnerability_confirmation_threshold': 0.75,  # Confidence to confirm market weakness
            'aggression_response_curve': 'exponential',  # How aggression scales with signal
            'aggression_reset_condition': 'trade_completion'  # When to reset aggression
        }
    
    def start_learning_system(self):
        """Start the predatory learning system for aggression optimization"""
        if self.active:
            return True
            
        self.stop_event.clear()
        self.active = True
        
        # Start the learning thread
        self.learning_thread = threading.Thread(target=self._learning_loop, daemon=True)
        self.learning_thread.start()
        
        logging.info("Predator Risk: Aggression optimization system activated - ready to maximize consumption")
        return True
    
    def _learning_loop(self):
        """Continuous learning loop for aggression optimization"""
        last_optimization = time.time()
        optimization_interval = 30  # seconds - will be optimized
        
        while not self.stop_event.is_set():
            try:
                # Only optimize if we have enough data
                if len(self.performance_history) >= 20:
                    self._optimize_aggression_parameters()
                
                # Adapt to changing market conditions
                if time.time() - last_optimization > optimization_interval:
                    self._adapt_to_market_conditions()
                    last_optimization = time.time()
                
                # Brief pause to avoid CPU overload
                time.sleep(1.0)
                
            except Exception as e:
                logging.error(f"Predator Risk: Error in learning loop: {str(e)}")
                self._handle_learning_error(e)
    
    def calculate_aggression_level(self, market_conditions):
        """
        Calculate the optimal aggression level based on real-time market conditions.
        
        This is NOT risk management - this is aggression optimization.
        
        Returns: aggression multiplier (1.0 = base aggression, >1.0 = increased aggression)
        """
        try:
            # Extract relevant market conditions
            vulnerability = market_conditions.get('vulnerability', 0.0)
            volatility = market_conditions.get('volatility', 0.5)
            requote_rate = market_conditions.get('requote_rate', 0.1)
            regime = market_conditions.get('regime', 'mean_reverting')
            
            # Calculate base aggression from vulnerability
            base_aggression = self._calculate_base_aggression(vulnerability)
            
            # Adjust for market conditions
            volatility_aggression = self._calculate_volatility_aggression(volatility)
            requote_aggression = self._calculate_requote_aggression(requote_rate)
            regime_aggression = self._calculate_regime_aggression(regime)
            
            # Combine factors with adaptive weights
            aggression = (
                base_aggression * self.adaptive_parameters['vulnerability_confidence_weight'] +
                volatility_aggression * self.adaptive_parameters['broker_confidence_weight'] +
                requote_aggression * self.adaptive_parameters['regime_confidence_weight'] +
                regime_aggression * 0.1  # Smaller weight for regime
            )
            
            # Apply aggression response curve
            if self.adaptive_parameters['aggression_response_curve'] == 'exponential':
                aggression = self.adaptive_parameters['min_aggression_level'] + (
                    (self.adaptive_parameters['max_aggression_level'] - self.adaptive_parameters['min_aggression_level']) * 
                    (1 - np.exp(-aggression))
                )
            else:
                # Linear curve
                aggression = max(
                    self.adaptive_parameters['min_aggression_level'],
                    min(aggression, self.adaptive_parameters['max_aggression_level'])
                )
            
            # Record this aggression profile for learning
            self.aggression_profiles.append({
                'timestamp': time.time(),
                'vulnerability': vulnerability,
                'volatility': volatility,
                'requote_rate': requote_rate,
                'regime': regime,
                'aggression_level': aggression,
                'broker_id': self._get_broker_id()
            })
            
            return aggression
            
        except Exception as e:
            logging.error(f"Predator Risk: Error calculating aggression: {str(e)}")
            # Fall back to conservative aggression when calculation fails
            return self.adaptive_parameters['min_aggression_level']
    
    def _calculate_base_aggression(self, vulnerability):
        """Calculate base aggression from market vulnerability signal"""
        # Only increase aggression when market shows clear vulnerability
        if vulnerability < self.adaptive_parameters['vulnerability_threshold']:
            return self.adaptive_parameters['min_aggression_level']
        
        # Calculate aggression based on vulnerability strength
        vulnerability_factor = (
            (vulnerability - self.adaptive_parameters['vulnerability_threshold']) /
            (1.0 - self.adaptive_parameters['vulnerability_threshold'])
        )
        
        # Apply aggression buildup rate
        return self.adaptive_parameters['min_aggression_level'] + (
            (self.adaptive_parameters['max_aggression_level'] - self.adaptive_parameters['min_aggression_level']) *
            vulnerability_factor * 
            self.adaptive_parameters['aggression_buildup_rate']
        )
    
    def _calculate_volatility_aggression(self, volatility):
        """Calculate aggression adjustment based on volatility"""
        # Higher volatility = more aggression (more market movement to exploit)
        return 1.0 + (volatility * self.adaptive_parameters['volatility_aggression_factor'])
    
    def _calculate_requote_aggression(self, requote_rate):
        """Calculate aggression adjustment based on rejection code patterns"""
        # Higher requote rate = more aggression (brokers showing weakness)
        if requote_rate < 0.15:
            return 1.0
            
        # Calculate requote impact
        requote_factor = (
            (requote_rate - 0.15) / 
            (0.4 - 0.15)  # Assuming 0.4 is high requote rate
        )
        
        return 1.0 + (requote_factor * self.adaptive_parameters['requote_aggression_factor'])
    
    def _calculate_regime_aggression(self, regime):
        """Calculate aggression adjustment based on market regime"""
        # Mean-reverting regimes = more aggression (easier to exploit)
        if regime == 'mean_reverting':
            return self.adaptive_parameters['regime_aggression_factor']
        
        # Trending regimes = slightly less aggression (harder to exploit)
        return 1.0
    
    def optimize_position_size(self, base_size, market_conditions, trade_opportunity):
        """
        Optimize position size based on predatory aggression level.
        
        This is where "risk management" becomes predatory aggression.
        
        Returns: optimized position size (in lots)
        """
        try:
            # Calculate aggression level
            aggression = self.calculate_aggression_level(market_conditions)
            
            # Base position size from trade opportunity
            base_position = trade_opportunity.get('position_size', base_size)
            
            # Apply aggression multiplier
            position_size = base_position * aggression
            
            # Record for performance tracking
            self._record_position_optimization(
                base_position, 
                position_size, 
                aggression,
                market_conditions,
                trade_opportunity
            )
            
            return position_size
            
        except Exception as e:
            logging.error(f"Predator Risk: Error optimizing position size: {str(e)}")
            # Fall back to base size when optimization fails
            return base_size
    
    def _record_position_optimization(self, base_size, optimized_size, aggression, 
                                     market_conditions, trade_opportunity):
        """Record position optimization for learning and adaptation"""
        record = {
            'timestamp': time.time(),
            'base_size': base_size,
            'optimized_size': optimized_size,
            'aggression_level': aggression,
            'vulnerability': market_conditions.get('vulnerability', 0.0),
            'volatility': market_conditions.get('volatility', 0.5),
            'requote_rate': market_conditions.get('requote_rate', 0.1),
            'regime': market_conditions.get('regime', 'mean_reverting'),
            'trade_confidence': trade_opportunity.get('confidence', 0.7),
            'expected_impact': trade_opportunity.get('expected_impact', 4.0),
            'broker_id': self._get_broker_id()
        }
        
        self.vulnerability_signals.append(record)
    
    def record_trade_outcome(self, trade_record):
        """
        Record trade outcome to learn from predatory performance.
        
        This is how we turn "risk" into a learning opportunity.
        """
        try:
            # Find the corresponding position optimization record
            for i, signal in enumerate(reversed(self.vulnerability_signals)):
                if abs(signal['timestamp'] - trade_record['entry_time']) < 5.0:  # Within 5 seconds
                    # Calculate actual impact
                    actual_impact = abs(trade_record['exit_price'] - trade_record['entry_price']) / 0.01
                    
                    # Record performance
                    performance = {
                        'timestamp': trade_record['entry_time'],
                        'aggression_level': signal['aggression_level'],
                        'position_size': trade_record['position_size'],
                        'expected_impact': signal['expected_impact'],
                        'actual_impact': actual_impact,
                        'profit': trade_record['profit'],
                        'vulnerability': signal['vulnerability'],
                        'volatility': signal['volatility'],
                        'requote_rate': signal['requote_rate'],
                        'regime': signal['regime'],
                        'trade_confidence': signal['trade_confidence'],
                        'success': 1 if trade_record['profit'] > 0 else 0,
                        'profit_per_lot': trade_record['profit'] / trade_record['position_size'],
                        'profit_factor': actual_impact / signal['expected_impact']
                    }
                    
                    self.performance_history.append(performance)
                    
                    # Remove from vulnerability signals since we've recorded the outcome
                    self.vulnerability_signals.pop(-(i+1))
                    break
                    
        except Exception as e:
            logging.error(f"Predator Risk: Error recording trade outcome: {str(e)}")
    
    def _optimize_aggression_parameters(self):
        """Optimize aggression parameters based on predatory performance"""
        if len(self.performance_history) < 20:
            return
            
        try:
            # Convert performance history to DataFrame
            df = pd.DataFrame(self.performance_history)
            
            # Only optimize if we have meaningful data
            if len(df) < 20:
                return
                
            # Define target metric (what we're optimizing for)
            if self.adaptive_parameters['aggression_target_metric'] == 'profit_per_trade':
                df['target'] = df['profit']
            elif self.adaptive_parameters['aggression_target_metric'] == 'profit_factor':
                df['target'] = df['profit_factor']
            else:
                df['target'] = df['profit'] * df['success']
            
            # Prepare features and target
            features = [
                'aggression_level', 'vulnerability', 'volatility', 
                'requote_rate', 'trade_confidence'
            ]
            
            X = df[features].values
            y = df['target'].values
            
            # Split into train and test sets
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            # Initialize or update the aggression model
            if GradientBoostingRegressor is not None:
                if self.aggression_model is None:
                    from sklearn.preprocessing import StandardScaler as _StandardScaler
                    self.scaler = _StandardScaler()
                    self.aggression_model = GradientBoostingRegressor(
                        n_estimators=100,
                        learning_rate=0.1,
                        max_depth=3,
                        random_state=42
                    )
                    self.aggression_model.fit(self.scaler.fit_transform(X_train), y_train)
                else:
                    # For online learning, we'd retrain with new data
                    self.aggression_model.fit(self.scaler.transform(X_train), y_train)
            
            # Evaluate model performance
            train_score = self.aggression_model.score(self.scaler.transform(X_train), y_train)
            test_score = self.aggression_model.score(self.scaler.transform(X_test), y_test)
            
            # Only update parameters if model is performing well
            if test_score > 0.2:
                self._update_aggression_parameters(df)
                
            logging.debug(f"Predator Risk: Aggression model updated - "
                         f"train_score={train_score:.2f}, test_score={test_score:.2f}")
            
        except Exception as e:
            logging.error(f"Predator Risk: Error optimizing aggression parameters: {str(e)}")
    
    def _update_aggression_parameters(self, df):
        """Update aggression parameters based on model insights"""
        # Calculate optimal aggression by vulnerability level
        vulnerability_bins = np.linspace(0.0, 1.0, 11)
        optimal_aggression = []
        
        for i in range(len(vulnerability_bins)-1):
            bin_data = df[
                (df['vulnerability'] >= vulnerability_bins[i]) & 
                (df['vulnerability'] < vulnerability_bins[i+1])
            ]
            
            if len(bin_data) > 5:
                # Find aggression level that maximizes target metric
                bin_data['aggression_bin'] = pd.cut(bin_data['aggression_level'], bins=5)
                agg_performance = bin_data.groupby('aggression_bin')['target'].mean()
                
                if not agg_performance.empty:
                    best_bin = agg_performance.idxmax()
                    best_aggression = (best_bin.left + best_bin.right) / 2
                    optimal_aggression.append((vulnerability_bins[i], best_aggression))
        
        # Update vulnerability threshold if we have enough data
        if optimal_aggression:
            # Find where aggression starts to pay off
            for vuln, aggression in sorted(optimal_aggression):
                if aggression > 1.2:  # Significant aggression payoff
                    self.adaptive_parameters['vulnerability_threshold'] = max(
                        0.5,
                        min(0.8, vuln * 0.7 + self.adaptive_parameters['vulnerability_threshold'] * 0.3)
                    )
                    break
            
            # Update max aggression level
            max_aggression = max([a[1] for a in optimal_aggression])
            self.adaptive_parameters['max_aggression_level'] = min(
                10.0,  # Absolute ceiling (arbitrary but practical)
                max_aggression * 1.1  # Slightly above optimal for exploration
            )
        
        # Update aggression response curve based on performance
        linear_performance = df[df['aggression_level'] <= 2.0]['target'].mean()
        exponential_performance = df[df['aggression_level'] > 2.0]['target'].mean()
        
        if exponential_performance > linear_performance:
            self.adaptive_parameters['aggression_response_curve'] = 'exponential'
        else:
            self.adaptive_parameters['aggression_response_curve'] = 'linear'
    
    def _adapt_to_market_conditions(self):
        """Adapt aggression parameters to changing market conditions"""
        if not self.performance_history:
            return
            
        # Calculate recent win rate
        recent_performance = list(self.performance_history)[-50:]
        win_rate = sum(1 for p in recent_performance if p['success']) / len(recent_performance)
        
        # Adjust aggression based on win rate
        if win_rate > 0.7:
            # Increase aggression if winning
            self.adaptive_parameters['aggression_buildup_rate'] = min(
                1.3, 
                self.adaptive_parameters['aggression_buildup_rate'] * 1.05
            )
        elif win_rate < 0.5:
            # Be more selective if losing
            self.adaptive_parameters['vulnerability_threshold'] = min(
                0.75,
                self.adaptive_parameters['vulnerability_threshold'] * 1.05
            )
        
        # Update volatility aggression factor based on performance
        high_volatility = [p for p in recent_performance if p['volatility'] > 1.0]
        if high_volatility:
            high_vol_win_rate = sum(1 for p in high_volatility if p['success']) / len(high_volatility)
            if high_vol_win_rate > 0.65:
                self.adaptive_parameters['volatility_aggression_factor'] = min(
                    1.5,
                    self.adaptive_parameters['volatility_aggression_factor'] * 1.03
                )
        
        # Log parameter updates for transparency
        logging.debug(f"Predator Risk: Aggression parameters adapted - "
                     f"vuln_thresh={self.adaptive_parameters['vulnerability_threshold']:.2f}, "
                     f"max_agg={self.adaptive_parameters['max_aggression_level']:.1f}, "
                     f"buildup={self.adaptive_parameters['aggression_buildup_rate']:.2f}")
    
    def get_market_vulnerability(self):
        """
        Assess current market vulnerability - the core predatory signal.
        
        Returns: vulnerability score (0.0-1.0, higher = more vulnerable)
        """
        try:
            # Get recent rejection patterns from strategy
            rejection_patterns = list(self.strategy.rejection_patterns)[-20:]
            if not rejection_patterns:
                return 0.3  # Neutral starting point
            
            # Calculate vulnerability from rejection patterns
            recent_requote_rates = [p['requote_rate'] for p in rejection_patterns]
            avg_requote = np.mean(recent_requote_rates)
            
            # Higher requote rate = higher vulnerability
            vulnerability = min(1.0, avg_requote * 2.5)
            
            # Adjust for volatility (higher volatility = more exploitable)
            volatility = self.strategy._estimate_current_volatility()
            vulnerability *= (1.0 + volatility * 0.5)
            
            # Adjust for market regime
            if self.strategy._is_mean_reverting_regime():
                vulnerability *= 1.2  # Mean-reverting markets are more vulnerable
            
            # Cap and normalize
            vulnerability = min(max(vulnerability, 0.0), 1.0)
            
            return vulnerability
            
        except Exception as e:
            logging.error(f"Predator Risk: Error calculating market vulnerability: {str(e)}")
            return 0.4  # Conservative estimate when calculation fails
    
    def _get_broker_id(self):
        """Get broker identifier for broker-specific adaptation"""
        try:
            # In real implementation, this would identify the broker
            # For now, return a placeholder
            return "UNKNOWN_BROKER"
        except:
            return "UNKNOWN_BROKER"
    
    def _handle_learning_error(self, error):
        """Handle learning errors like a true predator - no retreat, only adaptation"""
        logging.critical(f"Predator Risk: CRITICAL LEARNING ERROR - {str(error)}")
        
        # Instead of stopping, we adapt our approach
        self._adapt_learning_strategy(error)
        
        # Continue hunting - predators don't stop for obstacles
        logging.info("Predator Risk: Learning error adapted - aggression optimization continues")
    
    def _adapt_learning_strategy(self, error):
        """Adapt learning strategy based on error type"""
        error_str = str(error).lower()
        
        # Model errors - simplify model temporarily
        if 'model' in error_str or 'learning' in error_str:
            logging.warning("Predator Risk: Model instability detected - adapting")
            # Reset to basic aggression strategy
            self.aggression_model = None
            self.scaler = None
            # Increase vulnerability threshold to be more selective
            self.adaptive_parameters['vulnerability_threshold'] = min(
                0.75, 
                self.adaptive_parameters['vulnerability_threshold'] * 1.1
            )
        
        # Data errors - switch to alternative data sources
        elif 'data' in error_str or 'value' in error_str:
            logging.warning("Predator Risk: Data integrity issue - activating backup")
            # Rely more on recent performance
            self.adaptive_parameters['vulnerability_confidence_weight'] = 0.4
            self.adaptive_parameters['broker_confidence_weight'] = 0.5
            self.adaptive_parameters['regime_confidence_weight'] = 0.1
        
        # Performance errors - adjust aggression parameters
        elif 'performance' in error_str or 'metric' in error_str:
            logging.warning("Predator Risk: Performance metric issue - adapting")
            # Switch to alternative target metric
            if self.adaptive_parameters['aggression_target_metric'] == 'profit_per_trade':
                self.adaptive_parameters['aggression_target_metric'] = 'profit_factor'
            else:
                self.adaptive_parameters['aggression_target_metric'] = 'profit_per_trade'
    
    def calculate_dynamic_position_size(self, base_size, trade_opportunity):
        """
        Calculate dynamic position size using the full predatory framework.
        
        This is the core of predatory "risk management" - optimizing aggression, not limiting risk.
        """
        try:
            # Get current market conditions
            market_conditions = {
                'vulnerability': self.get_market_vulnerability(),
                'volatility': self.strategy._estimate_current_volatility(),
                'requote_rate': self._get_recent_requote_rate(),
                'regime': 'mean_reverting' if self.strategy._is_mean_reverting_regime() else 'trending'
            }
            
            # Optimize position size based on aggression
            return self.optimize_position_size(base_size, market_conditions, trade_opportunity)
            
        except Exception as e:
            logging.error(f"Predator Risk: Error calculating dynamic position size: {str(e)}")
            # Fall back to base size when optimization fails
            return base_size
    
    def _get_recent_requote_rate(self):
        """Get recent requote rate from strategy patterns"""
        if not self.strategy.rejection_patterns:
            return 0.1
            
        recent_patterns = list(self.strategy.rejection_patterns)[-10:]
        return np.mean([p['requote_rate'] for p in recent_patterns])
    
    def stop(self):
        """Stop the predatory risk management system - only when commanded, not when failing"""
        self.stop_event.set()
        logging.info("Predator Risk: Aggression optimization system deactivated - consumption efficiency maintained")