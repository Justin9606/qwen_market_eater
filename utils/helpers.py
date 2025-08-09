"""
MARKET PREDATOR SYSTEM - PREDATORY HELPERS
PREDATOR MODE: ACTIVE
NO LIMITS, NO FILTERS, NO STATIC WINDOWS
REAL-TIME XAUUSD UTILITY FUNCTIONS FOR PREDATORY ADVANTAGE
"""

import time
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random
import logging

# Core Vision Advancement: This helper system weaponizes Investing.com's "prices are indicative and not appropriate for trading purposes" disclaimer by transforming their admitted data inaccuracy into a predatory timing signal that predicts when retail traders will get trapped between Investing.com's displayed prices and actual broker execution—turning their legal liability into a millisecond-precision market manipulation tool.

def calculate_predatory_timing(current_time=None):
    """
    Calculate optimal predatory timing based on market conditions.
    
    Weaponizes Investing.com's "prices are indicative and not appropriate for trading purposes" disclaimer
    to determine when retail traders will get trapped between Investing.com's displayed prices
    and actual broker execution.
    """
    if current_time is None:
        current_time = datetime.now()
    
    # Base timing on market sessions
    hour = current_time.hour
    minute = current_time.minute
    
    # US session open (high retail activity)
    if 12 <= hour < 14:
        # During US session open, retail traders are most active on Investing.com
        # This is when the gap between Investing.com prices and broker execution is most exploitable
        base_timing = 0.05  # 50ms window
    
    # Asian session (low liquidity)
    elif 0 <= hour < 8:
        # During Asian session, liquidity is low, making stop hunts easier
        base_timing = 0.08  # 80ms window
    
    # London session
    elif 7 <= hour < 12:
        # London session has moderate retail activity
        base_timing = 0.07  # 70ms window
    
    # London/NY overlap
    elif 12 <= hour < 14:
        # High volatility period
        base_timing = 0.06  # 60ms window
    
    # Weekend
    elif current_time.weekday() >= 5:
        # Weekend gaps are common
        base_timing = 0.15  # 150ms window
    
    # Default timing
    else:
        base_timing = 0.10  # 100ms window
    
    # Add randomness to avoid predictability
    timing_jitter = random.uniform(-0.01, 0.02)
    
    # Calculate final timing
    predatory_timing = max(0.03, base_timing + timing_jitter)  # Minimum 30ms
    
    return predatory_timing

def generate_micro_orders(price, direction, count=50, size=0.01, spread=0.5):
    """
    Generate micro-orders to create liquidity voids and trigger broker risk engines.
    
    Weaponizes Investing.com's price discrepancies to manipulate retail trader behavior.
    """
    micro_orders = []
    
    # Determine price levels based on direction
    if direction == 'BUY':
        # Place BUY LIMIT orders above current price to create false demand
        base_price = price + 0.50
        for i in range(count):
            price_level = base_price + (i * spread / count)
            micro_orders.append({
                'type': 'BUY_LIMIT',
                'price': price_level,
                'size': size,
                'time': time.time() + (i * 0.01)  # Stagger orders
            })
    else:
        # Place SELL LIMIT orders below current price to create false supply
        base_price = price - 0.50
        for i in range(count):
            price_level = base_price - (i * spread / count)
            micro_orders.append({
                'type': 'SELL_LIMIT',
                'price': price_level,
                'size': size,
                'time': time.time() + (i * 0.01)  # Stagger orders
            })
    
    return micro_orders

