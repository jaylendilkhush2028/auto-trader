"""Backlog idea #430102 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix371132_lead_lag; ix372948_defensive_lead_regime; ix371154_correlation_regime; g_breadth_industries_200_50_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430102
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix371132_lead_lag; ix372948_defensive_lead_regime; ix371154_correlation_regime; g_breadth_industries_200_50_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "TLT", "SPY", "SHY", "GLD", "QQQ", "XLP", "XLU", "UPRO", "XLF", "XLE", "XLV", "XLY", "XLI", "XLB", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "IEF"]
    trade_symbols = ["XLK", "GLD", "UPRO", "XLU", "SMH", "SSO", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'SHY', 'GLD'], 'params': {'leader': 'HYG', 'n': 38, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'defensive_lead_regime', 'symbols': ['QQQ', 'XLP', 'XLU', 'UPRO'], 'params': {'leader': 'XLP', 'market': 'QQQ', 'n': 32, 'smooth': 1, 'margin': 0.01, 'leader2': 'XLU', 'combine': 'any', 'risk_on': 'UPRO', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'XLU']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 10, 'lookback': 126, 'q': 0.64, 'trend': 0, 'freq': 'W'}, 'overlays': ['scale_out'], 'trade_symbols': ['SMH']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': True}
    overlays = []
