"""Backlog idea #87015 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_sma_switch_62686; sp1_ibs_reversion_21133; sp1_lead_lag_22175 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87015
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_sma_switch_62686; sp1_ibs_reversion_21133; sp1_lead_lag_22175 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "GLD", "SHY", "TQQQ", "HYG", "IEF", "SPY"]
    trade_symbols = ["XLK", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'XLK', 'GLD', 'SHY'], 'params': {'on': 'QQQ', 'n': 160, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
