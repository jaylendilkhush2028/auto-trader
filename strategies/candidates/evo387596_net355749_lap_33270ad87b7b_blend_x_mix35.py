"""Backlog idea #387596 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_33270ad87b7b_blend and mix354020_tug_of_correl | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.75 | mutation: add overlay (half size in high-volatility markets).
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 387596
    family = "blend"
    description = "Equal-risk blend of lap_33270ad87b7b_blend and mix354020_tug_of_correl | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.75 | mutation: add overlay (half size in high-volatility markets)."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "IWM", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SHY"]
    trade_symbols = ["QQQ", "IEF", "SMH", "XLK", "SPY", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'tug_of_war_regime', 'symbols': ['IWM', 'XLK'], 'params': {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'cash', 'n': 63, 'mode': 'smi', 'ma': 10, 'thr': 0.0, 'trend': 160, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'IEF', 'DIA', 'SHY', 'QQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'SHY', 'n': 14, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'SHY']}], 'risk_parity': True}
    overlays = ['crash_vol']
