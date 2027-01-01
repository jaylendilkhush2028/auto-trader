"""Backlog idea #373010 (macro_momentum_regime). Generated from research/backlog.jsonl.

Let the economy's trends vote: cyclicals vs defensives, commodities, bond prices, credit, inflation expectations and the market each say up or down from their last few months; hold stocks while most votes are bullish and step to bonds or cash when they turn | slight adjustment: + atr size exit.
Why it might work: stock prices react slowly to trends in growth, monetary policy and risk appetite, so the direction those macro gauges have been moving predicts asset returns (macro momentum), and a vote across several independent gauges is steadier than any single signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373010
    family = "macro_momentum_regime"
    description = "Let the economy's trends vote: cyclicals vs defensives, commodities, bond prices, credit, inflation expectations and the market each say up or down from their last few months; hold stocks while most votes are bullish and step to bonds or cash when they turn | slight adjustment: + atr size exit."
    source = "Brooks, 'A Half Century of Macro Momentum' (AQR 2017); Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://www.aqr.com/Insights/Research/White-Papers/A-Half-Century-of-Macro-Momentum"
    symbols = ["XLI", "XLY", "XLU", "XLP", "DBC", "HYG", "IEF", "TIP", "SPY", "DIA", "GLD"]
    trade_symbols = ["DIA", "GLD"]
    params = {'gauges': ['growth', 'commodities', 'credit', 'inflation', 'sentiment'], 'risk_on': 'DIA', 'risk_off': 'GLD', 'n': 252, 'thr': 0.0, 'mode': 'scale', 'trend': 0, 'freq': 'M'}
    overlays = ['atr_size']
