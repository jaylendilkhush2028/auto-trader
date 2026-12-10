"""Backlog idea #123761 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_breadth_industries_200_50_upro_ief; ix56445_ibs_reversion; sp10_risk_appetite_regime_120133.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 123761
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_breadth_industries_200_50_upro_ief; ix56445_ibs_reversion; sp10_risk_appetite_regime_120133."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "IEF", "TQQQ", "SPY", "QQQ", "IWM", "EEM", "HYG", "TLT", "SHY"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': ['time_exit', 'scale_out'], 'trade_symbols': None}, {'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'ret_n': 63, 'vol_n': 252, 'smooth': 1, 'mode': 'quantile', 'thr': 0.1, 'lookback': 252, 'q': 0.4, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
