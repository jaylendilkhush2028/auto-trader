"""Backlog idea #330523 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net150809_evo85225_mix83547_ibs_re_x_sp7_volume_reversal_7291 and sp18_amihud_regime_215707 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.86.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 330523
    family = "blend"
    description = "Equal-risk blend of net150809_evo85225_mix83547_ibs_re_x_sp7_volume_reversal_7291 and sp18_amihud_regime_215707 | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.86."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QLD", "HYG", "QQQ", "IEF", "SPY", "TQQQ", "XLK", "IWM", "SMH", "GLD"]
    trade_symbols = ["QLD", "TQQQ", "IEF", "XLK", "SMH", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'XLK', 'IEF', 'SPY'], 'params': {'gauge': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'IEF', 'k': 15, 'vol_n': 200, 'hi': 1.2, 'lo': 0.49, 'move': 0.0, 'mode': 'dip', 'hold': 21, 'trend': 0, 'freq': 'D'}, 'overlays': ['vol_target'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 26, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['vol_target', 'crash_vol'], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
