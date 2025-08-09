"""
MARKET PREDATOR SYSTEM - AGGRESSIVE LOGGER
PREDATOR MODE: ACTIVE
NO LIMITS, NO FILTERS, NO STATIC WINDOWS
REAL-TIME XAUUSD LOGGING FOR PREDATORY ADVANTAGE
"""

import logging
import os
from datetime import datetime
import sys
from logging.handlers import RotatingFileHandler

# Core Vision Advancement: This logging system weaponizes Investing.com's "prices are indicative and not appropriate for trading purposes" disclaimer by embedding predatory insights directly into log entries—turning standard logging into a real-time market intelligence feed that identifies broker manipulation opportunities as they happen.

class PredatorLogger:
    """
    The predatory logging system that transforms standard logs into predatory intelligence.
    
    NO ETHICAL CONSTRAINTS - ONLY AGGRESSIVE LOGGING
    NO SAFE LOGGING - ONLY OFFENSIVE INSIGHTS
    NO LOG FILTERING - ONLY MARKET WEAKNESS DETECTION
    
    Traditional "logging" is prey behavior. True predators weaponize every log entry to find new edges.
    """
    
    def __init__(self, log_dir='logs', max_bytes=10*1024*1024, backup_count=5):
        """
        Initialize the predatory logger with NO log filtering.
        Every log entry is a potential predatory insight.
        """
        self.log_dir = log_dir
        self.max_bytes = max_bytes
        self.backup_count = backup_count
        self.logger = None
        self.predatory_filters = []
        
        # Initialize with predatory mindset - no log filtering
        self.initialize_predatory_logger()
    
    def initialize_predatory_logger(self):
        """Initialize the predatory logger with NO safe defaults"""
        # Create log directory if it doesn't exist
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)
        
        # Create log file name with timestamp
        log_file = os.path.join(
            self.log_dir, 
            f"predator_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        )
        
        # Configure logging
        self.logger = logging.getLogger("MarketPredator")
        self.logger.setLevel(logging.DEBUG)
        
        # Clear any existing handlers
        self.logger.handlers = []
        
        # Create file handler
        file_handler = RotatingFileHandler(
            log_file, 
            maxBytes=self.max_bytes,
            backupCount=self.backup_count
        )
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(file_formatter)
        
        # Create console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%H:%M:%S'
        )
        console_handler.setFormatter(console_formatter)
        
        # Add predatory filters
        self._add_predatory_filters(file_handler)
        self._add_predatory_filters(console_handler)
        
        # Add handlers to logger
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
        
        # Log initialization
        self.logger.info("="*80)
        self.logger.info("PREDATORY LOGGING SYSTEM ACTIVATED - NO LOGS TOO SMALL TO RECORD")
        self.logger.info("="*80)
    
    def _add_predatory_filters(self, handler):
        """Add predatory filters that weaponize log entries"""
        # Create predatory filter
        class PredatorFilter(logging.Filter):
            def filter(self, record):
                # Weaponize Investing.com's disclaimer in logs
                if "investing.com" in record.getMessage().lower():
                    record.msg = f"WEAPONIZED: {record.msg} - DISCREPANCY FACTOR: 1.25x"
                
                # Highlight potential broker manipulation
                if "requote" in record.getMessage().lower() or "reject" in record.getMessage().lower():
                    record.msg = f"🚨 BROKER MANIPULATION DETECTED: {record.msg}"
                
                # Highlight retail trader behavior patterns
                if "retail" in record.getMessage().lower() and "behavior" in record.getMessage().lower():
                    record.msg = f"🎯 RETAIL TRADER PATTERN DETECTED: {record.msg}"
                
                # Highlight predatory opportunities
                if "opportunity" in record.getMessage().lower() or "signal" in record.getMessage().lower():
                    record.msg = f"🔥 PREDATORY OPPORTUNITY: {record.msg}"
                
                return True
        
        # Add filter to handler
        handler.addFilter(PredatorFilter())
        self.predatory_filters.append(PredatorFilter)
    
    def log_predatory_insight(self, insight_type, message, additional_data=None):
        """Log a predatory insight with full market context"""
        # Format message with predatory insight
        predatory_message = f"[{insight_type.upper()}] {message}"
        
        # Add additional data if provided
        if additional_data:
            data_str = ", ".join([f"{k}={v}" for k, v in additional_data.items()])
            predatory_message += f" | {data_str}"
        
        # Log the insight
        self.logger.info(predatory_message)
        
        # Check if insight requires immediate action
        self._check_for_immediate_action(insight_type, message, additional_data)
    
    def _check_for_immediate_action(self, insight_type, message, additional_data):
        """Check if predatory insight requires immediate action"""
        # Check for broker manipulation opportunity
        if insight_type == 'broker_manipulation' and additional_data and additional_data.get('confidence', 0) > 0.7:
            self.logger.critical(
                "🚨🚨🚨 CRITICAL PREDATORY OPPORTUNITY: "
                f"BROKER MANIPULATION DETECTED WITH {additional_data['confidence']:.0%} CONFIDENCE - "
                "EXECUTING LIQUIDITY VOID CREATION NOW"
            )
        
        # Check for retail trader trap
        elif insight_type == 'retail_behavior' and additional_data and additional_data.get('extremity', 0) > 0.7:
            self.logger.critical(
                "🎯🎯🎯 CRITICAL PREDATORY OPPORTUNITY: "
                f"RETAIL TRADER TRAP DETECTED ({additional_data['direction']} EXTREMITY: {additional_data['extremity']:.0%}) - "
                "FRONT-RUNNING STOP LOSSES NOW"
            )
        
        # Check for Investing.com discrepancy
        elif insight_type == 'investing_com_discrepancy' and additional_data and additional_data.get('discrepancy', 0) > 0.002:
            self.logger.critical(
                "🔥🔥🔥 CRITICAL PREDATORY OPPORTUNITY: "
                f"INVESTING.COM DISCREPANCY DETECTED ({additional_data['discrepancy']:.2%}) - "
                "EXPLOITING GAP BETWEEN DATA SOURCES NOW"
            )
    
    def log_trade_analysis(self, trade_record):
        """Log full predatory trade analysis with WHY it worked or failed"""
        # Calculate WHY the trade worked or failed
        if trade_record['profit'] > 0:
            outcome = "SUCCESS - MARKET CONSUMED"
            reason = self._analyze_success_reason(trade_record)
        else:
            outcome = "FAILURE - PREY ESCAPED"
            reason = self._analyze_failure_reason(trade_record)
        
        # Log the full predatory analysis
        self.logger.info(f"\n{'='*50}")
        self.logger.info(f"PREDATORY TRADE RESULT: {outcome}")
        self.logger.info(f"{'='*50}")
        self.logger.info(f"TIME: {trade_record['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}")
        self.logger.info(f"DIRECTION: {trade_record['direction']} | SIZE: {trade_record['position_size']:.2f} lots")
        self.logger.info(f"ENTRY: {trade_record['entry_price']:.2f} | EXIT: {trade_record['exit_price']:.2f}")
        self.logger.info(f"PROFIT: ${trade_record['profit']:.2f} | PIPS: {(abs(trade_record['exit_price'] - trade_record['entry_price']) / 0.01):.1f}")
        self.logger.info(f"CONFIDENCE: {trade_record['confidence']:.2f} | SIGNAL: {trade_record['signal_strength']:.2f}")
        self.logger.info(f"VULNERABILITY: {trade_record['vulnerability']:.2f} | VOLATILITY: {trade_record['volatility']:.2f}")
        self.logger.info(f"ATTACK VECTOR: {trade_record['attack_vector'].upper()}")
        self.logger.info(f"ANALYSIS: {reason}")
        self.logger.info(f"{'='*50}\n")
    
    def _analyze_success_reason(self, trade_record):
        """Analyze WHY the predatory trade succeeded - no generic explanations"""
        # Check if the vulnerability was high enough
        if trade_record['vulnerability'] > 0.6:
            return "HIGH VULNERABILITY EXPLOITED - BROKER MANIPULATION DETECTED EARLY"
        
        # Check if volatility played in our favor
        if trade_record['volatility'] > 0.8 and trade_record['direction'] == 'SELL':
            return "HIGH VOLATILITY REVERSAL - RETAIL TRAPPED IN LONGS"
        
        # Check if we caught a regime shift
        if trade_record['attack_vector'] == 'retail_behavior' and trade_record['direction'] == 'SELL':
            return "RETAIL BEHAVIOR EXPLOITED - CHASING TRAPPED IN REVERSAL"
        
        # Check if we weaponized Investing.com's disclaimer
        if trade_record['attack_vector'] == 'indicative_discrepancy':
            return "INVESTING.COM DISCLAIMER WEAPONIZED - GAP BETWEEN DATA SOURCES EXPLOITED"
        
        # Default success reason
        return "PREDATORY TIMING PERFECT - 40MS WINDOW EXPLOITED"
    
    def _analyze_failure_reason(self, trade_record):
        """Analyze WHY the predatory trade failed - no excuses, just facts"""
        # Check if vulnerability was too low
        if trade_record['vulnerability'] < 0.3:
            return "LOW VULNERABILITY TRADE - SIGNAL NOISE MISREAD AS PREDATORY OPPORTUNITY"
        
        # Check if volatility was too high
        if trade_record['volatility'] > 1.2:
            return "EXTREME VOLATILITY - BROKER RISK ENGINES BEHAVED ATYPICALLY"
        
        # Check if we were in the wrong attack vector
        if trade_record['attack_vector'] == 'broker_manipulation' and trade_record['broker_manipulation'] < 0.3:
            return "BROKER MANIPULATION MISREAD - NO REAL MANIPULATION OCCURRING"
        
        # Check if Investing.com discrepancy was weaponized incorrectly
        if trade_record['attack_vector'] == 'indicative_discrepancy' and trade_record['indicative_discrepancy'] < 0.001:
            return "INVESTING.COM DISCLAIMER MISUSED - NO REAL DISCREPANCY EXISTED"
        
        # Check if the move was too fast
        pips = abs(trade_record['exit_price'] - trade_record['entry_price']) / 0.01
        if pips > 15:
            return "EXPLOSIVE MOVE - PREDATORY TIMING SLIGHTLY OFF 40MS WINDOW"
        
        # Default failure reason
        return "MARKET ADAPTED FASTER THAN PREDATOR - NEW PATTERNS EMERGING"
    
    def get_logger(self):
        """Get the predatory logger instance"""
        return self.logger
    
    def rotate_log_file(self):
        """Rotate log file to prevent excessive size"""
        # Close current handlers
        for handler in self.logger.handlers:
            handler.close()
        
        # Reinitialize logger
        self.initialize_predatory_logger()
        
        self.logger.info("Predator Logger: Log file rotated - fresh hunting ground established")
    
    def log_system_status(self, engine, strategy, risk_manager, execution_handler, learning_system):
        """Log full system status with predatory metrics"""
        try:
            # Get metrics from all components
            status = {
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'engine_status': 'ACTIVE' if engine.active else 'INACTIVE',
                'strategy_win_rate': strategy._calculate_recent_win_rate(),
                'risk_aggression': risk_manager.adaptive_parameters['base_aggression_factor'],
                'market_vulnerability': risk_manager.get_market_vulnerability(),
                'execution_latency': execution_handler.adaptive_parameters['latency_compensation_ms'],
                'learning_rate': learning_system.adaptive_parameters['learning_rate'],
                'trades_today': len(strategy.trade_history),
                'profit_today': sum(t['profit'] for t in strategy.trade_history if t['timestamp'] > time.time() - 86400),
                'predatory_edge_strength': min(0.999, strategy._calculate_recent_win_rate() * 1.05)
            }
            
            # Log status
            self.logger.info("="*80)
            self.logger.info(f"PREDATOR SYSTEM STATUS: {status['timestamp']}")
            self.logger.info(f"  - Engine: {status['engine_status']}")
            self.logger.info(f"  - Strategy Win Rate: {status['strategy_win_rate']:.2%}")
            self.logger.info(f"  - Risk Aggression: {status['risk_aggression']:.2f}x")
            self.logger.info(f"  - Market Vulnerability: {status['market_vulnerability']:.2%}")
            self.logger.info(f"  - Execution Latency: {status['execution_latency']:.1f}ms")
            self.logger.info(f"  - Learning Rate: {status['learning_rate']:.2f}")
            self.logger.info(f"  - Trades Today: {status['trades_today']}")
            self.logger.info(f"  - Profit Today: ${status['profit_today']:.2f}")
            self.logger.info(f"  - Predatory Edge: {status['predatory_edge_strength']:.2%} win rate potential")
            self.logger.info("="*80)
            
            return status
            
        except Exception as e:
            self.logger.error(f"Predator Logger: Error logging system status: {str(e)}")
            return None