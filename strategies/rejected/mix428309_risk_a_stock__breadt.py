"""Backlog idea #428309 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix369321_risk_appetite_regime; ix369377_stock_bond_corr_regime; g_breadth_industries_200_50_upro_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428309
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix369321_risk_appetite_regime; ix369377_stock_bond_corr_regime; g_breadth_industries_200_50_upro_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EEM", "HYG", "IEF", "TLT", "SHY", "TQQQ", "XLK", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO"]
    trade_symbols = ["TQQQ", "SHY", "XLK", "TLT", "IEF", "SMH", "UPRO"]
    params = {'parts': [{'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'ret_n': 63, 'vol_n': 252, 'smooth': 1, 'mode': 'quantile', 'thr': 0.1, 'lookback': 252, 'q': 0.4, 'trend': 200, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 6, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
