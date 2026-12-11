"""Backlog idea #139801 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of sp7_ibs_reversion_71222 and sp7_lead_lag_71424 | network link: their monthly returns correlate -0.01, estimated blend Sharpe 1.84.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 139801
    family = "blend"
    description = "Equal-risk blend of sp7_ibs_reversion_71222 and sp7_lead_lag_71424 | network link: their monthly returns correlate -0.01, estimated blend Sharpe 1.84."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QLD", "SPY", "HYG", "XLK", "SHY", "IEF", "SMH"]
    trade_symbols = ["QLD", "XLK", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD', 'SPY'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'SMH'], 'params': {'leader': 'HYG', 'n': 75, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': True}
    overlays = []
