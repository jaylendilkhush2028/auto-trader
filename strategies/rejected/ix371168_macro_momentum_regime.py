"""Backlog idea #371168 (macro_momentum_regime). Generated from research/backlog.jsonl.

Let the economy's trends vote: cyclicals vs defensives, commodities, bond prices, credit, inflation expectations and the market each say up or down from their last few months; hold stocks while most votes are bullish and step to bonds or cash when they turn | slight adjustment: thr 0.4 -> 0.24.
Why it might work: stock prices react slowly to trends in growth, monetary policy and risk appetite, so the direction those macro gauges have been moving predicts asset returns (macro momentum), and a vote across several independent gauges is steadier than any single signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371168
    family = "macro_momentum_regime"
    description = "Let the economy's trends vote: cyclicals vs defensives, commodities, bond prices, credit, inflation expectations and the market each say up or down from their last few months; hold stocks while most votes are bullish and step to bonds or cash when they turn | slight adjustment: thr 0.4 -> 0.24."
    source = "Brooks, 'A Half Century of Macro Momentum' (AQR 2017); Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://www.aqr.com/Insights/Research/White-Papers/A-Half-Century-of-Macro-Momentum"
    symbols = ["DBC", "IEF", "HYG", "TIP", "SPY", "SMH", "SHY"]
    trade_symbols = ["SMH", "SHY"]
    params = {'gauges': ['commodities', 'rates', 'credit', 'inflation', 'sentiment'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 21, 'thr': 0.24, 'mode': 'switch', 'trend': 200, 'freq': 'W'}
    overlays = []
