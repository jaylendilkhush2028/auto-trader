"""Backlog idea #9565 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of g_cumrsi_smh_3_35_200 and net9417_evo1916_evo1869_ibs_plai_x_net1251_evo1001_evo923_e | network link: their monthly returns correlate -0.08, estimated blend Sharpe 2.05.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9565
    family = "blend"
    description = "Equal-risk blend of g_cumrsi_smh_3_35_200 and net9417_evo1916_evo1869_ibs_plai_x_net1251_evo1001_evo923_e | network link: their monthly returns correlate -0.08, estimated blend Sharpe 2.05."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SMH", "QQQ", "SPY", "IEF", "XLI", "XLU"]
    trade_symbols = ["SMH", "QQQ", "SPY", "IEF"]
    params = {'parts': [{'family': 'cumulative_rsi', 'symbols': ['SMH'], 'params': {'days': 3, 'entry': 35, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': True}
    overlays = []