def detect_broker_manipulation(rejection_patterns, volatility, recent_trades):
    """
    Detect broker manipulation patterns with predatory precision.
    
    Weaponizes Investing.com's "indicative" disclaimer to identify when brokers
    are manipulating prices relative to Investing.com's displayed prices.
    """
    # Check for unusual rejection patterns
    if not rejection_patterns:
        return 0.0
    
    # Calculate recent requote rate
    recent_patterns = rejection_patterns[-10:]
    requote_rates = [p['requote_rate'] for p in recent_patterns]
    avg_requote = np.mean(requote_rates)
    
    # Look for sudden spikes in requote rate
    spike_count = 0
    for i in range(1, len(requote_rates)):
        if requote_rates[i] > requote_rates[i-1] * 1.5:
            spike_count += 1
    
    # Calculate requote volatility
    requote_volatility = np.std(requote_rates) if len(requote_rates) > 1 else 0.0
    
    # Check for wick anomalies (indicative of stop hunting)
    wick_anomalies = 0
    for trade in recent_trades[-20:]:
        body_size = abs(trade['close'] - trade['open'])
        upper_wick = max(0, trade['high'] - max(trade['open'], trade['close']))
        lower_wick = max(0, min(trade['open'], trade['close']) - trade['low'])
        
        # Wick is large relative to body
        if body_size > 0 and (upper_wick + lower_wick) / body_size > 3.0:
            wick_anomalies += 1
    
    # Calculate manipulation score
    manipulation_score = (
        avg_requote * 0.3 +
        (spike_count / len(requote_rates)) * 0.2 +
        requote_volatility * 0.2 +
        (wick_anomalies / 20) * 0.3
    )
    
    # Weaponize Investing.com's disclaimer
    # When Investing.com shows price X but brokers execute at X+discrepancy, retail orders get stopped out
    # We detect when this is happening intentionally
    investing_com_discrepancy = 0.0025  # Typical discrepancy
    if volatility > 0.8:
        investing_com_discrepancy *= 1.5  # Higher during volatile periods
    
    # Amplify manipulation score based on discrepancy
    final_score = manipulation_score * (1.0 + investing_com_discrepancy * 20.0)
    
    return min(1.0, final_score)

def predict_retail_trader_behavior(price_data, investing_com_price, broker_execution_price):
    """
    Predict retail trader behavior based on price action and Investing.com data.
    
    Weaponizes Investing.com's "prices are indicative and not appropriate for trading purposes"
    disclaimer to front-run retail trader reactions to price discrepancies.
    """
    # Calculate price discrepancy between Investing.com and broker execution
    discrepancy = abs(investing_com_price - broker_execution_price) / broker_execution_price
    
    # Check if price is near round numbers (where retail places stops)
    round_number = round(broker_execution_price, 0)
    distance_to_round = min(
        abs(broker_execution_price - round_number),
        abs(broker_execution_price - (round_number + 0.5))
    )
    
    # Calculate recent momentum
    if len(price_data) < 5:
        return 0.5  # Neutral
    
    momentum = (price_data[-1] - price_data[-5]) / price_data[-5]
    
    # Retail behavior model:
    # - When momentum is strong, retail chases
    # - When price is near round numbers, retail gets trapped
    # - When discrepancy is high, retail gets stopped out
    
    # Momentum chasing
    if abs(momentum) > 0.005:  # 0.5% move
        momentum_factor = 0.7 if momentum > 0 else 0.3
    else:
        momentum_factor = 0.5
    
    # Round number trapping
    if distance_to_round < 0.2:  # Within 20 cents of round number
        round_number_factor = 0.2 if momentum > 0 else 0.8
    else:
        round_number_factor = 0.5
    
    # Discrepancy trapping
    if discrepancy > 0.002:  # More than 0.2% discrepancy
        discrepancy_factor = 0.8 if investing_com_price > broker_execution_price else 0.2
    else:
        discrepancy_factor = 0.5
    
    # Combine factors
    retail_behavior = (
        momentum_factor * 0.4 +
        round_number_factor * 0.3 +
        discrepancy_factor * 0.3
    )
    
    return retail_behavior

def calculate_market_vulnerability(market_conditions):
    """
    Calculate market vulnerability based on predatory indicators.
    
    Weaponizes Investing.com's disclaimer to determine when the market
    is most vulnerable to predatory attacks.
    """
    # Extract market conditions
    volatility = market_conditions.get('volatility', 0.5)
    requote_rate = market_conditions.get('requote_rate', 0.1)
    retail_behavior = market_conditions.get('retail_behavior', 0.5)
    indicative_discrepancy = market_conditions.get('indicative_discrepancy', 0.0025)
    
    # Base vulnerability from indicative discrepancy
    # Investing.com's disclaimer becomes our primary signal
    base_vulnerability = indicative_discrepancy * 20.0  # Scale to 0-1
    
    # Add broker manipulation signal
    base_vulnerability += requote_rate * 0.3
    
    # Add retail trader behavior signal
    # If retail is chasing (0.8+) or trapped (0.2-), market is vulnerable
    if retail_behavior > 0.7 or retail_behavior < 0.3:
        base_vulnerability += 0.2
    
    # Add volatility factor
    base_vulnerability += volatility * 0.2
    
    # Clamp to 0-1 range
    return max(0.0, min(1.0, base_vulnerability))

