"""Backlog idea #445228 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo443437_evo441624_mix439920_volume_trend_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.97.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 445228
    family = "blend"
    description = "Equal-risk blend of evo443437_evo441624_mix439920_volume_trend_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.97."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["DIA", "SHY", "IEF", "TLT", "SPY", "XLK", "GLD", "QQQ"]
    trade_symbols = ["DIA", "TLT", "SPY", "XLK", "GLD", "QQQ"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['DIA', 'SHY', 'IEF', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'DIA', 'risk_off': 'TLT', 'k': 5, 'vol_n': 50, 'hi': 2.0, 'lo': 0.7, 'move': 0.0, 'mode': 'filter', 'hold': 5, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['DIA', 'TLT']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 250, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 378}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
