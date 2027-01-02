"""Backlog idea #519686 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto490006_amihud_regime; g_lead_lqd_63_tqqq_ief; sp24_turbulence_regime_498220.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519686
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto490006_amihud_regime; g_lead_lqd_63_tqqq_ief; sp24_turbulence_regime_498220."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ", "LQD", "IEF", "SPY", "HYG", "TLT", "SHY"]
    trade_symbols = ["TQQQ", "GLD", "IEF", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 252, 'smooth': 21, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.65, 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
