"""Backlog idea #431781 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix372870_risk_appetite_regime; ix371129_lead_lag; ix371104_amihud_regime; ix376456_vol_of_vol_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431781
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix372870_risk_appetite_regime; ix371129_lead_lag; ix371104_amihud_regime; ix376456_vol_of_vol_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EEM", "EFA", "HYG", "LQD", "IEF", "TLT", "SHY", "GLD", "XLK", "XLY", "QLD", "SMH", "TQQQ"]
    trade_symbols = ["XLK", "SHY", "QLD", "IEF", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD', 'XLK'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD'], 'risk_on': 'XLK', 'risk_off': 'SHY', 'ret_n': 10, 'vol_n': 21, 'smooth': 10, 'mode': 'level', 'thr': -0.1, 'lookback': 252, 'q': 0.1, 'trend': 200, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'XLY', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 64, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'chandelier'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 76, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'vol_of_vol_regime', 'symbols': ['SPY', 'XLK'], 'params': {'gauge': 'SPY', 'risk_on': 'XLK', 'risk_off': 'cash', 'vol_n': 21, 'vv_n': 52, 'kind': 'dlog', 'lookback': 756, 'q': 0.8, 'mode': 'scale', 'target': 1.25, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK']}], 'risk_parity': False}
    overlays = []
