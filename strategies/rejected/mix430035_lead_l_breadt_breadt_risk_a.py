"""Backlog idea #430035 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix371129_lead_lag; g_bscaled_multi_200_qld_ief; ix371245_breadth_regime; ix372870_risk_appetite_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430035
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix371129_lead_lag; g_bscaled_multi_200_qld_ief; ix371245_breadth_regime; ix372870_risk_appetite_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLY", "QLD", "IEF", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "XLK", "DIA", "LQD"]
    trade_symbols = ["QLD", "IEF", "QQQ", "XLK", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'XLY', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 64, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'chandelier'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'DIA'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 160, 'threshold': 0.4, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD', 'XLK'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD'], 'risk_on': 'XLK', 'risk_off': 'SHY', 'ret_n': 10, 'vol_n': 21, 'smooth': 10, 'mode': 'level', 'thr': -0.1, 'lookback': 252, 'q': 0.1, 'trend': 200, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': True}
    overlays = []
