import os
import logging
from datetime import datetime, timedelta

import pandas as pd
import yfinance as yf

from data.historical_simulator import HistoricalSimulator
from strategies.mt5_rejection_weapon import MT5RejectionWeapon
from core.engine import MarketPredatorEngine


def fetch_xauusd_1m_until_yesterday() -> pd.DataFrame:
    # Try multiple proxies and intervals, using period-based intraday fetch
    symbols = ["XAUUSD=X", "GC=F"]
    intervals = ["1m", "5m"]
    df = None
    last_err = None
    for sym in symbols:
        for interval in intervals:
            try:
                tmp = yf.download(sym, period="7d", interval=interval, progress=False, auto_adjust=False)
                if tmp is not None and not tmp.empty:
                    df = tmp
                    df["_symbol"] = sym
                    df["_interval"] = interval
                    raise StopIteration
            except StopIteration:
                break
            except Exception as e:
                last_err = e
        if df is not None:
            break
    if df is None or df.empty:
        raise RuntimeError(f"Failed to fetch gold data from Yahoo Finance ({last_err})")
    df = df.rename(columns={
        "Open": "open",
        "High": "high",
        "Low": "low",
        "Close": "close",
        "Volume": "volume",
    })
    df = df.reset_index().rename(columns={"Datetime": "date", "Date": "date"})
    # Ensure required columns
    required = ["date", "open", "high", "low", "close", "volume"]
    for col in required:
        if col not in df.columns:
            raise RuntimeError(f"Missing column in fetched data: {col}")
    out = df[required].copy()
    return out


def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    os.makedirs("logs", exist_ok=True)

    # Fetch real data up to yesterday
    df = fetch_xauusd_1m_until_yesterday()

    # Build engine and strategy in simulation mode
    engine = MarketPredatorEngine(broker_id="YF", simulation_mode=True, mac_simulation=True)
    strategy = MT5RejectionWeapon(engine, simulation_mode=True, mac_mode=True)

    # Simulator with $200 starting balance
    simulator = HistoricalSimulator(mac_mode=True, starting_balance=200.0, data_source="yfinance:XAUUSD=X:1m")

    # Run 120 simulated trades
    results = simulator.simulate_trading(df, strategy, num_trades=120)

    logging.info("\n=== RUN COMPLETE ===")
    logging.info(f"Trades: {results['total_trades']}, WinRate: {results['win_rate']:.2%}, Profit: ${results['total_profit']:.2f}")
    logging.info(f"Balance: ${results['start_balance']:.2f} -> ${results['end_balance']:.2f}")


if __name__ == "__main__":
    main()


