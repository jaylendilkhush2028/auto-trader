"""Backlog idea #434832 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp23_breadth_regime_431849; ix376536_lead_lag; sp23_stock_bond_corr_regime_431772.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434832
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp23_breadth_regime_431849; ix376536_lead_lag; sp23_stock_bond_corr_regime_431772."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD", "TQQQ", "SSO", "LQD", "QQQ", "TLT", "SHY", "UPRO"]
    trade_symbols = ["SSO", "GLD", "TQQQ", "SHY", "UPRO", "IEF", "TLT"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SSO'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['SSO', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 110, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'SPY', 'UPRO'], 'params': {'eq': 'UPRO', 'bond': 'TLT', 'n': 5, 'trend': 225}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'IEF', 'TLT']}], 'risk_parity': False}
    overlays = []
