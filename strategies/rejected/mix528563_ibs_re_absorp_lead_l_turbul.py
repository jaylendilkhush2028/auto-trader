"""Backlog idea #528563 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp25_ibs_reversion_514208; sp25_absorption_regime_517231; g_lead_hyg_20_tqqq_ief; sp24_turbulence_regime_498285.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 528563
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp25_ibs_reversion_514208; sp25_absorption_regime_517231; g_lead_hyg_20_tqqq_ief; sp24_turbulence_regime_498285."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "TQQQ", "XLU", "HYG", "IEF", "UPRO"]
    trade_symbols = ["QLD", "TQQQ", "XLU", "IEF", "UPRO", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'exit': 0.64}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ', 'XLU'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 63, 'top': 1, 'fast': 21, 'slow': 126, 'enter': 0.75, 'exit': -0.5, 'risk_on': 'TQQQ', 'risk_off': 'XLU', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLU']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'UPRO'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 252, 'smooth': 1, 'rank_n': 756, 'off_q': 0.8, 'on_q': 0.7, 'risk_on': 'UPRO', 'risk_off': 'TLT', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': False}
    overlays = []
