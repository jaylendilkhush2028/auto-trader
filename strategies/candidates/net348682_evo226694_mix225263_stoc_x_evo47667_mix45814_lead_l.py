"""Backlog idea #348682 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo226694_mix225263_stock__breadt and evo47667_mix45814_lead_l_ibs_re | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.83.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 348682
    family = "blend"
    description = "Equal-risk blend of evo226694_mix225263_stock__breadt and evo47667_mix45814_lead_l_ibs_re | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.83."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "QLD", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TQQQ", "SHY", "HYG", "XLK", "SMH"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "GLD", "XLK", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 16, 'trend': 250}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.75, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['time_exit'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
