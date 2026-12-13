"""Backlog idea #325334 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net150809_evo85225_mix83547_ibs_re_x_sp7_volume_reversal_7291 and sp18_trend_and_vol_214135 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.88.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325334
    family = "blend"
    description = "Equal-risk blend of net150809_evo85225_mix83547_ibs_re_x_sp7_volume_reversal_7291 and sp18_trend_and_vol_214135 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.88."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QLD", "HYG", "QQQ", "IEF", "SPY", "TQQQ", "XLK", "GLD"]
    trade_symbols = ["QLD", "TQQQ", "IEF", "XLK", "QQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'XLK', 'IEF', 'SPY'], 'params': {'gauge': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'IEF', 'k': 15, 'vol_n': 200, 'hi': 1.2, 'lo': 0.49, 'move': 0.0, 'mode': 'dip', 'hold': 21, 'trend': 0, 'freq': 'D'}, 'overlays': ['vol_target'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 32, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
