"""Backlog idea #76303 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix75655_sma_switch; auto57694_lead_lag; sp6_amihud_regime_67392.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76303
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix75655_sma_switch; auto57694_lead_lag; sp6_amihud_regime_67392."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "SHY", "GLD", "LQD", "TQQQ", "SPY"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'SHY', 'GLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_filter'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 47, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 126, 'q': 0.7, 'mode': 'rebound', 'trend': 150, 'freq': 'W', 'fast': 5}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
