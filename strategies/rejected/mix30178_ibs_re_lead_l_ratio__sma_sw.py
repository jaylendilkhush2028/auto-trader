"""Backlog idea #30178 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20329; sp1_lead_lag_22011; sp1_ratio_regime_24387; auto14283_sma_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30178
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20329; sp1_lead_lag_22011; sp1_ratio_regime_24387; auto14283_sma_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "HYG", "TLT", "SPY", "IEF", "SMH", "GLD", "UPRO"]
    trade_symbols = ["XLK", "IEF", "SPY", "GLD", "UPRO"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.4, 'max_hold': 10, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'GLD'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 70, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'sma_switch', 'symbols': ['SPY', 'UPRO', 'GLD'], 'params': {'on': 'SPY', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': False}
    overlays = []
