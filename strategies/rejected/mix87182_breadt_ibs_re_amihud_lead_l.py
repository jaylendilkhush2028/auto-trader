"""Backlog idea #87182 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_breadth_industries_200_50_tqqq_ief; sp1_ibs_reversion_19133; sp6_amihud_regime_67409; sp1_lead_lag_22792.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87182
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_breadth_industries_200_50_tqqq_ief; sp1_ibs_reversion_19133; sp6_amihud_regime_67409; sp1_lead_lag_22792."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF", "SPY", "DIA", "SHY", "QLD", "GLD", "LQD", "XLK"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "GLD", "SHY"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'QLD', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 21, 'lookback': 126, 'q': 0.75, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
