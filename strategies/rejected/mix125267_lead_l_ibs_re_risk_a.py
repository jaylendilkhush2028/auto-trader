"""Backlog idea #125267 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto57570_lead_lag; sp1_ibs_reversion_19250; sp10_risk_appetite_regime_120430.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 125267
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto57570_lead_lag; sp1_ibs_reversion_19250; sp10_risk_appetite_regime_120430."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TQQQ", "QQQ", "IWM", "EEM", "EFA", "LQD", "TLT", "SHY", "GLD", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD', 'SMH'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD'], 'risk_on': 'SMH', 'risk_off': 'cash', 'ret_n': 42, 'vol_n': 126, 'smooth': 21, 'mode': 'scale', 'thr': 0.0, 'lookback': 252, 'q': 0.4, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': True}
    overlays = []