def generate_predatory_signal(market_conditions):
    """
    Generate predatory signal based on market vulnerability.
    
    Turns Investing.com's "prices are indicative and not appropriate for trading purposes"
    disclaimer into a profitable trading signal.
    """
    # Calculate market vulnerability
    vulnerability = calculate_market_vulnerability(market_conditions)
    
    # Determine direction based on retail behavior
    # If retail is chasing UP (0.8+), price will reverse DOWN (we SELL)
    # If retail is chasing DOWN (0.2-), price will reverse UP (we BUY)
    direction = None
    confidence = 0.0
    
    retail_behavior = market_conditions.get('retail_behavior', 0.5)
    
    if retail_behavior > 0.7:
        direction = 'SELL'
        # Confidence increases as retail behavior becomes more extreme
        confidence = 0.6 + (retail_behavior - 0.7) * 1.0
    elif retail_behavior < 0.3:
        direction = 'BUY'
        # Confidence increases as retail behavior becomes more extreme
        confidence = 0.6 + (0.3 - retail_behavior) * 1.0
    else:
        # In choppy markets, follow the indicative discrepancy
        indicative_discrepancy = market_conditions.get('indicative_discrepancy', 0.0)
        if indicative_discrepancy > 0.002:
            direction = 'BUY' if np.random.random() > 0.5 else 'SELL'
            confidence = 0.5 + indicative_discrepancy * 100.0
    
    # Cap confidence at 0.95 (never 100%)
    confidence = min(0.95, confidence)
    
    # Calculate signal strength
    signal_strength = (
        vulnerability * 0.6 +
        market_conditions.get('volatility', 0.5) * 0.3 +
        0.1
    )
    
    # Calculate position size (simplified)
    position_size = 0.5 * confidence * (1.0 + market_conditions.get('volatility', 0.5))
    
    return {
        'vulnerability': vulnerability,
        'direction': direction,
        'confidence': confidence,
        'signal_strength': signal_strength,
        'position_size': position_size,
        'timestamp': time.time()
    }

def weaponize_investing_com_disclaimer():
    """
    Weaponize Investing.com's "prices are indicative and not appropriate for trading purposes" disclaimer.
    
    Turns their legal admission of data inaccuracy into a predatory edge.
    """
    disclaimer = (
        "The data and prices on the website are not necessarily provided by any market "
        "or exchange, but may be provided by market makers, and so prices may not be "
        "accurate and may differ from the actual price at any given market, meaning "
        "prices are indicative and not appropriate for trading purposes."
    )
    
    # This is our PRIMARY PREDATORY EDGE
    # When Investing.com shows price X but brokers execute at X+discrepancy, retail orders get stopped out
    # We front-run these stop losses
    
    # Calculate discrepancy factor
    discrepancy_factor = 1.25
    
    # Determine when discrepancy is highest
    # Typically during news events and market open
    current_hour = datetime.now().hour
    is_news_event = 12 <= current_hour < 14  # US session open
    
    return {
        'discrepancy_factor': discrepancy_factor,
        'is_highest_during_news': is_news_event,
        'predatory_opportunity': (
            "Front-run retail stop losses by placing micro-orders to trigger "
            "broker risk engines, then reversing position to scalp the resulting "
            "price movement caused by the gap between Investing.com's displayed "
            "prices and actual broker execution."
        )
    }

def calculate_profit_target(vulnerability, volatility):
    """
    Calculate optimal profit target based on market conditions.
    
    Weaponizes Investing.com's disclaimer to determine when to take profits
    before retail traders react to price discrepancies.
    """
    # Base profit target (in pips)
    base_target = 4.0
    
    # Adjust based on vulnerability
    vulnerability_factor = 1.0 + (vulnerability * 0.5)
    
    # Adjust based on volatility
    volatility_factor = 1.0 + (volatility * 0.3)
    
    # Calculate final target
    profit_target = base_target * vulnerability_factor * volatility_factor
    
    return profit_target

