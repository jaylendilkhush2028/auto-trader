"""Backlog idea #98739 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp6_sma_switch_61836; auto57464_anchor_52w; sp1_ibs_reversion_18936; auto57623_lead_lag | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98739
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp6_sma_switch_61836; auto57464_anchor_52w; sp1_ibs_reversion_18936; auto57623_lead_lag | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "SPY", "IWM", "TQQQ", "HYG", "XLK", "IEF", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "TLT"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'IWM', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'GLD', 'SPY'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'window': 189, 'hist': 756, 'beta': 0.75, 'mode': 'level', 'freq': 'D', 'thr': 0.48, 'q': 0.75}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = ['crash_vol']
