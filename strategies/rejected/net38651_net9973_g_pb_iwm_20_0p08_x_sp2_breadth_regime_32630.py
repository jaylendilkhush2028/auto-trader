"""Backlog idea #38651 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net9973_g_pb_iwm_20_0p08_200_x_net9835_evo9615_evo9490_ and sp2_breadth_regime_32630 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 2.15.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38651
    family = "blend"
    description = "Equal-risk blend of net9973_g_pb_iwm_20_0p08_200_x_net9835_evo9615_evo9490_ and sp2_breadth_regime_32630 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 2.15."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["IWM", "QQQ", "IEF", "SPY", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "GLD", "SHY"]
    trade_symbols = ["IWM", "QQQ", "IEF", "SPY", "GLD"]
    params = {'parts': [{'family': 'pullback_in_trend', 'symbols': ['IWM'], 'params': {'n': 20, 'drop': 0.08, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