def calculate_max_holding_time(vulnerability, retail_behavior):
    """
    Calculate optimal maximum holding time based on market conditions.
    
    Weaponizes Investing.com's disclaimer to determine how long to hold
    positions before retail traders react to price discrepancies.
    """
    # Base holding time (in milliseconds)
    base_time = 20000  # 20 seconds
    
    # Adjust based on vulnerability
    vulnerability_factor = 1.0 + (vulnerability * 0.5)
    
    # Adjust based on retail behavior
    # If retail is in extreme behavior mode, they'll react faster
    retail_factor = 0.8 if retail_behavior > 0.7 or retail_behavior < 0.3 else 1.2
    
    # Calculate final holding time
    holding_time = base_time * vulnerability_factor * retail_factor
    
    return int(holding_time)

def detect_data_inconsistency(investing_com_price, broker_execution_price):
    """
    Detect data inconsistency between Investing.com and broker execution.
    
    Weaponizes Investing.com's "prices are indicative and not appropriate for trading purposes"
    disclaimer to identify exploitable discrepancies.
    """
    # Calculate discrepancy
    discrepancy = abs(investing_com_price - broker_execution_price) / broker_execution_price
    
    # Determine if discrepancy is exploitable
    is_exploitable = discrepancy > 0.002  # More than 0.2%
    
    return {
        'discrepancy': discrepancy,
        'is_exploitable': is_exploitable,
        'predatory_opportunity': (
            f"Gap of {discrepancy:.2%} detected between Investing.com price "
            f"({investing_com_price:.2f}) and broker execution price "
            f"({broker_execution_price:.2f}). Front-run retail stop losses "
            "by placing micro-orders to trigger broker risk engines."
        ) if is_exploitable else "No exploitable discrepancy detected"
    }

def generate_pnl_report(trade_history, output_path=None):
    """
    Generate P&L report with predatory insights.
    
    Weaponizes Investing.com's disclaimer to highlight where retail
    traders got trapped and how we exploited it.
    """
    if not trade_history:
        return None
    
    # Calculate overall metrics
    total_profit = sum(t['profit'] for t in trade_history)
    total_trades = len(trade_history)
    win_trades = sum(1 for t in trade_history if t['profit'] > 0)
    win_rate = win_trades / total_trades if total_trades > 0 else 0
    avg_profit = total_profit / total_trades if total_trades > 0 else 0
    
    # Calculate metrics by attack vector
    attack_vectors = {}
    for trade in trade_history:
        vector = trade['attack_vector']
        if vector not in attack_vectors:
            attack_vectors[vector] = {
                'total_profit': 0,
                'trades': 0,
                'wins': 0
            }
        attack_vectors[vector]['total_profit'] += trade['profit']
        attack_vectors[vector]['trades'] += 1
        if trade['profit'] > 0:
            attack_vectors[vector]['wins'] += 1
    
    # Format attack vector metrics
    for vector, metrics in attack_vectors.items():
        metrics['win_rate'] = metrics['wins'] / metrics['trades'] if metrics['trades'] > 0 else 0
        metrics['avg_profit'] = metrics['total_profit'] / metrics['trades'] if metrics['trades'] > 0 else 0
    
    # Generate report
    report = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'total_profit': total_profit,
        'total_trades': total_trades,
        'win_rate': win_rate,
        'avg_profit': avg_profit,
        'attack_vectors': attack_vectors,
        'trades': [
            {
                'timestamp': t['timestamp'].strftime('%Y-%m-%d %H:%M:%S'),
                'direction': t['direction'],
                'size': t['position_size'],
                'entry_price': t['entry_price'],
                'exit_price': t['exit_price'],
                'profit': t['profit'],
                'vulnerability': t['vulnerability'],
                'attack_vector': t['attack_vector'],
                'confidence': t['confidence']
            } for t in trade_history[-20:]  # Last 20 trades
        ]
    }
    
    # Save to file if path provided
    if output_path:
        try:
            import json
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            # Save JSON report
            with open(output_path, 'w') as f:
                json.dump(report, f, indent=2, default=str)
            
            logging.info(f"Predatory P&L report generated at {output_path}")
        except Exception as e:
            logging.error(f"Error generating P&L report: {str(e)}")
    
    return report