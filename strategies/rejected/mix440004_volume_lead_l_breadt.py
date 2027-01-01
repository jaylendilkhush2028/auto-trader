"""Backlog idea #440004 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix380086_volume_reversal; g_lead_lqd_63_qld_shy; ix371170_breadth_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 440004
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix380086_volume_reversal; g_lead_lqd_63_qld_shy; ix371170_breadth_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "TQQQ", "TLT", "LQD", "QLD", "SHY", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "SHY", "GLD"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['DIA', 'TQQQ', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'k': 2, 'vol_n': 20, 'hi': 1.3, 'lo': 0.8, 'move': 0.02, 'mode': 'filter', 'hold': 2, 'trend': 80, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'QLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.4, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
