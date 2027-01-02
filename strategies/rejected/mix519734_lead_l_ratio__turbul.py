"""Backlog idea #519734 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_dbc_63_qld_ief; g_ratio_xly_xlp_50_tqqq_ief; sp24_turbulence_regime_498273.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519734
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_dbc_63_qld_ief; g_ratio_xly_xlp_50_tqqq_ief; sp24_turbulence_regime_498273."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DBC", "QLD", "IEF", "XLY", "XLP", "TQQQ", "SPY", "IWM", "EFA", "EEM", "SMH"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['DBC', 'QLD', 'IEF'], 'params': {'leader': 'DBC', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SMH'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 504, 'smooth': 42, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.8, 'risk_on': 'SMH', 'risk_off': 'cash', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': False}
    overlays = []
