"""Backlog idea #428235 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix369378_trend_and_vol; ix367738_wf_model; g_lead_hyg_20_qld_shy; ix364129_breadth_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428235
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix369378_trend_and_vol; ix367738_wf_model; g_lead_hyg_20_qld_shy; ix364129_breadth_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "QLD", "SMH", "HYG", "SHY", "IWM", "EFA", "EEM", "VNQ", "DBC", "TLT", "IEF", "XLK", "DIA", "TQQQ"]
    trade_symbols = ["SPY", "QQQ", "GLD", "QLD", "SMH", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 140, 'n': 24, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'long_n': 403}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'gbm', 'train': 1500, 'thr': 0.275, 'min_train': 400}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'DIA', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 160, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
