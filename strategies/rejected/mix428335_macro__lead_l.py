"""Backlog idea #428335 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix371089_macro_momentum_regime; g_lead_xrt_20_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428335
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix371089_macro_momentum_regime; g_lead_xrt_20_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLY", "XLU", "XLP", "IEF", "HYG", "SMH", "XRT", "TQQQ", "SHY"]
    trade_symbols = ["SMH", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'macro_momentum_regime', 'symbols': ['XLI', 'XLY', 'XLU', 'XLP', 'IEF', 'HYG', 'SMH'], 'params': {'gauges': ['growth', 'rates', 'credit'], 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 315, 'thr': 0.6667, 'mode': 'switch', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH']}, {'family': 'lead_lag', 'symbols': ['XRT', 'TQQQ', 'SHY'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
