"""Backlog idea #9970 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of g_momgate_sectors_252_k2_m and net9836_evo9615_evo9490_evo9334__x_evo9643_g_ibs_xlk_0p2_0p | network link: their monthly returns correlate -0.10, estimated blend Sharpe 2.10.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9970
    family = "blend"
    description = "Equal-risk blend of g_momgate_sectors_252_k2_m and net9836_evo9615_evo9490_evo9334__x_evo9643_g_ibs_xlk_0p2_0p | network link: their monthly returns correlate -0.10, estimated blend Sharpe 2.10."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "IEF"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF"]
    params = {'parts': [{'family': 'xs_momentum_trend_gate', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY'], 'params': {'n': 252, 'top_k': 2, 'freq': 'M', 'risky': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'SPY'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK']}], 'risk_parity': True}
    overlays = []
