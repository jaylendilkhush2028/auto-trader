"""Backlog idea #135469 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo85225_mix83547_ibs_re_lead_l and sp6_volume_reversal_69290 | network link: their monthly returns correlate -0.06, estimated blend Sharpe 1.88.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135469
    family = "blend"
    description = "Equal-risk blend of evo85225_mix83547_ibs_re_lead_l and sp6_volume_reversal_69290 | network link: their monthly returns correlate -0.06, estimated blend Sharpe 1.88."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QLD", "HYG", "QQQ", "IEF", "SPY", "TQQQ"]
    trade_symbols = ["QLD", "TQQQ", "IEF", "SPY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'volume_reversal', 'symbols': ['SPY', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'SPY', 'risk_off': 'IEF', 'k': 3, 'vol_n': 50, 'hi': 1.5, 'lo': 0.9, 'move': 0.02, 'mode': 'dip', 'hold': 5, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': True}
    overlays = []
