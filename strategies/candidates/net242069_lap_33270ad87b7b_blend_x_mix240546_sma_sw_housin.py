"""Backlog idea #242069 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_33270ad87b7b_blend and mix240546_sma_sw_housin | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.84.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 242069
    family = "blend"
    description = "Equal-risk blend of lap_33270ad87b7b_blend and mix240546_sma_sw_housin | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.84."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "GLD", "IWM", "XHB", "XLK", "XLP"]
    trade_symbols = ["QQQ", "IEF", "SMH", "GLD", "XLK", "XLP"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'n': 600, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'housing_lead_regime', 'symbols': ['IWM', 'XHB', 'XLK', 'XLP'], 'params': {'signal': 'XHB', 'base': 'IWM', 'mode': 'ma', 'n': 189, 'thr': -0.03, 'confirm': 10, 'risk_on': 'XLK', 'risk_off': 'XLP', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLP']}], 'risk_parity': True}
    overlays = []
