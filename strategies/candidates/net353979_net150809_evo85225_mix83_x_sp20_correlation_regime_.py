"""Backlog idea #353979 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net150809_evo85225_mix83547_ibs_re_x_sp7_volume_reversal_7291 and sp20_correlation_regime_238188 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.84.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 353979
    family = "blend"
    description = "Equal-risk blend of net150809_evo85225_mix83547_ibs_re_x_sp7_volume_reversal_7291 and sp20_correlation_regime_238188 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.84."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QLD", "HYG", "QQQ", "IEF", "SPY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "DIA"]
    trade_symbols = ["QLD", "TQQQ", "IEF", "XLK", "DIA"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'XLK', 'IEF', 'SPY'], 'params': {'gauge': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'IEF', 'k': 15, 'vol_n': 200, 'hi': 1.2, 'lo': 0.49, 'move': 0.0, 'mode': 'dip', 'hold': 21, 'trend': 0, 'freq': 'D'}, 'overlays': ['vol_target'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'cash', 'n': 12, 'lookback': 158, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['DIA']}], 'risk_parity': True}
    overlays = []
